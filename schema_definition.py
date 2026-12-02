import pandas as pd
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

print("SQLAlchemy 2.0 importé avec succès !")

engine = create_engine("postgresql+psycopg2://iatos_admin:iatos_secure_pwd_2026@localhost:5433/iatos_poverty_level")

class Base(DeclarativeBase):
    pass

print("Moteur et Base Déclarative initialisés !")

class DimComposition(Base):
    __tablename__ = "dim_composition"

    id_composition: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    taille_menage: Mapped[int] = mapped_column()
    nombre_personnes_vivant_menage: Mapped[int] = mapped_column()
    nombre_personnes_menage: Mapped[int] = mapped_column()
    nombre_enfants: Mapped[int] = mapped_column()
    nombre_adultes: Mapped[int] = mapped_column()
    nombre_personnes_65_plus: Mapped[int] = mapped_column()
    nombre_hommes_menage: Mapped[int] = mapped_column()
    nombre_femmes_menage: Mapped[int] = mapped_column()
    taux_dependance: Mapped[float] = mapped_column()
    niveau_education_homme_principal: Mapped[str] = mapped_column()
    niveau_education_femme_principale: Mapped[str] = mapped_column()

    # Relation vers la table de faits
    niveau_pauvrete: Mapped[list["FactNiveauPauvrete"]] = relationship(back_populates="composition_menage")

class DimLocalisation(Base):
    __tablename__ = "dim_localisation"

    id_localisation: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    region: Mapped[str] = mapped_column(nullable=False)
    zone: Mapped[str] = mapped_column(nullable=False)

    # Relation vers la table de faits
    niveau_pauvrete: Mapped[list["FactNiveauPauvrete"]] = relationship(back_populates="localisation")

class DimLogement(Base):
    __tablename__ = "dim_logement"

    id_logement: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    nombre_chambres: Mapped[int] = mapped_column()
    nombre_pieces: Mapped[int] = mapped_column()
    nombre_personnes_par_chambre: Mapped[float] = mapped_column()
    statut_occupation: Mapped[str] = mapped_column()
    type_toilettes: Mapped[str] = mapped_column()
    energie_cuisine: Mapped[str] = mapped_column()
    materiau_sol: Mapped[str] = mapped_column()
    materiau_murs: Mapped[str] = mapped_column()
    materiau_toit: Mapped[str] = mapped_column()
    source_electricite: Mapped[str] = mapped_column()
    approvisionnement_eau: Mapped[str] = mapped_column()
    elimination_dechets: Mapped[str] = mapped_column()
    ind_surpopulation_chambre: Mapped[int] = mapped_column()
    ind_surpopulation_menage: Mapped[int] = mapped_column()

    # Relation vers la table de faits
    niveau_pauvrete: Mapped[list["FactNiveauPauvrete"]] = relationship(back_populates="logement")

class DimEquipement(Base):
    __tablename__ = "dim_equipement"

    id_equipement: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    nombre_tablettes: Mapped[int] = mapped_column()
    nombre_telephones: Mapped[int] = mapped_column()
    computer: Mapped[float] = mapped_column()
    television: Mapped[float] = mapped_column()
    refrig: Mapped[float] = mapped_column()

    niveau_pauvrete: Mapped[list["FactNiveauPauvrete"]] = relationship(back_populates="equipement")

class DimChefMenage(Base):
    __tablename__ = "dim_chef_menage"

    id_chef_menage: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    age_chef_menage: Mapped[int] = mapped_column()
    sexe_chef_menage: Mapped[str] = mapped_column()
    etat_civil_chef_menage: Mapped[str] = mapped_column()
    handicap_chef_menage: Mapped[int] = mapped_column()
    niveau_education_chef_menage: Mapped[int] = mapped_column()

    # Relation vers la table de faits
    niveau_pauvrete: Mapped[list["FactNiveauPauvrete"]] = relationship(back_populates="chef_menage")

print("Dimensions déclarées avec succès !")

class FactNiveauPauvrete(Base):
    __tablename__ = "fact_niveau_pauvrete"

    id_menage: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, nullable=False)
    
    # Déclarer les clés étrangères vers les 3 dimensions
    id_composition: Mapped[int] = mapped_column(ForeignKey("dim_composition.id_composition"), nullable=False)
    id_localisation: Mapped[int] = mapped_column(ForeignKey("dim_localisation.id_localisation"), nullable=False)
    id_logement: Mapped[int] = mapped_column(ForeignKey("dim_logement.id_logement"), nullable=False)
    id_equipement: Mapped[int] = mapped_column(ForeignKey("dim_equipement.id_equipement"), nullable=False)
    id_chef_menage: Mapped[int] = mapped_column(ForeignKey("dim_chef_menage.id_chef_menage"), nullable=False)

    # Métriques
    niveau_pauvrete: Mapped[int] = mapped_column()
    loyer_mensuel: Mapped[int] = mapped_column()
    loyer_manquant: Mapped[int] = mapped_column()
    niveau_education_moyen: Mapped[float] = mapped_column()

    # Relations ORM
    composition_menage: Mapped["DimComposition"] = relationship(back_populates="niveau_pauvrete")
    localisation: Mapped["DimLocalisation"] = relationship(back_populates="niveau_pauvrete")
    logement: Mapped["DimLogement"] = relationship(back_populates="niveau_pauvrete")
    equipement: Mapped["DimEquipement"] = relationship(back_populates="niveau_pauvrete")
    chef_menage: Mapped["DimChefMenage"] = relationship(back_populates="niveau_pauvrete")

def init_db(engine: Engine) -> None:
    Base.metadata.create_all(engine)


init_db(engine)
print("[OK] Tables physiques créées avec succès dans postgres !")
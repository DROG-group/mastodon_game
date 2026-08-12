# world.py
# This module defines the structure and relationships of the game world, including its layers, bots, and events.
# It provides a hierarchical representation of arcs, meta-arcs, subplots, and the interactions of bots within this world.

from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship, backref
from .database import Base

# World Model
class World(Base):
    __tablename__ = 'worlds'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    layers = relationship('WorldLayer', backref='world', lazy=True)
    bots = relationship('WorldBot', backref='world', lazy=True)

# World Layers Model
class WorldLayer(Base):
    __tablename__ = 'world_layers'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    layer = Column(String(50), nullable=False)  # Values can be 'Arc', 'MetaArc', 'Subplot'
    parent_id = Column(Integer, ForeignKey('world_layers.id'), nullable=True)  # For hierarchical relationships
    world_id = Column(Integer, ForeignKey('worlds.id'), nullable=False)
    children = relationship('WorldLayer', backref=backref('parent', remote_side=[id]), lazy=True)
    events = relationship('Event', backref='world_layer', lazy=True)

# World Bot Model
class WorldBot(Base):
    __tablename__ = 'bots'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    role = Column(String(255), nullable=True)  # Role or backstory of the bot
    world_id = Column(Integer, ForeignKey('worlds.id'), nullable=False)
    events = relationship('Event', backref='bot', lazy=True)
export type Group = "mammals" | "fish" | "amphibians" | "reptiles" | "birds";

export type GameConfig = { gridSize: 12 | 18 | 24; group: Group };

export type Card = { id: string; animalId: string; image: string; matched: boolean };

export type GameState = {
  cards: Card[];
  moves: number;
  timeMs: number;
  status: "idle" | "playing" | "won";
  selectedIndices: number[];
  deck: string[]; // array of animalId for matched pairs in order of discovery
};

export type Animal = {
  id: string;
  group: Group;
  commonName: string;
  scientificName: string;
  size: string;
  lifeExpectancy: string;
  habitat: string;
  funFact: string;
  image: string; // /animals/<group>/<slug>.jpg
  source: string;
};

export function createGame(_config: GameConfig, _animals: Animal[]): GameState {
  throw new Error("Not implemented");
}

export function flip(_index: number, _state: GameState): GameState {
  throw new Error("Not implemented");
}

export function restart(_state: GameState): GameState {
  throw new Error("Not implemented");
}



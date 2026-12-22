import { system } from "@minecraft/server";

export function clearBlocks(dimension, positions, typeId) {
  system.runJob(clearJob(dimension, positions, typeId));
}

function* clearJob(dimension, positions, typeId) {
  for (const pos of positions) {
    const block = dimension.getBlock(pos);
    if (block?.typeId === typeId) block.setType("minecraft:air");
    yield;
  }
}

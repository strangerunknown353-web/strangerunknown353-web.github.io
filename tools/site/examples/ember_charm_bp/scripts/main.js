import { world } from "@minecraft/server";
import "./warm_up.js";
import "./command.js";
import "./count.js";
import "./protect.js";

world.afterEvents.playerSpawn.subscribe(({ player, initialSpawn }) => {
  if (initialSpawn) player.sendMessage("Ember Charm is running.");
});

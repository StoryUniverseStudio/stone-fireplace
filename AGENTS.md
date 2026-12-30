# Stone fireplace: notes for AI agents

A limestone fireplace and chimney for Blender, laid stone by stone like real masonry, with an oak beam and smoke stains. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Stone fireplace.json` | The recipe: every setting, part and position. **This is the master** |
| `Stone fireplace.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Stone fireplace`. Its empty has the same name, and every piece is its child.
- **Origin:** on the floor, at the middle of the back. It stands against a wall at Y = 0 and faces -Y.
- **The hearth** stands 3.5 cm above the floor, and goes 10 cm below it. Leave a hole in your floor, 1.7 m wide and 94 cm deep.
- **The back stones** go up to 4 cm into the wall behind.
- **No fire is included.** The hearth is empty.
- **Objects:** `Stone fireplace, <piece>`. For example, `Stone fireplace, stone 12`, `Stone fireplace, hearth stone 202` and `Stone fireplace, beam`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **Only `Mortar depth` is a control.** The recipe lists where every stone goes. The script that laid them out is in version 1.0.0.
- **The chimney is solid above the opening.** There's no flue for smoke to go up.
- **Soot is placed by position,** measured from the fireplace's empty, by [Fireplace soot](https://github.com/StoryUniverseStudio/fireplace-soot). If you move a stone, its stain changes.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Stone fireplace.json`, then follow the shared guide. Check the mortar at both ends of its range.

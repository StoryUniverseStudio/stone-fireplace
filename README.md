# Stone fireplace

A limestone fireplace and chimney for Blender, laid stone by stone like real masonry, with an oak beam and smoke stains.

![The whole fireplace](images/preview.jpg)

- **Laid like a mason would:** every stone is cut to fit its neighbours, joints are staggered, and the corners interlock
- **No two stones alike:** 228 separate pieces
- **One smoke stain** runs over stone, mortar, beam and hearth, following the fire
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds, built when you need them
- **CC0:** free for anything, with no credit needed

## Quick start

The parts and materials come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/stone-fireplace
python3 asset-format/asset_tool.py fetch stone-fireplace
```

Then link or append the **Stone fireplace** collection from `Stone fireplace.blend`. It has no scripts inside.

Move or turn it with the empty called **Stone fireplace**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Stone fireplace.blend`, select the empty called **Stone fireplace**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Mortar depth | How far the mortar sits behind the face of the stones. 0 is filled flush |

**To change the soot,** set **Smoke** on the **Fireplace soot** modifier of the pieces, from 0 to 1.

**The size and the arrangement are fixed.** The recipe lists where every stone goes. The script that laid them is in version 1.0.0.

It's 1.7 m wide and 50 cm deep, with an opening of 94 × 84 cm, and the hearth comes out another 44 cm. It's 2.75 m tall, so that it goes up through a normal ceiling.

The design is original, based on plain American buildings of about 1800. It isn't a copy of a real one, and the sizes are estimates.

![Stonework over the beam](images/stonework.jpg)

![Soot inside](images/soot.jpg)

![An interlocked corner](images/corner.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Stones | [Limestone block](https://github.com/StoryUniverseStudio/limestone-block), [Limestone](https://github.com/StoryUniverseStudio/limestone) |
| Mortar | [Lime mortar](https://github.com/StoryUniverseStudio/lime-mortar) |
| Beam | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak) |
| Mortar behind the stones | [Mortar block](https://github.com/StoryUniverseStudio/mortar-block) |
| Soot | [Fireplace soot](https://github.com/StoryUniverseStudio/fireplace-soot) |

## Rebuilding it

You only need this if you change the design. It's described in one file, `Stone fireplace.json`, which lists the settings, the parts and where each piece goes. There are no scripts here. The shared compiler in [asset-format](https://github.com/StoryUniverseStudio/asset-format) builds the Blender files from it:

```
python3 asset-format/asset_tool.py fetch stone-fireplace --build
blender -b --factory-startup --python-exit-code 1 -P asset-format/compile.py -- "stone-fireplace/Stone fireplace.json" --make adjustable
```

## Ready-made versions

These are plain meshes that can't be adjusted, for finished scenes. They aren't stored here. Build one with `--make`, such as `--make "Stone fireplace:Standard"`, or leave out `--make` to build everything.

| Level | For | Faces |
|---|---|---|
| Hero | Close-ups | 8,149,440 |
| Standard | Normal shots | 234,466 |
| Background | Filling a scene | 1,920 |

How recipes work is explained in [RECIPES.md](https://github.com/StoryUniverseStudio/asset-format/blob/v1.5.1/RECIPES.md).

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Oak | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the recipe, the parts and the program that builds it, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **2.1.1:** its file list names the newest version of every part, and its recipe passes the new check on moving parts. It looks and works the same as before
- **2.1.0:** the recipe says where each part comes from. It looks and works the same as before
- **2.0.0:** now built from a recipe, `Stone fireplace.json`, instead of its own scripts. The ready-made files are no longer stored here, because the recipe can build them. The old files and scripts are in version 1.0.0. The modifier for the soot is now called Fireplace soot
- **1.0.0:** first version

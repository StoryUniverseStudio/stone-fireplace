# Stone fireplace

A limestone fireplace and chimney for Blender, laid stone by stone like real masonry, with an oak beam and smoke stains.

![The whole fireplace](images/preview.jpg)

- **Laid like a mason would:** every stone is cut to fit its neighbours, joints are staggered, and the corners interlock
- **No two stones alike:** 228 separate pieces
- **One smoke stain** runs over stone, mortar, beam and hearth, following the fire
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/stone-fireplace
python3 asset-format/asset_tool.py fetch stone-fireplace
```

Then append the collection **Stone fireplace** from the file you need:

| File | For | Faces |
|---|---|---|
| `Stone fireplace - Hero.blend` | Close-ups | 8,149,440 |
| `Stone fireplace - Standard.blend` | Normal shots | 234,466 |
| `Stone fireplace - Background.blend` | Filling a scene | 1,920 |
| `Stone fireplace.blend` | Changing its size and shape | |

Move or turn it with the empty called **Stone fireplace**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Stone fireplace.blend`, select the empty called **Stone fireplace**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Mortar depth | How far the mortar sits behind the face of the stones. 0 is filled flush |

**To change the soot,** set **Smoke** on the Smoke modifier of the pieces, from 0 to 1.

**To change the size or the arrangement,** edit the numbers at the top of `source/stone_fireplace.py` and run the build script, which lays it all again. **SEED** gives a different arrangement.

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

## Getting the big files

`Stone fireplace - Hero.blend` (335 MB) is attached to the [release](https://github.com/StoryUniverseStudio/stone-fireplace/releases), and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch stone-fireplace`. It downloads the file and checks it.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Stone fireplace - Hero.blend`), and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch stone-fireplace --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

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

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.0:** first version

---
title: "dgn_comp(6)"
name: "dgn_comp"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dgn_comp/"
description: "dgn_comp – NetHack dungeon compiler"
---

<p>dgn_comp – NetHack dungeon compiler</p> <h2>SYNOPSIS</h2>
<p>dgn_comp [ file ]</p><p>If no arguments are given, it reads standard input.</p><h2>DESCRIPTION</h2>
<p><i>Dgn_comp</i> is a dungeon compiler for NetHack version 3.2 and higher. It takes a description file as an argument and produces a dungeon &quot;script&quot; that is to be loaded by NetHack at runtime.</p>
<p>The purpose of this tool is to provide NetHack administrators and implementors with a convenient way to create a custom dungeon for the game, without having to recompile the entire world.</p> <h2>GRAMMAR</h2>
<p>DUNGEON: <b>name</b> <b>bonesmarker</b> ( <b>base</b> , <b>rand</b> ) [ <b>%age</b> ]</p>
<p>where <b>name</b> is the dungeon name, <b>bonesmarker</b> is a letter for marking bones files, ( <b>base</b> , <b>rand</b> ) is the number of levels, and <b>%age</b> is its percentage chance of being generated (if absent, 100% chance).</p>
<p>DESCRIPTION: <b>tag</b></p>
<p>where <b>tag</b> is currently one of <b>HELLISH</b>, <b>MAZELIKE</b>, or <b>ROGUELIKE</b>.</p>
<p>ALIGNMENT | LEVALIGN: [ <b>lawful</b> | <b>neutral</b> | <b>chaotic</b> | <b>unaligned</b> ]</p>
<p>gives the alignment of the dungeon/level (default is unaligned).</p>
<p>ENTRY: <b>level</b></p>
<p>the dungeon entry point. The dungeon connection attaches at this level of the given dungeon. If the value of <b>level</b> is negative, the entry level is calculated from the bottom of the dungeon, with -1 being the last level. If this line is not present in a dungeon description, the entry level defaults to 1.</p>
<p>PROTOFILE: <b>name</b></p>
<p>the prototypical name for dungeon level files in this dungeon. For example, the PROTOFILE name for the dungeon <i>Vlad's Tower</i> is <i>tower</i>.</p>
<p>LEVEL: <b>name</b> <b>bonesmarker</b> @ ( <b>base</b> , <b>rand</b> ) [ <b>%age</b> ]</p>
<p>where <b>name</b> is the level name, <b>bonesmarker</b> is a letter for marking bones files, ( <b>base</b> , <b>rand</b> ) is the location and <b>%age</b> is the generation percentage, as above.</p>
<p>RNDLEVEL: <b>name</b> <b>bonesmarker</b> @ ( <b>base</b> , <b>rand</b> ) [ <b>%age</b> ] <b>rndlevs</b></p>
<p>where <b>name</b> is the level name, <b>bonesmarker</b> is a letter for marking bones files, ( <b>base</b> , <b>rand</b> ) is the location, <b>%age</b> is the generation percentage, as above, and <b>rndlevs</b> is the number of similar levels available to choose from.</p>
<p>CHAINLEVEL: <b>name</b> <b>bonesmarker</b> <b>prev_name</b> + ( <b>base</b> , <b>rand</b> ) [ <b>%age</b> ]</p>
<p>where <b>name</b> is the level name, <b>bonesmarker</b> is a letter for marking bones files, <b>prev_name</b> is the name of a level defined previously, ( <b>base</b> , <b>rand</b> ) is the <i>offset</i> from the level being chained from, and <b>%age</b> is the generation percentage.</p>
<p>RNDCHAINLEVEL: <b>name</b> <b>bonesmarker</b> <b>prev_name</b> + ( <b>base</b> , <b>rand</b> ) [ <b>%age</b> ] <b>rndlevs</b></p>
<p>where <b>name</b> is the level name, <b>bonesmarker</b> is a letter for marking bones files, <b>prev_name</b> is the name of a level defined previously, ( <b>base</b> , <b>rand</b> ) is the <i>offset</i> from the level being chained from, <b>%age</b> is the generation percentage, and <b>rndlevs</b> is the number of similar levels available to choose from.</p>
<p>LEVELDESC: <b>type</b></p>
<p>where <b>type</b> is the level type, (see DESCRIPTION, above). The <b>type</b> is used to override any pre-set value used to describe the entire dungeon, for this level only.</p>
<p>BRANCH: <b>name</b> @ ( <b>base</b> , <b>rand</b> ) [ <b>stair</b> | <b>no_up</b> | <b>no_down</b> | <b>portal</b> ] [ <b>up</b> | <b>down</b> ]</p>
<p>where <b>name</b> is the name of the dungeon to branch to, and ( <b>base</b> , <b>rand</b> ) is the location of the branch. The last two optional arguments are the branch type and branch direction. The type of a branch can be a two-way stair connection, a one-way stair connection, or a magic portal. A one-way stair is described by the types <b>no_up</b> and <b>no_down</b> which specify which stair direction is missing. The default branch type is <b>stair</b>. The direction for a stair can be either up or down; direction is not applicable to portals. The default direction is <b>down</b>.</p>
<p>CHAINBRANCH: <b>name</b> <b>prev_name</b> + ( <b>base</b> , <b>rand</b> ) [ <b>stair</b> | <b>no_up</b> | <b>no_down</b> | <b>portal</b> ] [ <b>up</b> | <b>down</b> ]</p>
<p>where <b>name</b> is the name of the dungeon to branch to, <b>prev_name</b> is the name of a previously defined <b>level</b> and ( <b>base</b> , <b>rand</b> ) is the <i>offset</i> from the level being chained from. The optional branch type and direction are the same as described above.</p> <h2>GENERIC RULES</h2>
<p>Each dungeon must have a unique <b>bonesmarker ,</b> and each special level must have a <b>bonesmarker</b> unique within its dungeon (letters may be reused in different dungeons). If the <b>bonesmarker</b> has the special value &quot;none&quot;, no bones files will be created for that level or dungeon.</p>
<p>The value <b>base</b> may be in the range of 1 to <b>MAXLEVEL</b> (as defined in <i>global.h</i> ).</p>
<p>The value <b>rand</b> may be in the range of -1 to <b>MAXLEVEL</b>.</p>
<p>If <b>rand</b> is -1 it will be replaced with the value (num_dunlevs(dungeon) - base) during the load process (ie. from here to the end of the dungeon).</p>
<p>If <b>rand</b> is 0 the level is located absolutely at <b>base</b>.</p>
<p>Branches don't have a probability. Dungeons do. If a dungeon fails to be generated during load, all its levels and branches are skipped.</p>
<p>No level or branch may be chained from a level with a percentage generation probability. This is to prevent non-resolution during the load. In addition, no branch may be made from a dungeon with a percentage generation probability for the same reason.</p>
<p>As a general rule using the dungeon compiler:</p>
<p>If a dungeon has a <b>protofile</b> name associated with it (<i>eg.</i> <b>tower</b>) that file will be used.</p>
<p>If a special level is present, it will override the above rule and the appropriate file will be loaded.</p>
<p>If neither of the above are present, the standard generator will take over and make a &quot;normal&quot; level.</p>
<p>A level alignment, if present, will override the alignment of the dungeon that it exists within.</p> <h2>EXAMPLE</h2>
<p>Here is the current syntax of the dungeon compiler's &quot;language&quot;:</p>

<pre>#
#	The dungeon description file for the &quot;standard&quot; original
#	3.0 NetHack.
#
DUNGEON:	&quot;The Dungeons of Doom&quot; &quot;D&quot; (25, 5)
LEVEL:		&quot;rogue&quot; &quot;none&quot; @ (15, 4)
LEVEL:		&quot;oracle&quot; &quot;none&quot; @ (5, 7)
LEVEL:		&quot;bigroom&quot; &quot;B&quot; @ (12, 3) 15
LEVEL:		&quot;medusa&quot; &quot;none&quot; @ (20, 5)
CHAINLEVEL:	&quot;castle&quot; &quot;medusa&quot; + (1, 4)
CHAINBRANCH:	&quot;Hell&quot; &quot;castle&quot; + (0, 0) no_down
BRANCH:		&quot;The Astral Plane&quot; @ (1, 0) no_down up
DUNGEON:	&quot;Hell&quot; &quot;H&quot; (25, 5)
DESCRIPTION:	mazelike
DESCRIPTION:	hellish
BRANCH:		&quot;Vlad's Tower&quot; @ (13, 5) up
LEVEL:		&quot;wizard&quot; &quot;none&quot; @ (15, 10)
LEVEL:		&quot;fakewiz&quot; &quot;A&quot; @ (5, 5)
LEVEL:		&quot;fakewiz&quot; &quot;B&quot; @ (10, 5)
LEVEL:		&quot;fakewiz&quot; &quot;C&quot; @ (15, 5)
LEVEL:		&quot;fakewiz&quot; &quot;D&quot; @ (20, 5)
LEVEL:		&quot;fakewiz&quot; &quot;E&quot; @ (25, 5)
DUNGEON:	&quot;Vlad's Tower&quot; &quot;T&quot; (3, 0)
PROTOFILE:	&quot;tower&quot;
DESCRIPTION:	mazelike
ENTRY:		-1
DUNGEON:	&quot;The Astral Plane&quot; &quot;A&quot; (1, 0)
DESCRIPTION:	mazelike
PROTOFILE:	&quot;endgame&quot;</pre>
<p><i>NOTES:</i> <br/> Lines beginning with '#' are considered comments. <br/> A special level must be explicitly aligned. The alignment of the dungeon it is in only applies to non-special levels within that dungeon.</p> <h2>AUTHOR</h2>
<p>M. Stephenson (from the level compiler by Jean-Christophe Collet).</p> <h2>SEE ALSO</h2>
<p>lev_comp(6), nethack(6)</p> <h2>BUGS</h2>
<p>Probably infinite.</p> <h2>COPYRIGHT</h2>
<p>This file is Copyright (C) Kenneth Lorber and was last modified 2018/04/25 (version NetHack-3.6.0:1.6). NetHack may be freely redistributed. See license for details.</p>

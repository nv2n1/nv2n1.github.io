---
title: "recover(6)"
name: "recover"
section: "6"
letter: "r"
url: "/docs/linux/man/6-recover/"
description: "recover – recover a NetHack game interrupted by disaster"
---

<p>recover – recover a NetHack game interrupted by disaster</p> <h2>SYNOPSIS</h2>
<pre><code>recover [ -d directory ] base1 base2 ...</code></pre><h2>DESCRIPTION</h2>
<p>Occasionally, a NetHack game will be interrupted by disaster when the game or the system crashes. Prior to NetHack v3.1, these games were lost because various information like the player's inventory was kept only in memory. Now, all pertinent information can be written out to disk, so such games can be recovered at the point of the last level change.</p>
<p>The <i>base</i> options tell <i>recover</i> which files to process. Each base option specifies recovery of a separate game.</p>
<p>The <b>-d</b> option, which must be the first argument if it appears, supplies a directory which is the NetHack playground. It overrides the value from NETHACKDIR, HACKDIR, or the directory specified by the game administrator during compilation (usually /usr/games/lib/nethackdir).</p>
<p>^?ALLDOCS For recovery to be possible, <i>nethack</i> must have been compiled with the INSURANCE option, and the run-time option <i>checkpoint</i> must also have been on. ^: ^?INSURANCE For recovery to be possible, <i>nethack</i> must have been compiled with the INSURANCE option (this configuration was), and the run-time option <i>checkpoint</i> must also have been on. ^: This configuration of <i>nethack</i> was created without support for recovery. ^. ^. NetHack normally writes out files for levels as the player leaves them, so they will be ready for return visits. When checkpointing, NetHack also writes out the level entered and the current game state on every level change. This naturally slows level changes down somewhat.</p>
<p>The level file names are of the form base.nn, where nn is an internal bookkeeping number for the level. The file base.0 is used for game identity, locking, and, when checkpointing, for the game state. Various OSes use different strategies for constructing the base name. Microcomputers use the character name, possibly truncated and modified to be a legal filename on that system. Multi-user systems use the (modified) character name prefixed by a user number to avoid conflicts, or &quot;xlock&quot; if the number of concurrent players is being limited. It may be necessary to look in the playground to find the correct base name of the interrupted game. <i>recover</i> will transform these level files into a save file of the same name as <i>nethack</i> would have used.</p>
<p>Since <i>recover</i> must be able to read and delete files from the playground and create files in the save directory, it has interesting interactions with game security. Giving ordinary players access to <i>recover</i> through setuid or setgid is tantamount to leaving the playground world-writable, with respect to both cheating and messing up other players. For a single-user system, this of course does not change anything, so some of the microcomputer ports install <i>recover</i> by default.</p>
<p>For a multi-user system, the game administrator may want to arrange for all .0 files in the playground to be fed to recover when the host machine boots, and handle game crashes individually. If the user population is sufficiently trustworthy, <i>recover</i> can be installed with the same permissions the <i>nethack</i> executable has. In either case, <i>recover</i> is easily compiled from the distribution utility directory.</p> <h2>NOTES</h2>
<p>Like <i>nethack</i> itself, <i>recover</i> will overwrite existing savefiles of the same name. Savefiles created by <i>recover</i> are uncompressed; they may be compressed afterwards if desired, but even a compression-using <i>nethack</i> will find them in the uncompressed form.</p> <h2>SEE ALSO</h2>
<p>nethack(6)</p> <h2>BUGS</h2>
<p><i>recover</i> makes no attempt to find out if a base name specifies a game in progress. If multiple machines share a playground, this would be impossible to determine.</p>
<p><i>recover</i> should be taught to use the nethack playground locking mechanism to avoid conflicts.</p> <h2>COPYRIGHT</h2>
<p>This file is Copyright (C) Kenneth Lorber and was last modified 2018/04/25 (version NetHack-3.6.0:1.9). NetHack may be freely redistributed. See license for details.</p>

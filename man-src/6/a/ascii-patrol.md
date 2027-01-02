---
title: "ascii-patrol(6)"
name: "ascii-patrol"
section: "6"
letter: "a"
url: "/docs/linux/man/6-ascii-patrol/"
description: "asciipat – A retro ASCII art game inspired by Moon Patrol."
---

<p>asciipat – A retro ASCII art game inspired by Moon Patrol.</p> <h2>SYNOPSIS</h2>
<pre><code>asciipat [option] [.rec file]</code></pre><h2>DESCRIPTION</h2>
<p><b>asciipat</b> is a command-line game that brings back the nostalgia of retro ASCII art games. It is inspired by the classic Moon Patrol game. Guide your character through a treacherous terrain, avoiding obstacles and shooting down enemies. Survive as long as possible to achieve a high score.</p>
<p>After finishing game you may notice there is “asciipat.rec” file in your home directory. It can be used to replay game or to validate your score.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page. Instead, it has documentation in the GNU <a href="/docs/linux/man/1-info/">info</a>(1) format; see below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>0</b> [.rec file]</dt> 
<dd>Score validation (no graphics) - this is used by hi-scores server.</dd> 
<dt><b>1</b> [.rec file]</dt> 
<dd>Time lapsed (fast) playback.</dd> 
<dt><b>2</b> [.rec file]</dt> 
<dd>Normal playback - Used it to capture videos.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>${HOME}/asciipat.cfg</dt> 
<dd>This file is created when you change your player name, avatar, or key bindings.</dd> 
<dt>${HOME}/asciipat.rec</dt> 
<dd>This file is created when you start playing the game, and get a score.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ASCII_PATROL_CONFIG_DIR </b></dt> 
<dd>If used, the defined directory is used to store the asciipat.cfg (see also the section called “FILES”).</dd> 
<dt><b>ASCII_PATROL_RECORD_DIR </b></dt> 
<dd>If used, the defined directory is used to store the asciipat.rec (see also the section called “FILES”).</dd>
</dl> <h2>BUGS</h2>
<p>The program is currently limited to workaround some issues please refer to the following upstream Problems section at https://github.com/msokalski/ascii-patrol/tree/1.7#problems</p> <h2>SEE ALSO</h2>
<p>For more details about the options see what the author shared at http://ascii-patrol.com/forum/index.php?topic=63</p> <h2>AUTHOR</h2>
<p><a href="mailto:raul.cheleguini@gmail.com">raul.cheleguini@gmail.com</a>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Raul Cheleguini</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>

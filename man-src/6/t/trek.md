---
title: "trek(6)"
name: "trek"
section: "6"
letter: "t"
url: "/docs/linux/man/6-trek/"
description: "trek – trekkie game"
---

<p><code>trek</code> – trekkie game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>trek</code></td> <td>[[<code>-a</code>] <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>trek</code> is a game of space glory and war. Below is a summary of commands. For complete documentation, see <i>Trek</i> by Eric Allman.</p>
<p>If a filename is given, a log of the game is written onto that file. If the <code>-a</code> flag is given before the filename, that file is appended to, not truncated.</p>
<p>The game will ask you what length game you would like. Valid responses are “short”, “medium”, and “long”. You may also type “restart”, which restarts a previously saved game. You will then be prompted for the skill, to which you must respond “novice”, “fair”, “good”, “expert”, “commodore”, or “impossible”. You should normally start out with a novice and work up.</p>
<p>In general, throughout the game, if you forget what is appropriate the game will tell you what it expects if you just type in a question mark.</p> <h2>COMMAND SUMMARY</h2>
<ul> <li><code>abandon</code></li> <li><code>ca</code>pture</li> <li><code>cl</code>oak <code>u</code>p/<code>d</code>own</li> <li><code>c</code>omputer request; ...</li> <li><code>da</code>mages</li> <li><code>destruct</code></li> <li><code>do</code>ck</li> <li><code>help</code></li> <li><code>i</code>mpulse course distance</li> <li><code>l</code>rscan</li> <li><code>m</code>ove course distance</li> <li><code>p</code>hasers <code>a</code>utomatic amount</li> <li><code>p</code>hasers <code>m</code>anual amt1 course1 spread1 ...</li> <li><code>t</code>orpedo course [<code>y</code>es] angle/<code>n</code>o</li> <li><code>ram</code> course distance</li> <li><code>r</code>est time</li> <li><code>shell</code></li> <li><code>sh</code>ields <code>u</code>p/<code>d</code>own</li> <li><code>s</code>rscan [<code>y</code>es/ <code>n</code>o]</li> <li><code>st</code>atus</li> <li><code>terminate y</code>es/<code>n</code>o</li> <li><code>u</code>ndock</li> <li><code>v</code>isual course</li> <li><code>w</code>arp warp_factor</li>
</ul> <h2>AUTHOR</h2>
<p>Eric Allman</p> <h2>SEE ALSO</h2>
<p>The complete documentation, <i>Trek</i> by Eric Allman, is in /usr/share/doc/bsdgames/trek.me.gz which can be viewed using</p>
<p><code>cd /usr/share/doc/bsdgames</code></p>
<p><code>zcat trek.me.gz | tbl | nroff -me | less -r</code></p>
<p>Or you can view a PDF version of the documentation, available here:</p>
<p><code>/usr/share/doc/bsdgames/trek.pdf</code></p>

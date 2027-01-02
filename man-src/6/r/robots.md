---
title: "robots(6)"
name: "robots"
section: "6"
letter: "r"
url: "/docs/linux/man/6-robots/"
description: "robots – fight off villainous robots"
---

<p><code>robots</code> – fight off villainous robots</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>robots</code></td> <td>[<code>-Asjtan</code>] [<var>scorefile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>robots</code> pits you against evil robots, who are trying to kill you (which is why they are evil). Fortunately for you, even though they are evil, they are not very bright and have a habit of bumping into each other, thus destroying themselves. In order to survive, you must get them to kill each other off, since you have no offensive weaponry.</p>
<p>Since you are stuck without offensive weaponry, you are endowed with one piece of defensive weaponry: a teleportation device. When two robots run into each other or a junk pile, they die. If a robot runs into you, you die. When a robot dies, you get 10 points, and when all the robots die, you start on the next field. This keeps up until they finally get you.</p>
<p>Robots are represented on the screen by a ‘+’, the junk heaps from their collisions by a ‘∗’, and you (the good guy) by a ‘@’.</p>
<p>The commands are:</p>
<dl> 
<dt><code>h</code></dt> 
<dd>move one square left</dd> 
<dt><code>l</code></dt> 
<dd>move one square right</dd> 
<dt><code>k</code></dt> 
<dd>move one square up</dd> 
<dt><code>j</code></dt> 
<dd>move one square down</dd> 
<dt><code>y</code></dt> 
<dd>move one square up and left</dd> 
<dt><code>u</code></dt> 
<dd>move one square up and right</dd> 
<dt><code>b</code></dt> 
<dd>move one square down and left</dd> 
<dt><code>n</code></dt> 
<dd>move one square down and right</dd> 
<dt><code>.</code></dt> 
<dd>(also space) do nothing for one turn</dd> 
<dt><code>HJKLBNYU</code></dt> 
<dd>run as far as possible in the given direction</dd> 
<dt><code>&gt;</code></dt> 
<dd>do nothing for as long as possible</dd> 
<dt><code>t</code></dt> 
<dd>teleport to a random location</dd> 
<dt><code>w</code></dt> 
<dd>wait until you die or they all do</dd> 
<dt><code>q</code></dt> 
<dd>quit</dd> 
<dt><code>^L</code></dt> 
<dd>redraw the screen</dd>
</dl>
<p>All commands can be preceded by a count.</p>
<p>If you use the ‘<code>w</code>’ command and survive to the next level, you will get a bonus of 10% for each robot which died after you decided to wait. If you die, however, you get nothing. For all other commands, the program will save you from typos by stopping short of being eaten. However, with ‘<code>w</code>’ you take the risk of dying by miscalculation.</p>
<p>Only five scores are allowed per user on the score file. If you make it into the score file, you will be shown the list at the end of the game. If an alternative score file is specified, that will be used instead of the standard file for scores.</p>
<p>The options are</p>
<dl> 
<dt><code>-s</code></dt> 
<dd>Don't play, just show the score file.</dd> 
<dt><code>-j</code></dt> 
<dd>Jump, <i>i.e.</i>, when you run, don't show any intermediate positions; only show things at the end. This is useful on slow terminals.</dd> 
<dt><code>-t</code></dt> 
<dd>Teleport automatically when you have no other option. This is a little disconcerting until you get used to it, and then it is very nice.</dd> 
<dt><code>-a</code></dt> 
<dd>Advance into the higher levels directly, skipping the lower, easier levels.</dd> 
<dt><code>-A</code></dt> 
<dd>Auto-bot mode. Lets the game play itself.</dd> 
<dt><code>-n</code></dt> 
<dd>Increase the number of games played by one.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken Arnold Christos Zoulas	(autobot mode)</p> <h2>FILES</h2>
<dl> 
<dt>/var/games/bsdgames/robots_roll</dt> 
<dd>the score file</dd>
</dl> <h2>BUGS</h2>
<p>Bugs? You <i>crazy</i>, man?!?</p>

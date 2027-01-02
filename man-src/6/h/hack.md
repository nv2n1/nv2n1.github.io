---
title: "hack(6)"
name: "hack"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hack/"
description: "hack – exploring The Dungeons of Doom"
---

<p><code>hack</code> – exploring The Dungeons of Doom</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hack</code></td> <td>[<code>-d</code> <var>directory</var>] [<code>-n</code>] [<code>-u</code> <var>playername</var>]</td> </tr>
</table><table> <tr> <td><code>hack</code></td> <td>[<code>-d</code> <var>directory</var>] [<code>-s</code>] [<code>-X</code>] [<var>playername ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>hack</code> is a display oriented dungeons &amp; dragons-like game. Both display and command structure resemble rogue. (For a game with the same structure but entirely different display - a real cave instead of dull rectangles - try Quest.)</p>
<p>To get started you really only need to know two commands. The command <code>?</code> will give you a list of the available commands and the command <code>/</code> will identify the things you see on the screen.</p>
<p>To win the game (as opposed to merely playing to beat other people's high scores) you must locate the Amulet of Yendor which is somewhere below the 20th level of the dungeon and get it out. Nobody has achieved this yet and if somebody does, he will probably go down in history as a hero among heroes.</p>
<p>When the game ends, either by your death, when you quit, or if you escape from the caves, <code>hack</code> will give you (a fragment of) the list of top scorers. The scoring is based on many aspects of your behavior but a rough estimate is obtained by taking the amount of gold you've found in the cave plus four times your (real) experience. Precious stones may be worth a lot of gold when brought to the exit. There is a 10% penalty for getting yourself killed.</p>
<p>The administration of the game is kept in the directory specified with the <code>-d</code> option, or, if no such option is given, in the directory specified by the environment variable <code>HACKDIR</code>, or, if no such variable exists, in the current directory. This same directory contains several auxiliary files such as lockfiles and the list of topscorers and a subdirectory save where games are saved. The game administrator may however choose to install hack with a fixed playing ground, usually /var/games/bsdgames/hack.</p>
<p>The <code>-n</code> option suppresses printing of the news.</p>
<p>The <code>-u</code> <var>playername</var> option supplies the answer to the question &quot;Who are you?&quot;. When <var>playername</var> has as suffix one of <i>-T</i>, <i>-S</i>, <i>-K</i>, <i>-F</i>, <i>-C</i>, or <i>-W</i>, then this supplies the answer to the question &quot;What kind of character ... ?&quot;.</p>
<p>The <code>-s</code> option will print out the list of your scores. It may be followed by arguments <code>-X</code> where X is one of the letters C, F, K, S, T, W to print the scores of Cavemen, Fighters, Knights, Speleologists, Tourists or Wizards. It may also be followed by one or more player names to print the scores of the players mentioned.</p> <h2>AUTHORS</h2>
<p>Jay Fenlason (+ Kenny Woodland, Mike Thome and Jon Payne) wrote the original hack, very much like rogue (but full of bugs). <br/> Andries Brouwer continuously deformed their sources into the current version - in fact an entirely different game.</p> <h2>FILES</h2>
<dl> 
<dt>hack</dt> 
<dd>The hack program.</dd> 
<dt>data, rumors</dt> 
<dd>Data files used by hack.</dd> 
<dt>help, hh</dt> 
<dd>Help data files.</dd> 
<dt>record</dt> 
<dd>The list of topscorers.</dd> 
<dt>save</dt> 
<dd>A subdirectory containing the saved games.</dd> 
<dt>bones_dd</dt> 
<dd>Descriptions of the ghost and belongings of a deceased adventurer.</dd> 
<dt>xlock.dd</dt> 
<dd>Description of a dungeon level.</dd> 
<dt>safelock</dt> 
<dd>Lock file for xlock.</dd> 
<dt>record_lock</dt> 
<dd>Lock file for record.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>USER</code> or <code>LOGNAME</code></dt> 
<dd>Your login name.</dd> 
<dt><code>HOME</code></dt> 
<dd>Your home directory.</dd> 
<dt><code>SHELL</code></dt> 
<dd>Your shell.</dd> 
<dt><code>TERM</code></dt> 
<dd>The type of your terminal.</dd> 
<dt><code>HACKPAGER, PAGER</code></dt> 
<dd>Pager used instead of default pager.</dd> 
<dt><code>MAIL</code></dt> 
<dd>Mailbox file.</dd> 
<dt><code>MAILREADER</code></dt> 
<dd>Reader used instead of default (probably /usr/bin/mail).</dd> 
<dt><code>HACKDIR</code></dt> 
<dd>Playground.</dd> 
<dt><code>HACKOPTIONS</code></dt> 
<dd>String predefining several hack options (see help file).</dd>
</dl>
<p>Several other environment variables are used in debugging (wizard) mode, like <code>GENOCIDED</code>, <code>INVENT</code>, <code>MAGIC</code> and <code>SHOPTYPE</code>.</p> <h2>BUGS</h2>
<p>Probably infinite. Mail complaints to mcvax!aeb .</p>

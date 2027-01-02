---
title: "battlestar(6)"
name: "battlestar"
section: "6"
letter: "b"
url: "/docs/linux/man/6-battlestar/"
description: "battlestar – a tropical adventure game"
---

<p><code>battlestar</code> – a tropical adventure game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>battlestar</code></td> <td>[<code>-r</code>] [<var>saved-file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>battlestar</code> is an adventure game in the classic style. However, it's slightly less of a puzzle and more a game of exploration. There are a few magical words in the game, but on the whole, simple English should suffice to make one's desires understandable to the parser.</p> <h2>THE SETTING</h2>
<p>In the days before the darkness came, when battlestars ruled the heavens...</p> <pre>Three He made and gave them to His daughters,
Beautiful nymphs, the goddesses of the waters.
One to bring good luck and simple feats of wonder,
Two to wash the lands and churn the waves asunder,
Three to rule the world and purge the skies with thunder.</pre> <p>In those times great wizards were known and their powers were beyond belief. They could take any object from thin air, and, uttering the word ‘su’ could disappear.</p>
<p>In those times men were known for their lust for gold and desire to wear fine weapons. Swords and coats of mail were fashioned that could withstand a laser blast.</p>
<p>But when the darkness fell, the rightful reigns were toppled. Swords and helms and heads of state went rolling across the grass. The entire fleet of battlestars was reduced to a single ship.</p> <h2>SAMPLE COMMANDS</h2> <pre>take	---	take an object
drop	---	drop an object

wear	---	wear an object you are holding
draw	---	carry an object you are wearing

put on	---	take an object and wear it
take off --	draw an object and drop it

throw  &lt;object&gt; &lt;direction&gt;

!	&lt;shell esc&gt;</pre> <h2>IMPLIED OBJECTS</h2> <pre>&gt;-: take watermelon
watermelon:
Taken.
&gt;-: eat
watermelon:
Eaten.
&gt;-: take knife and sword and apple, drop all
knife:
Taken.
broadsword:
Taken.
apple:
Taken.
knife:
Dropped.
broadsword:
Dropped.
apple:
Dropped.
&gt;-: get
knife:
Taken.</pre> <p>Notice that the &quot;shadow&quot; of the next word stays around if you want to take advantage of it. That is, saying &quot;take knife&quot; and then &quot;drop&quot; will drop the knife you just took.</p> <h2>SCORE &amp; INVEN</h2>
<p>The two commands “score” and “inven” will print out your current status in the game.</p> <h2>SAVING A GAME</h2>
<p>The command “save” will save your game in a file called .Bstar in your home directory by default. You can recover a saved game by using the <code>-r</code> option when you start up the game, or by giving the name of the saved file as an argument. Save files will be saved to and restored from your home directory unless a path is specified - i.e., “<code>battlestar -r savedgame</code>” will look for savedgame in your home directory, but “<code>battlestar -r ./savedgame</code>” will look in the current directory. “<code>battlestar -r</code>” will look for the default file, .Bstar in your home directory.</p> <h2>DIRECTIONS</h2>
<p>The compass directions N, S, E, and W can be used if you have a compass. If you don't have a compass, you'll have to say R, L, A, or B, which stand for Right, Left, Ahead, and Back. Directions printed in room descriptions are always printed in R, L, A, and B relative directions.</p> <h2>HISTORY</h2>
<p>I wrote Battlestar in 1979 in order to experiment with the niceties of the C Language. Most interesting things that happen in the game are hardwired into the code, so don't send me any hate mail about it! Instead, enjoy art for art's sake!</p> <h2>AUTHOR</h2>
<p>David Riggle</p> <h2>INSPIRATION &amp; ASSISTANCE</h2>
<ul> <li>Chris Guthrie</li> <li>Peter Da Silva</li> <li>Kevin Brown</li> <li>Edward Wang</li> <li>Ken Arnold &amp; Company</li>
</ul> <h2>BUGS</h2>
<p>Countless.</p> <h2>FAN MAIL</h2>
<p>Send to edward%ucbarpa@berkeley.arpa, chris%ucbcory@berkeley.arpa, riggle.pa@xerox.arpa.</p>

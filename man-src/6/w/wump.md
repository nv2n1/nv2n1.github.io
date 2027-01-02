---
title: "wump(6)"
name: "wump"
section: "6"
letter: "w"
url: "/docs/linux/man/6-wump/"
description: "wump – hunt the wumpus in an underground cave"
---

<p><code>wump</code> – hunt the wumpus in an underground cave</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wump</code></td> <td>[<code>-h</code>] [<code>-a</code> <var>arrows</var>] [<code>-b</code> <var>bats</var>] [<code>-p</code> <var>pits</var>] [<code>-r</code> <var>rooms</var>] [<code>-t</code> <var>tunnels</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The game <code>wump</code> is based on a fantasy game first presented in the pages of <i>People's Computer Company</i> in 1973. In Hunt the Wumpus you are placed in a cave built of many different rooms, all interconnected by tunnels. Your quest is to find and shoot the evil Wumpus that resides elsewhere in the cave without running into any pits or using up your limited supply of arrows.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Specifies the number of magic arrows the adventurer gets. The default is five.</dd> 
<dt><code>-b</code></dt> 
<dd>Specifies the number of rooms in the cave which contain bats. The default is three.</dd> 
<dt><code>-h</code></dt> 
<dd>Play the hard version -- more pits, more bats, and a generally more dangerous cave.</dd> 
<dt><code>-p</code></dt> 
<dd>Specifies the number of rooms in the cave which contain bottomless pits. The default is three.</dd> 
<dt><code>-r</code></dt> 
<dd>Specifies the number of rooms in the cave. The default cave size is twenty-five rooms.</dd> 
<dt><code>-t</code></dt> 
<dd>Specifies the number of tunnels connecting each room in the cave to another room. Beware, too many tunnels in a small cave can easily cause it to collapse! The default cave room has three tunnels to other rooms.</dd>
</dl>
<p>While wandering through the cave you'll notice that, while there are tunnels everywhere, there are some mysterious quirks to the cave topology, including some tunnels that go from one room to another, but not necessarily back! Also, most pesky of all are the rooms that are home to large numbers of bats, which, upon being disturbed, will en masse grab you and move you to another portion of the cave (including those housing bottomless pits, sure death for unwary explorers).</p>
<p>Fortunately, you're not going into the cave without any weapons or tools, and in fact your biggest aids are your senses; you can often smell the rather odiferous Wumpus up to <i>two</i> rooms away, and you can always feel the drafts created by the occasional bottomless pit and hear the rustle of the bats in caves they might be sleeping within.</p>
<p>To kill the wumpus, you'll need to shoot it with one of your magic arrows. Fortunately, you don't have to be in the same room as the creature, and can instead shoot the arrow from as far as three or four rooms away!</p>
<p>When you shoot an arrow, you do so by typing in a list of rooms that you'd like it to travel to. If at any point in its travels it cannot find a tunnel to the room you specify from the room it's in, it will instead randomly fly down one of the tunnels, possibly, if you're real unlucky, even flying back into the room you're in and hitting you!</p>

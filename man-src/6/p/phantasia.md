---
title: "phantasia(6)"
name: "phantasia"
section: "6"
letter: "p"
url: "/docs/linux/man/6-phantasia/"
description: "phantasia – an interterminal fantasy game"
---

<p><code>phantasia</code> – an interterminal fantasy game</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>phantasia</code></td> <td>[<code>-abHmpSsx</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>phantasia</code> is a role playing game which allows players to roll up characters of various types to fight monsters and other players. Progression of characters is based upon gaining experience from fighting monsters (and other players).</p>
<p>Most of the game is menu driven and self-explanatory (more or less). The screen is cursor updated, so be sure to set up the <code>TERM</code> variable in your environment.</p>
<p>The options provide for a variety of functions to support the game. They are:</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Get a listing of all character names on file.</dd> 
<dt><code>-b</code></dt> 
<dd>Show scoreboard of top characters per login.</dd> 
<dt><code>-H</code></dt> 
<dd>Print header only.</dd> 
<dt><code>-m</code></dt> 
<dd>Get a monster listing.</dd> 
<dt><code>-p</code></dt> 
<dd>Purge old characters.</dd> 
<dt><code>-S</code></dt> 
<dd>Turn on wizard options, if allowed, if running as “root”.</dd> 
<dt><code>-s</code></dt> 
<dd>Invokes <code>phantasia</code> without header information.</dd> 
<dt><code>-x</code></dt> 
<dd>Examine/change a particular character on file.</dd>
</dl> <p>The characters are saved on a common file, in order to make the game interactive between players. The characters are given a password in order to retrieve them later. Only characters above <i>level</i> zero are saved. Characters unused for awhile will be purged. Characters are only placed on the scoreboard when they die.</p> <h2>PARTICULARS</h2> <h3>Normal Play</h3>
<p>A number of the player's more important statistics are almost always displayed on the screen, with maximums (where applicable) in parentheses.</p>
<p>The character is placed randomly near the center of a Cartesian system. Most commands are selected with a single letter or digit. For example, one may move by hitting 'W', 'S', 'N', or 'E', (lower case may also be used, at no time is the game case dependent). One may also use 'H', 'J', 'K', 'L', for movement, similar to <a href="/docs/linux/man/1-vi/">vi</a>(1). To move to a specific (x, y) coordinate, use the <code>move</code> ('1') command. The distance a character can move is calculated by 1 plus 1.5 per <i>level</i>. Moving in a compass direction will move the player the maximum allowed distance in that direction.</p>
<p>A player may see who else is playing by using the <code>players</code> ('2') option. One may see the coordinates of those who are the same distance or closer to the origin as he/she. <i>Kings</i>, and <i>council of the wise</i> can see and can be seen by everyone. A <i>palantir</i> removes these restrictions.</p>
<p>One can talk to other players with the <code>talk</code> ('3') option. In general, this is a line or so of text. To remove a current message, just type ⟨return⟩ when prompted for a message.</p>
<p>The <code>stats</code> ('4') option shows additional characteristics of a player.</p>
<p>One may leave the game either with the <code>quit</code> ('5') option.</p>
<p>One may rest by default. Resting lets one regain maximum <i>energy level</i>, and also lets one find <i>mana</i> (more is found for larger levels and further distances from the origin).</p>
<p>One may call a monster by hitting '9' or 'C'.</p>
<p>Use 'X' to examine other players.</p>
<p>One may quit or execute a sub-shell by hitting interrupt. Quitting during battle results in death for obvious reasons.</p>
<p>Several other options become available as the player progresses in <i>level</i> and <i>magic</i>, or to other stations in the game (<i>valar</i>, <i>council of the wise</i>, <i>king</i>). These are described elsewhere. In general, a control-L will force the redrawing of the screen.</p>
<p>Other things which may happen are more or less self-explanatory.</p> <h3>Fighting Monsters</h3>
<p>A player has several options while fighting monsters. They are as follows:</p> <dl> 
<dt><code>melee</code></dt> 
<dd>Inflicts damage on the monster, based upon <i>strength</i>. Also decreases the monster's <i>strength</i> some.</dd> 
<dt><code>skirmish</code></dt> 
<dd>Inflicts a little less damage than <code>melee</code>, but decreases the monster's <i>quickness</i> instead.</dd> 
<dt><code>evade</code></dt> 
<dd>Attempt to run away. Success is based upon both the player's and the monster's <i>brains</i> and <i>quickness</i>.</dd> 
<dt><code>spell</code></dt> 
<dd>Several options for throwing spells (described elsewhere).</dd> 
<dt><code>nick</code></dt> 
<dd>Hits the monster one plus the player's <i>sword</i>, and gives the player 10% of the monster's <i>experience</i>. Decreases the monster's <i>experience</i> an amount proportional to the amount granted. This also increases the monster's quickness. Paralyzed monsters wake up very fast when nicked.</dd> 
<dt><code>luckout</code></dt> 
<dd>This is essentially a battle of wits with the monster. Success is based upon the player's and the monster's <i>brains</i>. The player gets credit for slaying the monster if he/she succeeds. Otherwise, nothing happens, and the chance to <code>luckout</code> is lost.</dd>
</dl> <h3>Character Statistics</h3> <dl> 
<dt><i>strength</i></dt> 
<dd>determines how much damage a character can inflict.</dd> 
<dt><i>quickness</i></dt> 
<dd>determines how many chances a character gets to make decisions while fighting.</dd> 
<dt><i>energy level</i></dt> 
<dd>specifies how much damage a character may endure before dying.</dd> 
<dt><i>magic level</i></dt> 
<dd>determines which spells a character may throw, and how effective those spells will be.</dd> 
<dt><i>brains</i></dt> 
<dd>basically, the character's intelligence; used for various fighting options and spells.</dd> 
<dt><i>mana</i></dt> 
<dd>used as a power source for throwing spells.</dd> 
<dt><i>experience</i></dt> 
<dd>gained by fighting monsters and other characters.</dd> 
<dt><i>level</i></dt> 
<dd>indicative of how much experience a character has accumulated; progresses geometrically as <i>experience</i> increases.</dd> 
<dt><i>poison</i></dt> 
<dd>sickness which degrades a character's performance (affects <i>energy level</i> and <i>strength</i>).</dd> 
<dt><i>sin</i></dt> 
<dd>accumulated as a character does certain nasty things; used only rarely in normal play of the game.</dd> 
<dt><i>age</i></dt> 
<dd>of player; roughly equivalent to number of turns. As <i>age</i> increases, many personal statistics degenerate.</dd>
</dl> <h3>Character Types</h3>
<p>Character statistics are rolled randomly from the above list, according to character type. The types are as follows:</p> <dl> 
<dt><i>magic user</i></dt> 
<dd>strong in <i>magic level</i> and <i>brains</i>, weak in other areas. Must rely on wits and magic to survive.</dd> 
<dt><i>fighter</i></dt> 
<dd>good in <i>strength</i> and <i>energy level</i>, fairly good in other areas. This adds up to a well-equipped fighter.</dd> 
<dt><i>elf</i></dt> 
<dd>very high <i>quickness</i> and above average <i>magic level</i> are <i>elves</i> selling points.</dd> 
<dt><i>dwarf</i></dt> 
<dd>very high <i>strength</i> and <i>energy level</i>, but with a tendency to be rather slow and not too bright.</dd> 
<dt><i>halfling</i></dt> 
<dd>rather quick and smart, with high <i>energy level</i>, but poor in <i>magic</i> and <i>strength</i>. Born with some <i>experience</i>.</dd> 
<dt><i>experimento</i></dt> 
<dd>very mediocre in all areas. However, the <i>experimento</i> may be placed almost anywhere within the playing grid.</dd>
</dl> <p>The possible ranges for starting statistics are summarized in the following table.</p>
<table> <tr style="border-bottom-style: solid;"> <td>Type</td> <td style="text-align: center;">Strength</td> <td style="text-align: center;">Quick</td> <td style="text-align: center;">Mana</td> <td style="text-align: center;">Energy</td> <td style="text-align: center;">Brains</td> <td style="text-align: center;">Magic</td> </tr> <tr> <td>Mag. User</td> <td style="text-align: center;">10-15</td> <td style="text-align: center;">30-35</td> <td style="text-align: center;">50-100</td> <td style="text-align: center;">30-45</td> <td style="text-align: center;">60-85</td> <td style="text-align: center;">5-9</td> </tr> <tr> <td>Fighter</td> <td style="text-align: center;">40-55</td> <td style="text-align: center;">30-35</td> <td style="text-align: center;">30-50</td> <td style="text-align: center;">45-70</td> <td style="text-align: center;">25-45</td> <td style="text-align: center;">3-6</td> </tr> <tr> <td>Elf</td> <td style="text-align: center;">35-45</td> <td style="text-align: center;">32-38</td> <td style="text-align: center;">45-90</td> <td style="text-align: center;">30-50</td> <td style="text-align: center;">40-65</td> <td style="text-align: center;">4-7</td> </tr> <tr> <td>Dwarf</td> <td style="text-align: center;">50-70</td> <td style="text-align: center;">25-30</td> <td style="text-align: center;">25-45</td> <td style="text-align: center;">60-100</td> <td style="text-align: center;">20-40</td> <td style="text-align: center;">2-5</td> </tr> <tr> <td>Halfling</td> <td style="text-align: center;">20-25</td> <td style="text-align: center;">34</td> <td style="text-align: center;">25-45</td> <td style="text-align: center;">55-90</td> <td style="text-align: center;">40-75</td> <td style="text-align: center;">1-4</td> </tr> <tr> <td>Experimento</td> <td style="text-align: center;">25</td> <td style="text-align: center;">27</td> <td style="text-align: center;">100</td> <td style="text-align: center;">35</td> <td style="text-align: center;">25</td> <td style="text-align: center;">2</td> </tr>
</table>
<p>Not only are the starting characteristics different for the different character types, the characteristics progress at different rates for the different types as the character goes up in <i>level</i>. <i>Experimentoes</i>' characteristics progress randomly as one of the other types. The progression as characters increase in <i>level</i> is summarized in the following table.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Type</td> <td style="text-align: center;">Strength</td> <td style="text-align: center;">Mana</td> <td style="text-align: center;">Energy</td> <td style="text-align: center;">Brains</td> <td style="text-align: center;">Magic</td> </tr> <tr> <td>Mag. User</td> <td style="text-align: right;">2.0</td> <td style="text-align: right;">75</td> <td style="text-align: right;">20</td> <td style="text-align: right;">6 </td> <td style="text-align: right;">2.75</td> </tr> <tr> <td>Fighter</td> <td style="text-align: right;">3.0</td> <td style="text-align: right;">40</td> <td style="text-align: right;">30</td> <td style="text-align: right;">3.0</td> <td style="text-align: right;">1.5 </td> </tr> <tr> <td>Elf</td> <td style="text-align: right;">2.5</td> <td style="text-align: right;">65</td> <td style="text-align: right;">25</td> <td style="text-align: right;">4.0</td> <td style="text-align: right;">2.0 </td> </tr> <tr> <td>Dwarf</td> <td style="text-align: right;">5</td> <td style="text-align: right;">30</td> <td style="text-align: right;">35</td> <td style="text-align: right;">2.5</td> <td style="text-align: right;">1   </td> </tr> <tr> <td>Halfling</td> <td style="text-align: right;">2.0</td> <td style="text-align: right;">30</td> <td style="text-align: right;">30</td> <td style="text-align: right;">4.5</td> <td style="text-align: right;">1   </td> </tr>
</table>
<p>The character type also determines how much gold a player may carry, how long until <i>rings</i> can overcome the player, and how much <i>poison</i> the player can withstand.</p> <h3>Spells</h3>
<p>During the course of the game, the player may exercise his/her magic powers. These cases are described below.</p> <dl> 
<dt><code>cloak</code></dt> 
<dd><i>magic level necessary</i>: 20 (plus level 7) <br/> <i>mana used</i>: 35 plus 3 per rest period <br/> Used during normal play. Prevents monsters from finding the character, as well as hiding the player from other players. His/her coordinates show up as '?' in the <code>players</code> option. Players cannot collect <i>mana</i>, find trading posts, or discover the <i>grail</i> while cloaked. Calling a monster uncloaks, as well as choosing this option while cloaked.</dd> 
<dt><code>teleport</code></dt> 
<dd><i>magic level necessary</i>: 40 (plus level 12) <br/> <i>mana used</i>: 30 per 75 moved <br/> Used during normal play. Allows the player to move with much more freedom than with the <code>move</code> option, at the price of expending mana. The maximum distance possible to move is based upon <i>level</i> and <i>magic level</i>.</dd> 
<dt><code>power blast</code></dt> 
<dd><i>magic level necessary</i>: none <br/> <i>mana used</i>: 5 times <i>level</i> <br/> Used during inter-terminal battle. Damage is based upon <i>magic level</i> and <i>strength</i>. Hits much harder than a normal hit.</dd> 
<dt><code>all or nothing</code></dt> 
<dd><i>magic level necessary</i>: none <br/> <i>mana used</i>: 1 <br/> Used while combating monsters. Has a 25% chance of working. If it works it hits the monster just enough to kill it. If it fails, it doesn't hit the monster, and doubles the monster's <i>quickness</i> and <i>strength</i>. Paralyzed monsters wake up much quicker as a result of this spell.</dd> 
<dt><code>magic bolt</code></dt> 
<dd><i>magic level necessary</i>: 5 <br/> <i>mana used</i>: variable <br/> Used while combating monsters. Hits the monster based upon the amount of <i>mana</i> expended and <i>magic level</i>. Guaranteed to hit at least 10 per <i>mana</i>.</dd> 
<dt><code>force field</code></dt> 
<dd><i>magic level necessary</i>: 15 <br/> <i>mana used</i>: 30 <br/> Used during monster combat. Throws up a shield to protect from damage. The shield is added to actual energy level, and is a fixed number, based upon maximum energy. Normally, damage occurs first to the shield, and then to the players actual <i>energy level</i>.</dd> 
<dt><code>transform</code></dt> 
<dd><i>magic level necessary</i>: 25 <br/> <i>mana used</i>: 50 <br/> Used during monster combat. Transforms the monster randomly into one of the 100 monsters from the monster file.</dd> 
<dt><code>increase might</code></dt> 
<dd><i>magic level necessary</i>: 35 <br/> <i>mana used</i>: 75 <br/> Used during combat with monsters. Increases strength up to a maximum.</dd> 
<dt><code>invisibility</code></dt> 
<dd><i>magic level necessary</i>: 45 <br/> <i>mana used</i>: 90 <br/> Used while fighting monsters. Makes it harder for the monster to hit, by temporarily increasing the player's <i>quickness</i>. This spell may be thrown several times, but a maximum level will be reached.</dd> 
<dt><code>transport</code></dt> 
<dd><i>magic level necessary</i>: 60 <br/> <i>mana used</i>: 125 <br/> Used during monster combat. Transports the monster away from the player. Success is based upon player's <i>magic</i> and <i>brains</i>, and the monster's <i>experience</i>. If it fails the player is transported instead. 60% of the time, the monster will drop any treasure it was carrying.</dd> 
<dt><code>paralyze</code></dt> 
<dd><i>magic level necessary</i>: 75 <br/> <i>mana used</i>: 150 <br/> Used during monster combat. “Freezes” the monster by putting its <i>quickness</i> slightly negative. The monster will slowly wake up. Success is based upon player's <i>magic</i> and the monster's <i>experience</i>. If it fails, nothing happens.</dd> 
<dt><code>specify</code></dt> 
<dd><i>magic level necessary</i>: none <br/> <i>mana used</i>: 1000 <br/> Used during monster combat only by <i>valar</i> or <i>council of the wise</i>. Allows the player to pick which monster to fight.</dd>
</dl> <h3>Monsters</h3>
<p>Monsters get bigger as one moves farther from the origin (0,0). Rings of distance 125 from the origin determine the size. A monster's <i>experience</i>, <i>energy level</i>, and <i>brains</i> are multiplied by the size. <i>Strength</i> is increased 50% per size over one, and <i>quickness</i> remains the same, regardless of size.</p>
<p>Also, nastier monsters are found as one progress farther out from the origin. Monsters also may flock. The percent chance of that happening is designated as <i>flock%</i> in the monster listing. Monsters outside the first ring may carry treasure, as determined by their treasure type. Flocking monsters, and bigger monsters increase the chances of treasure.</p>
<p>Certain monsters have special abilities; they are as follows:</p>
<dl> 
<dt><i>Unicorn</i></dt> 
<dd>can only be subdued if the player is in possession of a <i>virgin</i>.</dd> 
<dt><i>Modnar</i></dt> 
<dd>has random characteristics, including treasure type.</dd> 
<dt><i>Mimic</i></dt> 
<dd>will pick another name from the list of monsters in order to confuse.</dd> 
<dt><i>Dark Lord</i></dt> 
<dd>very nasty person. Does not like to be hit (especially nicked), and many spells do not work well (or at all) against him. One can always <i>evade</i> from the <i>Dark Lord</i>.</dd> 
<dt><i>Leanan-Sidhe</i></dt> 
<dd>also a very nasty person. She will permanently sap <i>strength</i> from someone.</dd> 
<dt><i>Saruman</i></dt> 
<dd>wanders around with <i>Wormtongue</i>, who can steal a <i>palantir</i>. Also, <i>Saruman</i> may turn a player's gems into gold pieces, or scramble her/his stats.</dd> 
<dt><i>Thaumaturgist</i></dt> 
<dd>can transport a player.</dd> 
<dt><i>Balrog</i></dt> 
<dd>inflicts damage by taking away <i>experience</i>, not <i>energy</i>.</dd> 
<dt><i>Vortex</i></dt> 
<dd>may take some <i>mana</i>.</dd> 
<dt><i>Nazgul</i></dt> 
<dd>may try to steal a <i>ring</i> or neutralize part of one's <i>brains</i>.</dd> 
<dt><i>Tiamat</i></dt> 
<dd>may take half a player's <i>gold</i> and <i>gems</i> and escape.</dd> 
<dt><i>Kobold</i></dt> 
<dd>may get nasty and steal one gold piece and run away.</dd> 
<dt><i>Shelob</i></dt> 
<dd>may bite, inflicting the equivalent of one <i>poison</i>.</dd> 
<dt><i>Assorted Faeries</i></dt> 
<dd>These are killed if attacking someone carrying <i>holy water</i>. These are <i>Cluricaun</i>, <i>Fir Darrig</i>, <i>Fachan</i>, <i>Ghille Dhu</i>, <i>Bogle</i>, <i>Killmoulis</i>, and <i>Bwca</i>.</dd> 
<dt><i>Lamprey</i></dt> 
<dd>may bite, inflicting 1/2 of a <i>poison</i>.</dd> 
<dt><i>Shrieker</i></dt> 
<dd>will call one of its (much bigger) buddies if picked upon.</dd> 
<dt><i>Bonnacon</i></dt> 
<dd>will become bored with battle, fart, and run off.</dd> 
<dt><i>Smeagol</i></dt> 
<dd>will try to steal a <i>ring</i> from a player, if given the chance.</dd> 
<dt><i>Succubus</i></dt> 
<dd>may inflict damage through a <code>force field</code>. This subtracts from <i>energy level</i> instead of any shield the player may have thrown up. This is a very easy way to die.</dd> 
<dt><i>Cerberus</i></dt> 
<dd>loves metal and will steal all the metal treasures from a player if able.</dd> 
<dt><i>Ungoliant</i></dt> 
<dd>can bite and poison. This inflicts five <i>poisons</i>, and also takes one from the player's <i>quickness</i>.</dd> 
<dt><i>Jabberwock</i></dt> 
<dd>may tire of battle, and leave after calling one of his friends (<i>Jubjub Bird</i> or <i>Bandersnatch</i>).</dd> 
<dt><i>Morgoth</i></dt> 
<dd>actually <i>Modnar</i>, but reserved for <i>council of the wise</i>, <i>valar</i>, and <i>ex-valar</i>. Fights with <i>Morgoth</i> end when either he or the player dies. His characteristics are calculated based upon the player's. The player is given the chance to ally with him. No magic, except <code>force field</code> works when battling <i>Morgoth</i>.</dd> 
<dt><i>Troll</i></dt> 
<dd>may regenerate its <i>energy</i> and <i>strength</i> while in battle.</dd> 
<dt><i>Wraith</i></dt> 
<dd>may make a player blind.</dd>
</dl> <h3>Treasures</h3>
<p>The various treasure types are as follows:</p>
<dl> 
<dt>Type zero</dt> 
<dd>none</dd> 
<dt>Type one</dt> 
<dd><i>power booster</i> - adds mana. <br/> <i>druid</i> - adds experience. <br/> <i>holy orb</i> - subtracts 0.25 sin.</dd> 
<dt>Type two</dt> 
<dd><i>amulet</i> - protects from cursed treasure. <br/> <i>holy water</i> - kills <i>assorted faeries</i>. <br/> <i>hermit</i> - reduces sin by 25% and adds some mana.</dd> 
<dt>Type three</dt> 
<dd><i>shield</i> - adds to maximum <i>energy level</i>. <br/> <i>virgin</i> - used to subdue a <i>unicorn</i>, or to give much <i>experience</i> (and some <i>sin</i>). <br/> <i>athelas</i> - subtracts one <i>poison</i>.</dd> 
<dt>Type four (scrolls)</dt> 
<dd><i>shield</i> - throws a bigger than normal <code>force field</code>. <br/> <i>invisible</i> - temporarily puts the finder's <i>quickness</i> to one million. <br/> <i>ten fold strength</i> - multiplies finder's strength by ten. <br/> <i>pick monster</i> - allows finder to pick next monster to battle. <br/> <i>general knowledge</i> - adds to finder's <i>brains</i> and <i>magic level</i>. <p>All the scrolls except <i>general knowledge</i> automatically call a monster. These preserve any spells that were already in effect, but are only in effect while in battle.</p> </dd> 
<dt>Type five</dt> 
<dd><i>dagger</i> - adds to <i>strength</i>. <br/> <i>armour</i> - same as a <i>shield</i>, but bigger. <br/> <i>tablet</i> - adds <i>brains</i>.</dd> 
<dt>Type six</dt> 
<dd><i>priest</i> - rests to maximum; adds <i>mana</i>, <i>brains</i>; and halves <i>sin</i>. <br/> <i>Robin Hood</i> - increases <i>shield</i> and adds permanently to <i>strength</i>. <br/> <i>axe</i> - like <i>dagger</i>, but bigger.</dd> 
<dt>Type seven</dt> 
<dd><i>charm</i> - protects from cursed treasure (used before <i>amulet</i>); used in conjunction with <i>blessing</i> to battle <i>Dark Lord</i>. <br/> <i>Merlyn</i> - adds <i>brains</i>, <i>magic</i>, and <i>mana</i>. <br/> <i>war hammer</i> - like an <i>axe</i>, but bigger.</dd> 
<dt>Type eight</dt> 
<dd><i>healing potion</i> - sets <i>poison</i> to -2, or subtracts two from <i>poison</i>, whichever is better. <br/> <i>transporter</i> - allows finder to move anywhere. <br/> <i>sword</i> - like a <i>war hammer</i>, but bigger.</dd> 
<dt>Type nine</dt> 
<dd><i>golden crown</i> - allows the player to become <i>king</i>, by going to (0,0). <br/> <i>blessing</i> - cuts <i>sin</i> to 1/3, adds <i>mana</i>, rests to maximum, kills <i>Dark Lord</i> with a <i>charm</i>, and gives bearer first hit on all monsters. <br/> <i>quicksilver</i> - adds to <i>quickness</i>.</dd> 
<dt>Type ten</dt> 
<dd><i>elven boots</i> - adds permanently to <i>quickness</i>.</dd> 
<dt>Type eleven</dt> 
<dd><i>palantir</i> - allows one to see all the other players; used by <i>council of the wise</i> to seek the <i>grail</i>.</dd> 
<dt>Type twelve/thirteen</dt> 
<dd><i>ring</i> - allows one to hit much harder in battle, etc.</dd>
</dl>
<p>Any treasure type 10-13 monsters may instead carry a type nine treasure.</p>
<p>A monster may also be carrying <i>gold</i> or <i>gems</i>. These are used at <i>trading posts</i> to buy things. A <i>gem</i> is worth 1000 gold pieces. Too much <i>gold</i> will slow a player down. One may carry 1000 plus 200 per <i>level</i> of <i>gold</i>. A <i>gem</i> weighs one half a gold piece. Monsters of treasure type 7 or higher may carry <i>gems</i>.</p>
<p>The chance of a cursed treasure is based upon treasure type. The more valuable treasures have a greater chance of being cursed. A cursed treasure knocks <i>energy level</i> very low, and adds 0.25 <i>poison</i>.</p> <h3>Rings</h3>
<p><i>Rings</i> are only carried by <i>nazguls</i> and <i>Dark Lords</i>. They come in four different flavors. All <i>rings</i> rest the player to maximum and cause him/her to hit much harder in battle with monsters (assuming one has chosen to use the <i>ring</i> for battle.)</p>
<p>Two types of <i>rings</i> are cursed and come either from <i>nazguls</i> or <i>Dark Lord</i>. After a few times of using these types, the player falls under the control of the <i>ring</i>, and strange, random things will occur. Eventually, the player dies, and gives his/her name to a monster on the file. Dying before the <i>ring</i> is used up also renames the monster.</p>
<p>The two remaining types of <i>rings</i> are much more benign. The one from a <i>nazgul</i> is good for a limited number of battle rounds, and will save the player from death if it was being used when he/she died. The one from <i>Dark Lord</i> is the same, except that it never is used up. <i>rings</i> disappear after saving someone from death. In general, cursed <i>rings</i> occur much more often than normal ones. It is usually not a good idea to pick one up. The only way to get rid of a <i>ring</i> is to have a monster steal it.</p> <h3>King</h3>
<p>A player may become <i>king</i> by finding a <i>crown</i> and going to (0,0). Players must have a <i>level</i> in the range of 10 to 1000 to be able to find a <i>crown</i>. When a player with one or more <i>crowns</i> reaches <i>level</i> 1000, the <i>crowns</i> are converted to <i>gold</i>.</p>
<p>Once a player is king, he/she may do certain things while in the Lord's Chamber (0,0). These are exercised with the <code>decree</code> ('0') option.</p>
<dl> 
<dt><code>transport</code></dt> 
<dd>This is done to another player. It randomly moves the affected player about. A <i>charm</i> protects from transports.</dd> 
<dt><code>curse</code></dt> 
<dd>This is done to another player. It is analogous to cursed treasure, but worse. It inflicts two <i>poison</i>, knocks <i>energy level</i> very low, and degrades the maximum energy. It also removes a <i>cloak</i>. A <i>blessing</i> protects from king's curses.</dd> 
<dt><code>energy void</code></dt> 
<dd>The king may put a number of these scattered about his/her kingdom as he/she pleases. If a player hits one, he/she loses <i>mana</i>, <i>energy</i>, and <i>gold</i>. The energy void disappears after being hit.</dd> 
<dt><code>bestow</code></dt> 
<dd>This is also done to another player. The king may wish to reward one or more loyal subjects by sharing his/her riches (<i>gold</i>). Or it is a convenient way to dispose of some unwanted deadweight.</dd> 
<dt><code>collect taxes</code></dt> 
<dd>Everyone pays 7% tax on all <i>gold</i> and <i>gems</i> acquired, regardless of the existence of a <i>king</i>. The king collects the accrued taxes with this option.</dd>
</dl>
<p>The <i>king</i> may also <code>teleport</code> anywhere for free by using the origin as a starting place.</p> <h3>Council of the Wise, Valar</h3>
<p>A player automatically becomes a member of the <i>council of the wise</i> upon reaching level 3000. Members of the council cannot have <i>rings</i>. Members of the council have a few extra options which they can exercise. These are exercised with the <code>intervene</code> ('8') option. All <code>intervene</code> options cost 1000 mana. One <code>intervene</code> option is to <code>heal</code> another player. This is just a quick way for that player to be rested to maximum and lose a little <i>poison</i>. The main purpose in life for members of the council is to seek the <i>Holy Grail</i>. This is done with a <i>palantir</i> under the <code>seek grail</code> option. The distance cited by the seek is accurate within 10%, in order not to make it too easy to find the grail. A player must have infinitesimally small <i>sin</i>, or else it's all over upon finding the grail. In order to help members of the council on their quest, they may <code>teleport</code> with greater ease.</p>
<p>Upon finding the grail, the player advances to position of <i>valar</i>. He/she may then exercise more and niftier options under <code>intervention</code>. These include all of the council members' options plus the ability to move other players about, bless them, and throw monsters at them. A <i>valar</i>'s blessing has the same effect as the treasure <i>blessing</i>, except that the affected player does not get his/her <i>blessing</i> flag set. All <code>intervention</code> options which affect other players age the player who uses them. <i>Valars</i> are essentially immortal, but are actually given five lives. If these are used up, the player is left to die, and becomes an <i>ex-valar</i>. A <i>valar</i> cannot <code>move</code>, <code>teleport</code>, or call monsters. (An exception to this is if the <i>valar</i> finds a <i>transporter</i>.) This is to allow him/her to dispose of excess <i>gold</i>. Any monsters which a <i>valar</i> encounters are based upon his/her size. Only one valar may exist at a time. The current valar is replaced when another player finds the grail. The valar is then bumped back to the council of the wise.</p> <h3>Wizard</h3>
<p>The <i>wizard</i> is usually the owner of the game, and the one who maintains the associated files. The <i>wizard</i> is granted special powers within the game, if it is invoked with the <code>-S</code> option. Otherwise, the <i>wizard</i> plays no different from other players. The <i>wizard</i> abilities are outlined below.</p>
<dl> 
<dt><code>change players</code></dt> 
<dd>When examining a player, (game invoked with <code>-x</code>, or use 'X' from within game), the <i>wizard</i> may also change the player.</dd> 
<dt><code>intervention</code></dt> 
<dd>The <i>wizard</i> may do all the <code>intervention</code> options. One extra option, <code>vaporize</code>, is added to kill any offensive players.</dd> 
<dt><code>super character type</code></dt> 
<dd>An extra character type is added. This character starts with the maximum possible in all statistics, selected from the other character types. A <i>super</i> character's statistics also progress at the maximum possible rate, selected from the other character types.</dd>
</dl> <h3>Special Places</h3>
<p>Certain regions of the playing grid have different names. In general, this is only to give the player some idea of his/her present location. Some special places do exist.</p>
<dl> 
<dt><i>Trading Posts</i></dt> 
<dd>These are located at |x| == |y| == n*n*100 for n = 1, 2, ..., 1000. Trading posts farther out have more things for sale. Be careful about cheating the merchants there, as they have short tempers. Merchants are dishonest about 5% of the time.</dd> 
<dt><i>Lord's Chamber</i></dt> 
<dd>This is located at (0,0). Only players with <i>crowns</i> may enter.</dd> 
<dt><i>Point of No Return</i></dt> 
<dd>This is located beyond 1.2e+6 in any direction. The only way to return from here is a <i>transporter</i> or to have a <i>valar</i> relocate the player.</dd> 
<dt><i>Dead Marshes</i></dt> 
<dd>This is a band located fairly distant from the origin. The first fourteen monsters (water monsters) can normally only be found here.</dd> 
<dt><i>Valhala</i></dt> 
<dd>This place is where the <i>valar</i> resides. It is associated with no particular coordinate on the playing grid.</dd>
</dl> <h3>Miscellaneous</h3>
<p>Once a player reaches <i>level</i> 5, the game will start to time out waiting for input. This is to try to keep the game a bit faster paced.</p>
<p>A <i>guru</i> will never be disgusted with your <i>sins</i> if they are less than one.</p>
<p>A <i>medic</i> wants half of a player's <i>gold</i> to be happy. Offering more than one has, or a negative amount will anger the <i>medic</i>, who will make the player worse (add one <i>poison</i>).</p>
<p>The <i>Holy Grail</i> does little for those who are not ready to behold it. Whenever anyone finds it, it moves. It is always located within 1e+6 in any compass direction of the origin.</p>
<p>There is a maximum amount of <i>mana</i> and <i>charms</i> a player may posses, based upon <i>level</i>. <i>Quicksilver</i> is always limited to to a maximum of 99.</p>
<p><i>Books</i> bought at a <i>trading post</i> increase <i>brains</i>, based upon the number bought. It is unwise, however to buy more than 1/10 of one's <i>level</i> in books at a time.</p>
<p>Players over level 10000 are automatically retired.</p>
<p>A <i>blindness</i> goes away in random time.</p>
<p>Players with <i>crowns</i> are identified with a '*' before their character type.</p> <h3>Inter-terminal Battle</h3>
<p>When two player's coordinates correspond, they may engage in battle. In general, the player with the highest <i>quickness</i> gets the first hit. If the two players are severely mismatched, the stronger player is drastically handicapped for the battle. In order to protect from being stuck in an infinite loop, the player waiting for response may time out. Options for battle are:</p>
<dl> 
<dt><code>fight</code></dt> 
<dd>Inflicts damage upon other person.</dd> 
<dt><code>run away</code></dt> 
<dd>Escape from battle. Has a 75% chance of working.</dd> 
<dt><code>power blast</code></dt> 
<dd>Battle spell.</dd> 
<dt><code>luckout</code></dt> 
<dd>One-time chance to try to win against the foe. Has a 10% chance of working.</dd>
</dl>
<p>Sometimes waits for the other player may be excessive, because he/she may be battling a monster. Upon slaying a player in battle the winner gets the other's <i>experience</i> and treasures. <i>Rings</i> do not work for inter-terminal battle.</p> <h2>AUTHORS</h2>
<p>Edward Estes, AT&amp;T Information Systems, Skokie, IL</p> <h2>BUGS</h2>
<p>All screen formats assume at least 24 lines by at least 80 columns. No provisions are made for when any of the data items get too big for the allotted space on the screen.</p>

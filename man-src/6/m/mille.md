---
title: "mille(6)"
name: "mille"
section: "6"
letter: "m"
url: "/docs/linux/man/6-mille/"
description: "mille – play Mille Bornes"
---

<p>mille – play Mille Bornes</p> <h2>SYNOPSIS</h2>
<pre><code>mille [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mille</i> plays a two-handed game reminiscent of the Parker Brother's game of Mille Bornes with you. The rules are described below. If a file name is given on the command line, the game saved in that file is started.</p>
<p>When a game is started up, the bottom of the score window will contain a list of commands. They are:</p>
<dl> 
<dt>P</dt> 
<dd>Pick a card from the deck. This card is placed in the `P' slot in your hand.</dd> 
<dt>D</dt> 
<dd>Discard a card from your hand. To indicate which card, type the number of the card in the hand (or “P” for the just-picked card) followed by a &lt;RETURN&gt; or &lt;SPACE&gt;. The &lt;RETURN or &lt;SPACE&gt; is required to allow recovery from typos which can be very expensive, like discarding safeties.</dd> 
<dt>U</dt> 
<dd>Use a card. The card is again indicated by its number, followed by a &lt;RETURN&gt; or &lt;SPACE&gt;.</dd> 
<dt>O</dt> 
<dd>Toggle ordering the hand. By default off, if turned on it will sort the cards in your hand appropriately. This is not recommended for the impatient on slow terminals.</dd> 
<dt>Q</dt> 
<dd>Quit the game. This will ask for confirmation, just to be sure. Hitting &lt;DELETE&gt; (or &lt;RUBOUT&gt;) is equivalent.</dd> 
<dt>S</dt> 
<dd>Save the game in a file. If the game was started from a file, you will be given an opportunity to save it on the same file. If you don't wish to, or you did not start from a file, you will be asked for the file name. If you type a &lt;RETURN&gt; without a name, the save will be terminated and the game resumed.</dd> 
<dt>R</dt> 
<dd>Redraw the screen from scratch. The command ^L (control `L') will also work.</dd> 
<dt>W</dt> 
<dd>Toggle window type. This switches the score window between the startup window (with all the command names) and the end-of-game window. Using the end-of-game window saves time by eliminating the switch at the end of the game to show the final score. Recommended for hackers and other miscreants.</dd>
</dl>
<p>If you make a mistake, an error message will be printed on the last line of the score window, and a bell will beep.</p>
<p>At the end of each hand or game, you will be asked if you wish to play another. If not, it will ask you if you want to save the game. If you do, and the save is unsuccessful, play will be resumed as if you had said you wanted to play another hand/game. This allows you to use the “<b>S</b>” command to reattempt the save.</p> <h2>AUTHOR</h2>
<p>Ken Arnold <br/> (The game itself is a product of Parker Brothers, Inc.)</p> <h2>SEE ALSO</h2>
<p>curses(3X), <i>Screen Updating and Cursor Movement Optimization:</i> <i>A Library Package</i>, Ken Arnold</p> <h2>CARDS</h2>
<p>Here is some useful information. The number in parentheses after the card name is the number of that card in the deck:</p>

<pre>Hazard	Repair	Safety

Out of Gas (2)	Gasoline (6)	Extra Tank (1)
Flat Tire (2)	Spare Tire (6)	Puncture Proof (1)
Accident (2)	Repairs (6)	Driving Ace (1)
Stop (4)	Go (14)	Right of Way (1)
Speed Limit (3)	End of Limit (6)

25 - (10), 50 - (10), 75 - (10), 100 - (12), 200 - (4)
</pre> <h2>RULES</h2>
<p><b>Object</b>: The point of this game is to get a total of 5000 points in several hands. Each hand is a race to put down exactly 700 miles before your opponent does. Beyond the points gained by putting down milestones, there are several other ways of making points.</p>
<p><b>Overview</b>: The game is played with a deck of 101 cards. <i>Distance</i> cards represent a number of miles traveled. They come in denominations of 25, 50, 75, 100, and 200. When one is played, it adds that many miles to the player's trip so far this hand. <i>Hazard</i> cards are used to prevent your opponent from putting down Distance cards. They can only be played if your opponent has a <i>Go</i> card on top of the Battle pile. The cards are <i>Out of Gas</i>, <i>Accident</i>, <i>Flat Tire</i>, <i>Speed Limit</i>, and <i>Stop</i>. <i>Remedy</i> cards fix problems caused by Hazard cards played on you by your opponent. The cards are <i>Gasoline</i>, <i>Repairs</i>, <i>Spare Tire</i>, <i>End of Limit</i>, and <i>Go</i>. <i>Safety</i> cards prevent your opponent from putting specific Hazard cards on you in the first place. They are <i>Extra Tank</i>, <i>Driving Ace</i>, <i>Puncture Proof</i>, and <i>Right of Way</i>, and there are only one of each in the deck.</p>
<p><b>Board Layout</b>: The board is split into several areas. From top to bottom, they are: <b>SAFETY AREA</b> (unlabeled): This is where the safeties will be placed as they are played. <b>HAND</b>: These are the cards in your hand. <b>BATTLE</b>: This is the Battle pile. All the Hazard and Remedy Cards are played here, except the <i>Speed Limit</i> and <i>End of Limit</i> cards. Only the top card is displayed, as it is the only effective one. <b>SPEED</b>: The Speed pile. The <i>Speed Limit</i> and <i>End of Limit</i> cards are played here to control the speed at which the player is allowed to put down miles. <b>MILEAGE</b>: Miles are placed here. The total of the numbers shown here is the distance traveled so far.</p>
<p><b>Play</b>: The first pick alternates between the two players. Each turn usually starts with a pick from the deck. The player then plays a card, or if this is not possible or desirable, discards one. Normally, a play or discard of a single card constitutes a turn. If the card played is a safety, however, the same player takes another turn immediately.</p>
<p>This repeats until one of the players reaches 700 points or the deck runs out. If someone reaches 700, they have the option of going for an <i>Extension</i>, which means that the play continues until someone reaches 1000 miles.</p>
<p><b>Hazard and Remedy Cards</b>: Hazard Cards are played on your opponent's Battle and Speed piles. Remedy Cards are used for undoing the effects of your opponent's nastiness.</p>
<p>    <b>Go</b> (Green Light) must be the top card on your Battle pile for you to play any mileage, unless you have played the <i>Right of Way</i> card (see below). <br/>     <b>Stop</b> is played on your opponent's <i>Go</i> card to prevent them from playing mileage until they play a <i>Go</i> card. <br/>     <b>Speed Limit</b> is played on your opponent's Speed pile. Until they play an <i>End of Limit</i> they can only play 25 or 50 mile cards, presuming their <i>Go</i> card allows them to do even that. <br/>     <b>End of Limit</b> is played on your Speed pile to nullify a <i>Speed Limit</i> played by your opponent. <br/>     <b>Out of Gas</b> is played on your opponent's <i>Go</i> card. They must then play a <i>Gasoline</i> card, and then a <i>Go</i> card before they can play any more mileage. <br/>     <b>Flat Tire</b> is played on your opponent's <i>Go</i> card. They must then play a <i>Spare Tire</i> card, and then a <i>Go</i> card before they can play any more mileage. <br/>     <b>Accident</b> is played on your opponent's <i>Go</i> card. They must then play a <i>Repairs</i> card, and then a <i>Go</i> card before they can play any more mileage. <br/>
</p>
<p><b>Safety Cards</b>: Safety cards prevent your opponent from playing the corresponding Hazard cards on you for the rest of the hand. It cancels an attack in progress, and <i>always entitles the player to an extra turn</i>. <br/>     <b>Right of Way</b> prevents your opponent from playing both <i>Stop</i> and <i>Speed Limit</i> cards on you. It also acts as a permanent <i>Go</i> card for the rest of the hand, so you can play mileage as long as there is not a Hazard card on top of your Battle pile. In this case only, your opponent can play Hazard cards directly on a Remedy card other than a Go card. <br/>     <b>Extra Tank</b> When played, your opponent cannot play an <i>Out of Gas</i> on your Battle Pile. <br/>     <b>Puncture Proof</b> When played, your opponent cannot play a <i>Flat Tire</i> on your Battle Pile. <br/>     <b>Driving Ace</b> When played, your opponent cannot play an <i>Accident</i> on your Battle Pile.</p>
<p><b>Distance Cards</b>: Distance cards are played when you have a <i>Go</i> card on your Battle pile, or a Right of Way in your Safety area and are not stopped by a Hazard Card. They can be played in any combination that totals exactly 700 miles, except that <i>you cannot play more than two 200 mile cards in one hand</i>. A hand ends whenever one player gets exactly 700 miles or the deck runs out. In that case, play continues until neither someone reaches 700, or neither player can use any cards in their hand. If the trip is completed after the deck runs out, this is called <i>Delayed Action</i>.</p>
<p><b>Coup Fourre</b>: This is a French fencing term for a counter-thrust move as part of a parry to an opponent's attack. In current French colloquial language it means a sneaky, underhanded blow. In Mille Bornes, it is used as follows: If an opponent plays a Hazard card, and you have the corresponding Safety in your hand, you play it immediately, even <i>before</i> you draw. This immediately removes the Hazard card from your Battle pile, and protects you from that card for the rest of the game. This gives you more points (see “Scoring” below).</p>
<p><b>Scoring</b>: Scores are totaled at the end of each hand, whether or not anyone completed the trip. The terms used in the Score window have the following meanings: <br/>     <b>Milestones Played</b>: Each player scores as many miles as they played before the trip ended. <br/>     <b>Each Safety</b>: 100 points for each safety in the Safety area. <br/>     <b>All 4 Safeties</b>: 300 points if all four safeties are played. <br/>     <b>Each Coup Fourre</b>: 300 points for each Coup Fourre accomplished.</p>
<p>The following bonus scores can apply only to the winning player. <br/>     <b>Trip Completed</b>: 400 points bonus for completing the trip to 700 or 1000. <br/>     <b>Safe Trip</b>: 300 points bonus for completing the trip without using any 200 mile cards. <br/>     <b>Delayed Action</b>: 300 points bonus for finishing after the deck was exhausted. <br/>     <b>Extension</b>: 200 points bonus for completing a 1000 mile trip. <br/>     <b>Shut-Out</b>: 500 points bonus for completing the trip before your opponent played any mileage cards.</p>
<p>Running totals are also kept for the current score for each player for the hand (<b>Hand Total</b>), the game (<b>Overall Total</b>), and number of games won (<b>Games</b>).</p>

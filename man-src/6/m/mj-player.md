---
title: "mj-player(6)"
name: "mj-player"
section: "6"
letter: "m"
url: "/docs/linux/man/6-mj-player/"
description: "xmj, mj-server, mj-player – programs for playing Mah-Jong"
---

<p>xmj, mj-server, mj-player – programs for playing Mah-Jong</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>xmj</b> [<b>--id </b><i>idnumber</i><b>]</b></dt> 
<dd>[<b>--server </b><i>address</i><b>]</b> <br/> <b> [</b><b>--name </b><i>playername</i><b>]</b> <br/> <b> [</b><b>--connect</b><b>]</b> <br/> <b> [</b><b>--show-wall</b><b> | </b><b>--no-show-wall</b><b>]</b> <br/> <b> [</b><b>--size N</b><b>]</b> <br/> <b> [</b><b>--animate | </b><b>--no-animate</b><b>]</b> <br/> <b> [</b><b>--tileset </b><i>directory</i><b>]</b> <br/> <b> [</b><b>--tileset-path </b><i>directory-path</i><b>]</b> <br/> <b> [</b><b>--dialogs-popup</b><b> | </b><b>--dialogs-below</b><b> | </b><b>--dialogs-central</b><b>]</b> <br/> <b> [</b><b>--use-system-gtkrc</b><b> | </b><b>--no-use-system-gtkrc</b><b>]</b> <br/> <b> [</b><b>--gtk2-rcfile </b><i>file</i><b>]</b> <br/> <b> [</b><b>--echo-server</b><b>]</b> <br/> <b> [</b><b>--pass-stdin</b><b>]</b> <br/> <b> [</b><b>--monitor</b><b>]</b></dd> 
<dt><b>mj-server</b> [<b>--server </b><i>address</i><b>] [</b><b>--timeout </b><i>seconds</i><b>]</b></dt> 
<dd>[<b>--pause </b><i>deciseconds</i><b>]</b> <br/> <b> [</b><b>--random-seats | --id-order-seats</b><b>]</b> <br/> <b> [</b><b>--disconnect-penalties </b><i>N1,N2,N3</i><b>]</b> <br/> <b> [</b><b>--end-on-disconnect</b><b>]</b> <br/> <b> [</b><b>--exit-on-disconnect</b><b>]</b> <br/> <b> [</b><b>--save-on-exit</b><b>]</b> <br/> <b> [</b><b>--option-file </b><i>file</i><b>]</b> <br/> <b> [</b><b>--load-game </b><i>file</i><b>]</b> <br/> <b> [</b><b>--no-id-required</b><b>]</b> <br/> <b> [</b><b>--no-manager</b><b>]</b> <br/> <b> [</b><b>--auth-basic </b><i>id:password</i><b>]*4</b> <br/> <b> [</b><b>--debug</b><b>]</b> <br/> <b> [</b><b>--logfile </b><i>file</i><b>]</b> <br/> <b> [</b><b>--no-special-scores</b><b>]</b> <br/> <b> [</b><b>--seed N</b><b>]</b> <br/> <b> [</b><b>--wallfile </b><i>file</i><b>]</b> <br/> <b> [</b><b>--hand-history</b><b>]</b> <br/> <b> [</b><b>--nohist</b><b>]</b></dd> 
<dt><b>mj-player</b> [<b>--id </b><i>idnumber</i><b>] [</b><b>--name </b><i>playername</i><b>]</b></dt> 
<dd>[<b>--server </b><i>address</i><b>] [</b><b>--password </b><i>password</i><b>]</b> <br/> <b> [</b><i>strategy options</i><b>]</b>  </dd>
</dl><h2>DESCRIPTION</h2>
<p>A set of three programs to play Mah-Jong on Unix systems, against people or programs, over the Internet.</p>
<dl> 
<dt><b>mj-server</b></dt> 
<dd>is the program that handles communications and control of the game; the rules and scoring are enforced there. Players, human or computer, connect to a server via the network.</dd> 
<dt><b>mj-player</b></dt> 
<dd>is a computer player. At present, it is fairly simplistic, having only offensive tactics with no knowledge of defensive play.</dd> 
<dt><b>xmj</b></dt> 
<dd>is the X client for human players.  </dd>
</dl> <h2>QUICK START</h2>
<p>If you don't want to read this long document: to start a game against three computer players, start <b>xmj</b>, select &quot;New local game...&quot; from the &quot;Game&quot; menu, and click &quot;Start Game&quot;. (Wait about ten seconds for everything to start up.)</p>
 <h2>OPTIONS</h2> <h3>All Programs</h3>
<dl> 
<dt><b>--server</b><i> address</i></dt> 
<dd>specifies the network address to listen on (for <b>mj-server</b>) or to connect to (for <b>mj-player</b> and <b>xmj</b>). If <i>address</i> contains a colon, it specifies an Internet socket, and should have the form <i>host:port</i> . If <i>address</i> does not contain a colon, it is interpreted as a Unix file name and a Unix socket is used. The default value for <i>address</i> is localhost:5000 . <i>address</i> can also be set in a dialog box in <b>xmj</b>.  </dd>
</dl> <h3>xmj and mj-player</h3>
<dl> 
<dt><b>--id</b><i> idnumber</i></dt> 
<dd>The server assigns a unique integer ID (which is currently just 1 to 4 in order of connection) to each player. This ID should be quoted when reconnecting to a game in progress (after, for example, losing a network connection or accidentally killing <b>xmj</b>). The default ID is 0, which denotes no pre-assigned ID.</dd> 
<dt><b>--name</b><i> name</i></dt> 
<dd>Players can give themselves names which will be used by client programs. This option specifies the name. For <b>xmj</b>, the default is the value of the environment variable LOGNAME, or failing that the username of the logged in user. For <b>mj-player</b>, the default is &quot;Robot(<i>PID</i>)&quot; where <i>PID</i> is the process id.  </dd>
</dl> <h3>xmj</h3>
<dl> 
<dt><b>--connect</b></dt> 
<dd>By default, <b>xmj</b> does not automatically connect to a server, but waits for the user to connect via a menu. If this option is specified, <b>xmj</b> immediately connects.</dd> 
<dt><b>--show-wall</b></dt> 
 
<dt><b>--no-show-wall</b></dt> 
<dd>Tells <b>xmj</b> (not) to display the wall. By default, the wall is shown only if running on a big enough screen. This option is also controllable via the Display Options preference panel.</dd> 
<dt><b>--size</b><i> number</i></dt> 
<dd>This option adjusts the size of the main window. It should be thought of as the length of a tile rack, measured in tiles. The default, and the largest value accepted, is 19, or 18 if on an 800x600 display. The smallest usable value is 14. This option is also controllable via the Display Options preference panel. <br/> If the <b>--show-wall</b> option is given, a <b>--size</b> smaller than 19 will have no effect.</dd> 
<dt><b>--animate</b></dt> 
 
<dt><b>--no-animate</b></dt> 
<dd>This option switches on (off) some animation. Not all tile movements are animated: only those that involve moving tiles to or from a hand from outside. This option is also controllable via the Display Options preference panel.</dd> 
<dt><b>--tileset</b><i> directory</i></dt> 
<dd><b>xmj</b> needs pixmaps to display the tiles and the tong box. This option tells it which directory to find them in. The default is set at compilation time; the default default is to use the compiled-in tiles.</dd> 
<dt><b>--tileset-path</b><i> directory-path</i></dt> 
<dd>This gives a colon-separated (or semicolon-separated under Microsoft Windows) list of directories in which to look for the directory named by the <b>--tileset</b> option.</dd> 
<dt><b>--dialogs-popup</b></dt> 
<dd>By default, most of the dialog boxes for player actions are part of the main window. If this option is used, they will instead appear as separate transient windows.</dd> 
<dt><b>--dialogs-below</b></dt> 
<dd>By default, dialog boxes appear in the centre of the table. If this option is given, dialogs (apart from some popups) are positioned below the table area. Please let me know which style you prefer!</dd> 
<dt><b>--dialogs-central</b></dt> 
<dd>The default: dialog boxes appear in the middle of the table. These options are also controllable via the Display Options preference panel.</dd> 
<dt><b>--gtk2-rcfile</b><i> file</i></dt> 
<dd>If xmj is compiled with GTK+2, this option specifies a GTK rc file to be used instead of the program's compiled-in style file. This may be used to change the appearance of the program. See description under the Display Options... panel for more details. The <i>file</i> should be an absolute filename; if it is relative, it will be sought in the current directory (Unix) or the program directory (Windows). This option is also controllable via the Display Options preference panel.</dd> 
<dt><b>--use-system-gtkrc</b></dt> 
 
<dt><b>--no-use-system-gtkrc</b></dt> 
<dd>When xmj is compiled with GTK+2, by default it ignores the system provided settings, to ensure a consistent behaviour across systems. If you wish it to use your system settings, set this option. This option is also controllable via the Display Options preference panel.</dd> 
<dt><b>--echo-server</b></dt> 
<dd>If this option is given, <b>xmj</b> will echo to stdout all the protocol messages received from the server. This option is for use in debugging.</dd> 
<dt><b>--pass-stdin</b></dt> 
<dd>If this option is given, <b>xmj</b> will send any text given on stdin to the server. This option is for use in debugging.</dd> 
<dt><b>--monitor</b></dt> 
<dd>If this option is given, <b>xmj</b> will send requests to the server only in direct response to user actions; it will take no action itself (and hence all auto-declaring and playing is also disabled). This option is for use in debugging.  </dd>
</dl> <h3>mj-server</h3>
<dl> 
<dt><b>--timeout</b><i> seconds</i></dt> 
<dd>When a discard is made, there is a limit on the time players have to claim it. This option sets the timeout; a value of zero disables it. The default is 15 seconds. <br/> This value can also be set via a GameOption request from a player.</dd> 
<dt><b>--pause</b><i> deciseconds</i></dt> 
<dd>This will make the server enforce a delay of <i>deciseconds</i>/10 seconds between each action in the game; the purpose is to slow programmed players down to human speed (or, in a teaching situation, to slow the game even more). The current server considers that 50 (i.e. 5 seconds) is the maximum reasonable value for this option. <br/> The option can also be requested by players, via a PlayerOption protocol request.</dd> 
<dt><b>--random-seats</b></dt> 
<dd>By default, players are seated in order of connection to the server. This option seats them randomly. It will become the default later.</dd> 
<dt><b>--id-order-seats</b></dt> 
<dd>This option causes the players to be seated in numerical order of their ids. It is used by the xmj program to make the New local game.. work as expected.</dd> 
<dt><b>--disconnect-penalties <i>N1,N2,N3</i></b></dt> 
<dd>This specifies the penalties applied by the following option for players who disconnect before the end of a game. <i>N1</i> is the penalty for disconnecting in the middle of a hand; <i>N2</i> at the end of a hand but in the middle of a round; <i>N3</i> at the end of a round (other than end of game). They all default to 0 if not specified.</dd> 
<dt><b>--end-on-disconnect</b></dt> 
<dd>If this option is given, a disconnection by one player will gracefully terminate the game. Mid-hand, the hand is declared a wash-out; after Mah-Jong has been declared, then if a losing player disconnects, their tiles are shown, the hand is scored, and then the game ends; if a winning player disconnects, the hand is a wash-out. The disconnecting player may be assigned a penalty, according to the <b>--disconnect-penalties</b> option, which will be included in the scores printed out by the server. (The penalties will not be visible to the other players.)</dd> 
<dt><b>--exit-on-disconnect</b></dt> 
<dd>If this option is given, the server will quit if any player disconnects, rather than waiting indefinitely for reconnection.</dd> 
<dt><b>--save-on-exit</b></dt> 
<dd>If this option is given, the server will save the state of the game if it quits as a result of a player disconnecting. (It will not save the state if it quits as the result of an internal error.)</dd> 
<dt><b>--option-file</b><i> file</i></dt> 
<dd>This names a file of protocol commands which will be applied to every game when it starts. Its main purpose is to set non-default game options, via the GameOption protocol message (note that this is a CMsg, not a PMsg). However, users will normally set options and preferences via the <b>xmj</b> control panel, not by this means.</dd> 
<dt><b>--load-game</b><i> file</i></dt> 
<dd>This names a file containing a saved game (as a suitable sequence of protocol commands). The server will load the game; clients connecting will be treated as if they had disconnected and rejoined the game.</dd> 
<dt><b>--no-id-required</b></dt> 
<dd>In the most common case of resuming a saved game, namely one human playing against three robots, the robots will not have the same names or ids as the robots in the original game. This option tells the server that if it cannot match a reconnecting player by id or name, it should anyway match it to one of the previously disconnected players. (In this case, the human normally connects first with the same name, so is correctly matched.)</dd> 
<dt><b>--no-manager</b></dt> 
<dd>Usually, the first player to connect becomes the game manager, and can change all the game settings. If this option is given, no player will be allowed to change the game settings.</dd> 
<dt><b>--auth-basic</b><i> id:password</i></dt> 
<dd>This provides basic (insecure, since the password is transmitted in plaintext) authorization: the player with id <i>id</i> must give the specified password to connect. Note that if this argument is given, it must be given four times, once for each authorized player - any player id not mentioned will not be allowed to connect. A player may be allowed to connect without a password by making <i>password</i> empty.</dd> 
<dt><b>--debug</b></dt> 
<dd>This enables various debugging features. In particular, it enables protocol commands that allow one to change the tiles in a hand...</dd> 
<dt><b>--logfile</b><i> file</i></dt> 
<dd>The server will write a complete record of the game to <i>file</i>; this will be quite large, and is only useful for automatic comparison of different computer players.</dd> 
<dt><b>--no-special-scores</b></dt> 
<dd>This option suppresses the scoring of points and doubles for flowers and seasons. It is primarily intended for running tests of different players; for human use, a game option will be provided to eliminate the specials altogether.</dd> 
<dt><b>--seed</b><i> n</i></dt> 
<dd>This option specifies the seed for the random number functions. Used for repeatable tests.</dd> 
<dt><b>--wallfile</b><i> file</i></dt> 
<dd>This names a file containing space separated tile codes giving the wall; used for repeatable tests. (This is a testing option; it is not robust.)</dd> 
<dt><b>--hand-history</b></dt> 
<dd>This is an option to facilitate certain automatic analyses; if set, a history of each hand is dumped to the file hand-NN.mjs .</dd> 
<dt><b>--nohist</b></dt> 
<dd>Another option only used in automatic comparison: this saves some CPU time by disabling the book-keeping required to allow players to disconnect and reconnect.  </dd>
</dl> <h3>mj-player</h3>
<dl> 
<dt><b>--password</b><i> password</i></dt> 
<dd>sets the password if basic authorization is in use.</dd> 
<dt><i>strategy options</i></dt> 
<dd>The player has some options which can be used to change its &quot;personality&quot;. The meanings are rather approximate, since they actually change parameters which are used in a rather complex way, but the idea is right. These options, each of which takes a floating point value in the given range, are:</dd> 
<dt><b>--randomness 0.0 .. 1.0</b></dt> 
<dd>The most generally useful option: adds random noise to the player's choice calculations, thus reducing its skill level. Values above 1.0 are possible, but don't seem to make matters worse. The dumbed-down players are still not stupid.</dd> 
<dt><b>--chowness -1.0 .. 1.0</b></dt> 
<dd>This affects how much the player likes chows: at 1.0, it will go all out for the chicken hand, at -1.0 it will never chow. The default is 0.0.</dd> 
<dt><b>--hiddenness 0.0 .. 1.0</b></dt> 
<dd>Increasing this makes the player reluctant to make exposed sets. At 1.0, it will never claim (except possibly to go mah-jong). The default is 0.0.</dd> 
<dt><b>--majorness 0.0 .. 1.0</b></dt> 
<dd>Increasing this biases the player towards collecting major tiles. At 1.0, it will discard all minor tiles, if possible. The default is 0.0.</dd> 
<dt><b>--suitness 0.0 .. 1.0</b></dt> 
<dd>Increasing this makes the player try to go for one-suit hands. The default is 0.0</dd>
</dl>
<p>In practice, the <b>--majorness</b> option seems not to be very useful, but the other options change the personality without completely destroying the playing ability.</p>
<p>In fact, all these options take a comma-separated list of values, which allows the specifications of a set of strategies, which the player will switch between. In this case, the <b>--hysteresis</b> <b></b><i>hhh</i><b> option specifies how much better a strategy should be to</b> <b>switch to it. However, use of this option, and multiple strategies, is</b> <b>probably only useful if you first read the code to see how it works.</b></p>
 <h2>USING THE XMJ PROGRAM</h2>
<p>The main window contains a menu-bar and a table area; the table is in a tasteful shade of dark green. The table displays a stylized version of the game: stylized in that there is no jazzy graphics or perspective, and the tiles are not intended to be pictures of real objects, and so on. Otherwise, the layout is as one would expect of a real game. However, the wall may or may not be displayed, depending on option settings and screen size. (See above.)</p>
<p>Specifically, the four players are arranged around the four edges of the table, with &quot;us&quot; at the bottom. For each player, the concealed tiles are displayed nearest the edge of the table; our own tiles are visible, the other players' tiles are face-down. The rightmost concealed tile of other players is highlighted in red when it is their turn to discard.</p>
<p>In front of the concealed tiles are (to the player's left) any declared sets, and (to the player's right) flowers and seasons, and the tong box if the player is East. The tong box displays the wind of the round in a white circle. If necessary, the flowers and seasons will overflow into the concealed row.</p>
<p>The discards are displayed face-up in the middle of the board: they are laid down in order by each player, in the natural orientation. TODO: add options to display discards randomly, or face-down. If animation (see <b>--animate</b> option) is not being used, then the most recent discard will be highlighted in red.</p>
<p>The name of a face-up tile can be displayed by right-clicking in the tile. Alternatively, the Tiletips display option can be set, in which case the name of a tile is displayed whenever the mouse enters it.</p>
<p>Our tiles are displayed in sorted order, which happens to be Bamboos (1-9), Characters (1-9), Circles (1-9), Winds (ESWN), Dragons (RWG), Flowers, Seasons. We can also arrange the tiles ourselves - see the &quot;Sort tiles in hand&quot; display preference described below.</p>

<p>Actions are generally carried out by clicking a button in a dialog box that appears in the middle of the board. For many actions, a tile must be selected. A tile is selected or unselected by single-clicking it; when selected, it appears as a depressed button. The program will generally pre-select a sensible tile: specifically: <br/> during the initial declaration of special tiles, the rightmost special is selected; <br/> after we draw a tile from the wall, the drawn tile is selected; <br/> when declaring concealed sets after going Mah Jong, the first undeclared tile is selected.</p>
<p>To describe the possible actions, let us run through the course of a game.</p>
<p>First select &quot;New local game...&quot; from the &quot;Game&quot; menu. A panel will appear. The default options are to play a game against the computer, so click &quot;Start Game&quot;. After a second or two, a game will start. (NOTE: this assumes correct installation. If this fails, start a server and players manually, and use the &quot;Join server...&quot; menu item.)</p>
<p>The first thing that happens is a dialog box &quot;Ready to start next hand&quot;. The server will not start playing a hand until all players have indicated their willingness to continue play.</p>
<p>Next, the tiles are dealt. Then each player in turn is expected to declare flowers and seasons. When it is our turn, a dialog will appear with the following buttons:</p>
<dl> 
<dt>Declare</dt> 
<dd>declare the selected flower or season. (Note: the program auto-selects the rightmost special tile.) If no tile is selected, this finishes declarations. This button will not appear if the game is being played without flowers and seasons.</dd> 
<dt>Kong</dt> 
<dd>If we have a concealed kong, we can declare it now with this button.</dd> 
<dt>Finish</dt> 
<dd>Finish declaring specials and kongs.</dd>
</dl>
<p>When all players have finished declaring specials and kongs, a dialog box appears, asking (on East's behalf) permission to continue.</p>
<p>During play, when we draw a tile from the wall, it will be auto-selected. We may also of course select a different tile. A dialog will appear giving us the following possibilities:</p>
<dl> 
<dt>Discard</dt> 
<dd>discard the selected tile. This button also serves to declare a flower or season, and the label changes to &quot;Declare&quot; when one is selected.</dd> 
<dt>&amp;Calling</dt> 
<dd>discard the selected tile and declare a calling hand. This button is only shown when calling is allowed (by default, only Original Call is allowed).</dd> 
<dt>Kong</dt> 
<dd>declare a concealed kong of the selected tile, or add the selected tile to an exposed pung, as appropriate. <b>Note:</b> In most rules, a concealed kong can only be declared (or a tile added to an existing pung) immediately after drawing from the wall, but not after claiming somebody else's discard. Up to and including version 1.10, the server enforced this rule strictly. As from version 1.11, it allows a tile to be added to a pung that you have just claimed: in real life, this corresponds to correcting your Pung! claim to a Kong! claim, which is allowed by all rules. (Obscure note: if you are playing the KongHas3Types option, the resulting kong will be counted as annexed, instead of the exposed kong that would have resulted from a genuine change of claim. This is a bug, but not worth the trouble of fixing.)</dd> 
<dt>Mah Jong!</dt> 
<dd>declare Mah Jong! (no selection needed)</dd>
</dl>
<p>If the wall is not being shown, the dialog will note the number of tiles left in the live wall.</p>
<p>A tile can also be discarded simply by double-clicking it.</p>
<p>When another player discards, a dialog appears to allow us to claim it. If the dialogs are in the middle of the table, the dialog displays the tile in a position and orientation to indicate the player who discarded; if the dialogs are at the bottom, this is not done, to save space. In any case the dialog displays the name of the tile, and buttons for the possible claims. If the wall is not being shown, the dialog will note the number of tiles left in the live wall. There is also a `progress bar' which shows how time is running out. The buttons use one variant of traditional English terminology, viz:</p>
<dl> 
<dt>No claim</dt> 
<dd>we don't claim this tile. If there is no timeout in operation, it is necessary to click this to indicate a &quot;pass&quot;, and in any case it is desirable to speed up play.</dd> 
<dt>Chow</dt> 
<dd>claim for a sequence. If our claim is successful and there is more than one possible sequence to be made, a dialog will appear asking us to specify which one.</dd> 
<dt>Pung</dt> 
<dd>claim for a triplet.</dd> 
<dt>Kong</dt> 
<dd>claim for quadruplet.</dd> 
<dt>Mah Jong!</dt> 
<dd>claim for Mah Jong. If the claim succeeds, a dialog box will appear asking whether we want the tile for &quot;Eyes&quot;, &quot;Chow&quot;, &quot;Pung&quot;, or a &quot;Special Hand&quot; (such as Thirteen Unique Wonders). (The term &quot;Eyes&quot; is used instead of &quot;Pair&quot; so that in the keyboard accelerators, E can be used, leaving P for &quot;Pung&quot;.)</dd>
</dl>
<p>When a player (including us) claims, the word &quot;Chow!&quot; etc. will appear (in big letters on a yellow background, by default) for a couple of seconds above the player's tiles.</p>
<p>When all players have claimed, or timed out, the successful claim is implemented; no additional announcement is made of this.</p>
<p>If a player adds a tile to an exposed pung, and that tile would give us Mah Jong, then a dialog box pops up to ask whether we wish to rob the kong.</p>
<p>After somebody goes Mah Jong, we are asked to declare our concealed sets. A dialog appears with buttons for &quot;Eyes&quot;, &quot;Chow&quot;, &quot;Pung&quot;. To declare a set, select a tile, which must be the <b>first</b> tile in the set for a chow, and click the appropriate button. (If we are going Mah Jong, the first undeclared tile is auto-selected.) When finished, click &quot;Finished&quot; to reveal the remaining tiles to the other players. If we are the winner, there will be a button for &quot;Special Hand&quot;: this is used to declare hands of non-standard shape, such as Thirteen Unique Wonders. (Note: the Seven Pairs hand, if in use, should be declared by means of the &quot;Eyes&quot; button, not the &quot;Special Hand&quot; button.)</p>
<p>At this point, a new top-level window appears to display the scoring information. The scoring is done entirely by the server, not by the players; the server sends a text description of the score calculation, and this is displayed for each player in the Scoring window. The information in the Scoring window remains there until the next hand is scored; the window can be brought up at any time via the &quot;Show&quot; menu.</p>
<p>Finally, the &quot;continue with next hand&quot; dialog appears. The hand just completed will remain visible on the table until the next hand starts.</p>

<p><b>Keyboard Accelerators</b> <br/> There are keyboard accelerators for all the actions in the course of play. For selecting tiles, the Left and Right arrow keys can be used to move the selection left or right along the row of tiles. In all dialogs, Space or Return will activate the shadowed button, which is usually the commonest choice. Each button can also be activated by typing the underlined letter. (In the Windows GTK1 build, use l (ell) and r instead of Left and Right. The button accelerators do not work, for reasons unknown to me.) <br/> The menus are also accessible via accelerators. To open a menu, press Meta-X (Alt-X on Windows), where X is the underlined letter in the menu name. (Meta-X is often (confusingly) Alt-X on Linux systems.) Then each entry has an underlined letter which if pressed will activate it.</p>

<p>An additional top-level window showing the state of the game can be obtained by selecting &quot;Game info&quot; from the &quot;Show&quot; menu.</p>

<p>A record of the scores so far in the game can be found by selecting &quot;Scoring history&quot; from the &quot;Show&quot; menu. The players are listed in board order, with the original east marked by @. In each hand, the player's hand score appears in parentheses, and then their gain or loss for the hand, beneath which is the running total</p>

<p>There is also a facility for sending text messages to the other players. Select &quot;Messages&quot; from the &quot;Show&quot; menu, and a window will appear: in the top is a display of all messages sent, and below is a single line in which you can enter your message. It will be sent when you hit Return. The message window pops up automatically whenever a message is received, unless prevented by a display preference. If the &quot;Display status and messages in main window&quot; display option is set, then this window will instead appear in the main window, above the table. In that case, there is a checkbox &quot;Keep cursor here&quot; next to the message entry line. Checking this box will ensure that the keyboard focus stays in the message entry field, even when you click on buttons in the game. (Consequently, you will be unable to use keyboard accelerators while this option is checked.)</p>
 <h3>Starting games and re-connecting</h3>
<p>The &quot;Game&quot; menu has the &quot;New local game...&quot; item to start a new game on your local computer, and the &quot;Join server...&quot; item to connect to an existing game. The dialogs for both these have the following entries:</p>
<dl> 
<dt>Checkboxes for Internet/Unix server</dt> 
<dd>These specify whether the server is listening on an Internet socket or a Unix socket. If an Internet (TCP) socket, the host name (&quot;Join Game...&quot; only) and port number should be entered in the appropriate boxes; if a Unix socket, the file name of the socket may be entered, or if it is left blank, a temporary file will be used. These fields are remembered from game to game.</dd> 
<dt>&quot;Player ID&quot; and &quot;Name&quot; fields</dt> 
<dd>The &quot;Player ID&quot; should be left at 0, unless reconnecting to an existing game, in which case it should be the ID assigned by the server on first connecting to that game. The &quot;Name&quot; field can be anything. When reconnecting to an existing game, if the ID is given as 0, the server will try to use the &quot;Name&quot; to identify the player. (This may not be true in future.) The &quot;Name&quot; field is remembered from game to game.</dd>
</dl>
<p>The &quot;Join server...&quot; dialog then simply has a &quot;Connect&quot; button to establish the connection. The &quot;New local game...&quot; has the following fields:</p>
<dl> 
<dt>For each of three further players,</dt> 
<dd>A checkbox to say whether to start a computer player. (Some of) these should be unchecked if you wish other humans to join the games. If checked, there is a text entry to set the players' names, and a text entry field in which options can be given to the players; the latter should only be used if you understand the options! The options are remembered from game to game.</dd> 
<dt>An &quot;allow disconnection&quot; checkbox</dt> 
<dd>If this is checked, the server that is started will continue to run even if players disconnect. If it is not checked, the server will quit if any player disconnects. If you are playing one against the computer, this should generally be left unchecked, in order to avoid server processes accidentally being left lying around. If playing against people, it should be checked, to allow players to go away, or to guard against network outages.</dd> 
<dt>As &quot;save game state on exit&quot; checkbox</dt> 
<dd>If this is checked, the server will save the game state (see below on on saving and resuming games) when a player disconnects and causes it to quit.</dd> 
<dt>A &quot;seat players randomly&quot; checkbox</dt> 
<dd>If this is left unchecked, players will be initially seated as East, South, West, North in order of connection. (We always connect first.) If it is checked, the seating will be random.</dd> 
<dt>A &quot;robot difficulty&quot; numeric entry field</dt> 
<dd>values from 0 to 10 making the robots more skilful. Actually, lower values effectively make the robots a bit tired, so they make mistakes. Beginners probably want 0 to stand a chance of winning sometimes.</dd> 
<dt>A numeric entry field</dt> 
<dd>to specify the time limit for claiming discards. If set to 0, there will be no time limit.</dd> 
<dt>A button to start the game</dt> 
<dd>Note that it takes a few seconds to start a game, during which time the dialog stays up with the button pressed. (TODO: fix this!)  </dd>
</dl> <h3>Saving and resuming games</h3>
<p>At any time during the play of a game, you can choose the &quot;Save&quot; entry from the &quot;Game&quot; menu. This causes the server to save the current state of the game in a file. The file will be named <b>game-</b><i>date</i><b>.mjs</b> by default; if a name has previously been specified, or if the game was resumed from a file, that name will be used. To specify a name, use the &quot;Save as...&quot; entry in the &quot;Game&quot; menu. Note that for security, directories cannot be specified (except by resuming a game), so the file will be created in the working directory of the server.</p>
<p>To resume a saved game, use the &quot;Resume game...&quot; entry from the &quot;Game&quot; menu. This is just like the &quot;New local game...&quot; panel, but it has a box to specify the file containing the saved game. You can either type the file name into the box, or click the &quot;Browse...&quot; button to get a file chooser dialog. (File chooser not available on Windows GTK1 build.)</p>
 <h3>Setting display and game options</h3>
<p>The &quot;Options&quot; menu of <b>xmj</b> brings up panels to set various options related to the display and to the game rules. Most of these options can be stored in the preferences file, which is <b>.xmjrc</b> in your home directory on Unix, and <b>xmj.ini</b> in your home (whatever that means) directory on Microsoft Windows.</p>
 <h3>Display Options</h3>
<p>This panel controls options related to the local display. At the bottom are three buttons: &quot;Save &amp; Apply&quot; applies changes and saves them in the preferences file for future sessions; &quot;Apply (no save)&quot; applies any changes, but does not save them; &quot;Cancel&quot; ignores changes. Note that many display options can also be controlled by command-line arguments; if an option is specified both in the preferences file and on the command line, the command line takes priority.</p>
<dl> 
<dt>Position of action dialogs.</dt> 
<dd>This determines where the dialogs for user actions in the game are popped up; see the description of the <b>--dialogs-central</b> etc. options above. This option is stored in the preferences file as <br/> Display DialogPosition <i>posn</i> <br/> where <i>posn</i> is one of &quot;central&quot;, &quot;below&quot; or &quot;popup&quot;.</dd> 
<dt>Animation</dt> 
<dd>determines whether tile movements are animated (see the <b>--animate</b> option above). This option is stored in the preferences file as <br/> Display Animate <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Display status and messages in main window</dt> 
<dd>puts the game status and message (chat) windows in the main window, above the table, instead of having separate popup windows. This option is stored in the preferences file as <br/> Display InfoInMain <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Don't popup scoring/message windows</dt> 
<dd>will prevent the automatic popup of the scoring window at the end of a hand, the message window on the arrival of a message, and the game status window at the end of the game. This option is stored in the preferences file as <br/> Display NoPopups <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Tiletips always shown</dt> 
<dd>means that the name of a tile is displayed whenever the mouse enters it, and the name of the selected tile is always shown. (Otherwise, right-click to display the name.) This option is stored in the preferences file as <br/> Display Tiletips <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Rotate player info text</dt> 
<dd>determines whether the player information labels on the main board are rotated vertically for the left and right players, or kept horizontal. The default is to rotate them. This option is stored in the preferences file as <br/> Display RotateLabels <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Show when players are thinking</dt> 
<dd>When this is on, &quot;...&quot; will be displayed in other player's claim alerts while they are &quot;thinking&quot;, that is, have not yet claimed or passed. This option requires a recent server. The default is off. This option is stored in the preferences file as <br/> Display ThinkingClaim <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Alert on possible mah-jong</dt> 
<dd>determines whether to pop up an alert when a discard or drawn tile makes mah-jong possible. Beware that only the server knows the full rules, so this is not infallible. The default is off. This option is stored in the preferences file as <br/> Display AlertMahjong <i>bool</i> <br/> where <i>bool</i> is &quot;0&quot; or &quot;1&quot;.</dd> 
<dt>Display size</dt> 
<dd>This drop-down list specifies the size of the display. The size should be thought of as the length of a tile rack. This is only relevant if the wall is not being displayed. Values range from 14 to 19; if &quot;(auto)&quot; (the default) is specified, the client tries to choose a size as big as will fit in the display. This option can also be specified by the command line <b>--size</b> argument. This option is stored in the preferences file as <br/> Display Size <i>n</i></dd> 
<dt>Show the wall</dt> 
<dd>&quot;always&quot; is equivalent to the <b>--show-wall</b> option; &quot;never&quot; is equivalent to the <b>--no-show-wall</b> option; and &quot;when room&quot; is the default. This option is stored in the preferences file as <br/> Display ShowWall <i>when</i> <br/> where <i>when</i> is one of &quot;always&quot;, &quot;when-room&quot; or &quot;never&quot;.</dd> 
<dt>Sort tiles in hand</dt> 
<dd>By default, the program maintains your own tiles in sorted order. If you prefer to leave them unsorted (which is often recommended in real life, to avoid giving information to your opponents), or to arrange them yourself, you can set this option to &quot;never&quot;, or to &quot;on deal&quot; if you want them to be sorted at the beginning, but then left alone. To rearrange tiles, use the Shift-Left and Shift-Right (i.e. the left and right arrow keys while holding Shift) - these move the selected tile left or right in your hand. (In the Windows GTK1 build, use L (Shift-l) and R (Shift-r) instead.) On GTK2 builds, you can also drag a tile to its new position with the mouse. This option is stored in the preferences file as <br/> Display SortTiles <i>when</i> <br/> where <i>when</i> is one of &quot;always&quot;, &quot;deal&quot; or &quot;never&quot;.</dd> 
<dt>Iconify all windows with main</dt> 
<dd>If this option is set (the default), then when the main xmj window is iconified, (almost) all other open windows such as dialogs will also be iconified; when the main window is uniconified, the other windows will also be uniconified. If it is not set, all windows are independent of one another. This option is stored in the preferences file as <br/> Display IconifyDialogs <i>bool</i> <br/> This option is not currently supported under Microsoft Windows.</dd> 
<dt>Tileset</dt> 
<dd>this is the tile pixmap directory, also given by the <b>--tileset</b> option. This option is stored in the preferences file as <br/> Display Tileset <i>dirname</i></dd> 
<dt>Tileset Path</dt> 
<dd>this is the search path for tileset directories, also given by the <b>--tileset-path</b> option. This option is stored in the preferences file as <br/> Display TilesetPath <i>search-path</i></dd> 
<dt>Main font selection...</dt> 
<dd>This button brings up a font selection dialog to choose the font used in buttons, menus, etc. in the client. This option is stored in the preferences file as <br/> Display MainFont <i>font-name</i> <br/> where <i>font-name</i> is a font name, which may be an X LFD in the Unix GTK+1 version, or a Pango font name in the Windows and Unix GTK+2 versions.</dd> 
<dt>Text font selection...</dt> 
<dd>This button brings up a font selection dialog to choose the font used in text display (such as scoring info and chat) in the client. This option is stored in the preferences file as <br/> Display TextFont <i>font-name</i></dd> 
<dt>Table colour selection...</dt> 
<dd>Unaccountably, not everybody likes my choice of dark green for the table background. This button brings up a colour selection box to allow the table colour to be changed.This option is stored in the preferences file as <br/> Display TableColour <i>col</i> <br/> where <i>col</i> is a GTK colour specification. The format depends on whether xmj is built with GTK+1 - in which case it is an X color of the form rgb:RRRR/GGGG/BBBB - or GTK+2 - in which case it is a GTK2 color of the form #RRRRGGGGBBBB. GTK+2 programs will convert an old GTK1 specification.</dd> 
<dt>Gtk2 Rcfile:</dt> 
<dd>In the GTK+2 build, xmj by default ignores completely the system and user settings for look and feel, and uses its own built in settings. These settings use the Clearlooks theme, if it is available, to provide a simple but clean look with slightly rounded tiles; and fall back to a plain theme, as compact as possible with the standard engine. If you wish, you can use this option to specify the name of a GTK rcfile which will be read instead of the built in settings. A minimal set of settings will be read before your file is read. Such a file can specify many details of the appearance, provided that you know how to write a GTK rcfile. You will need to know that xmj uses the following styles and bindings: <br/> gtk-font-name = <i>fontname</i> <br/> can be used to change the overall font used by widgets. This will overridden by the font specified by the Main Font option, if set. <br/> style &quot;table&quot; <br/> is used to give the green (or whatever you set) colour to the table. All widgets that should have this style are named &quot;table&quot;, so the appropriate binding (already set in the minimal set) is <br/> widget &quot;*.table&quot; style &quot;table&quot; <br/> style &quot;playerlabel&quot; <br/> is used to give the white text colour to the player status labels in the corners of the board (if shown). All widgets that should have this style are named &quot;playerlabel&quot;, so the appropriate binding (already set in the minimal set) is <br/> widget &quot;*.playerlabel&quot; style &quot;playerlabel&quot; <br/> style &quot;tile&quot; <br/> is used in the default settings for all widgets named &quot;tile&quot;, which are all tiles except the tiles in your own concealed hand. This style is not used in the minimal settings, but if set it should be bound with <br/> widget &quot;*.tile&quot; style &quot;tile&quot; <br/> style &quot;mytile&quot; <br/> is used in the default settings for the concealed tiles in your hand, which are active buttons. These tiles are all named &quot;mytile&quot;. This style is not used in the minimal settings, but if set it should be bound with <br/> widget &quot;*.mytile&quot; style &quot;mytile&quot; <br/> style &quot;claim&quot; <br/> is used to set the yellow background and large font of the claim announcement popups. These popups are named &quot;claim&quot;, so the appropriate binding (already set in the minimal set) is <br/> widget &quot;*.claim&quot; style &quot;claim&quot; <br/> style &quot;text&quot; <br/> is used to change the font for the text widgets such as message boxes and input fields. In the minimal settings, it is empty, but is defined and bound to the relevant widgets. The binding should not be changed, but the style itself can be redefined. If the Text Font option is set, this style will be redefined in order to implement it. <br/> binding &quot;topwindow&quot; <br/> is defined and bound to the top-level window to implement the use of the left and right arrow keys to change the selected tile. It is probably not helpful to change this. <br/> The distribution contains three example gtkrc files, called <b>gtkrc-minimal</b>, <b>gtkrc-plain</b>, and <b>gtkrc-clearlooks</b>, which contain the program's compiled in settings. <br/> This option is stored in the preferences files as <br/> Display Gtk2Rcfile <i>file-name</i> <br/> Note that if the file-name is relative, it will be interpreted relative to the current directory in Unix, or the program directory in Windows.</dd> 
<dt>Use system gtkrc</dt> 
<dd>As noted above, xmj does not normally load the system settings in the GTK+2 build. If this option is checked, it will (after the minimal settings, but before the default or user-specified settings). This option is stored in the preferences files as <br/> Display UseSystemGtkrc <i>bool</i> <br/> where <i>bool</i> is 0 or 1.</dd> 
<dt>Note for GTK+1 builds</dt> 
<dd>Under a GTK+1 build, xmj does what any other application does. This should allow the use of a .gtkrc file to change colours, using the styles and bindings given above. However, this is not a supported activity.  </dd>
</dl> <h3>Playing Preferences</h3>
<p>This panel controls what actions the client may take on your behalf. The first (and currently only) section specifies when the client should declare tiles and sets for you. It has the following checkboxes:</p>
<dl> 
<dt>flowers and seasons</dt> 
<dd>if checked, will be automatically declared as soon as drawn.</dd> 
<dt>losing hands</dt> 
<dd>if this is checked, then when somebody else goes out, the client will declare your closed sets. It declares in the order pungs, pairs, chows.</dd> 
<dt>winning hands</dt> 
<dd>this is the same for when you go out.</dd>
</dl>
<p>The panel has &quot;Save &amp; Apply&quot;, &quot;Apply (no save)&quot; and &quot;Cancel&quot; buttons, as in the display options panel.</p>
 <h3>Game Option Preferences</h3>
<p>This panel controls preferred game options which will be sent to the server when a game starts. Preferences will only be applied if we are the game manager, or the game has no manager. (Normally, the first human player to connect to the server becomes the game manager.) <br/> For details of options and their meanings, see the Game Options section in the rules. <br/> The panel has two action buttons, &quot;Save Changes&quot; and &quot;Cancel&quot;, with the obvious meanings. Note if a game is in progress, changed preferences are NOT applied to it; however, there is a button in the Current Game Options panel to apply preferences. <br/> The main body of the panel is a scrollable window listing all the known options. If no preference is stored for the FooBar option, then there is an &quot;Add pref&quot; button next to a description of the FooBar option. If this button is clicked, an entry for setting the option appears. The format of this entry depends on the type of the option (see the Game Options section of the rules for details of types):</p>
<dl> 
<dt>Boolean (on/off) options</dt> 
<dd>have a checkbox.</dd> 
<dt>Integer options</dt> 
<dd>have a spinbutton for numerical entry: the value can be typed in, or the up and down arrows can be used to change it</dd> 
<dt>Score options</dt> 
<dd>have radio buttons for selecting Limit, Half-Limit, or other; for other, the number of doubles and/or points is entered with spinbuttons. (Note: the underlying protocol allows percentages (possibly more than 100%) of limits to be specified for scores; however, the current graphical interfaces allow only limits or half-limits. Even half-limits are pretty strange, but some bizarre sets of rules, such as those of the British Mah-Jong Association (which plays a weird American/Western/Chinese mix), allow other fractions of limits.)</dd> 
<dt>String options</dt> 
<dd>have a simple text entry field.</dd>
</dl>
<p>All option entries have a &quot;Reset&quot; button which returns the entry to its previous state. <br/> A preference is removed by clicking the &quot;Remove pref&quot; button.</p>
 <h3>Current Game Options</h3>
<p>When there is a connected game, this panel allows its game options to be modified (if we have permission to do so). The three action buttons are &quot;Apply changes&quot;, which applies the panel's settings to the current game; &quot;Apply prefs&quot;, which applies our preferences (as described above) to the current game; and &quot;Cancel&quot;. <br/> The body of the panel contains entries for all the options of the current game, in the same format as the preferences panel (see above).</p>
 <h2>UPDATES</h2>
<p>The latest release of the Unix Mah-Jong programs should be available at <br/> <b>http://mahjong.julianbradfield.org/</b></p>
 <h2>RULES</h2>
<p>The game currently implemented is a version of the classical Chinese game. The most convenient and comprehensive set of rules is that provided by A. D. Millington, &quot;The Complete Book of Mah-Jongg&quot;, Weidenfield &amp; Nicolson (1993), ISBN 0 297 81340 4. In the following, M 103 denotes item 103 of the rules laid out in Chapter 3 of that book. I here describe only the differences from these rules, some of which differences are consequences of using computers, and some of which are points where my house rules differ from Millington's version. In due course, all variations (of Chinese classical) will be accommodated, if there is sufficient desire.</p>
<p>Classification of tiles (M 1-8): the tiles are a standard Chinese set. The tiles do not have Arabic numerals, except for the flowers and seasons, where the identifying Chinese characters are too small to be legible. A numbered set is included in the distribution and can be used via the Tileset display preference. <br/> The flowers and seasons may be removed from the tile set by unsetting the <b>Flowers</b> game option.</p>
<p>Preliminary (M 9-10): nothing to say.</p>
<p>Duration of the game (M 11-14): standard rules. In particular, the title of East does not pass after a wash-out.</p>
<p>Selection of seats (M 15): the players are seated in the order they connect to the server, or randomly, according to the option given to the server.</p>
<p>The deal etc. (M 16-27): There is no attempt to simulate the usual dealing ritual (M 16-20, 23-26); the wall is built randomly by the server. The dead wall is also maintained by the server. <br/> The existence of a dead wall is controlled by the <b>DeadWall</b> game option; normally there is a dead wall. <br/> The deal wall is either 14 tiles and kept at 13 or 14 during play (as in most authors), or is 16 tiles, not extended during play (per Millington (M 22)), according to the <b>DeadWall16</b> game option. <br/> Replacement tiles for kongs are always taken from the loose tiles, but replacements for bonus tiles may be drawn from the live wall (M 31), or from the loose tiles, according to the <b>FlowersLoose</b> game option.</p>
<p>Object of game (M 28-31): all winning hands must comprise four sets and a pair, with the exception of the Thirteen Unique Wonders. If the <b>SevenPairs</b> game option is set, then a hand of any seven pairs is also allowed as a winning hand.</p>
<p>Bonus tiles (M 31): M requires that bonus tiles must be declared in the turn in which they are drawn; otherwise the player may not exchange or score them (and thus they cannot go out). We do not make this restriction, as it is (a) pointless (b) unenforceable in real life. Bonus tiles may be declared at any time after drawing from the wall. (Obviously, there is no reason not to declare them immediately.)</p>
<p>Commencement of the Game (M 32-33): standard.</p>
<p>Playing procedure (M 34-38): standard. In particular, the other players have to give permission for east to start playing (M 34). The display of discards cannot be controlled by the server; the current X client displays them in an organized fashion, rather than the random layout required by M 35.</p>
<p>Chow (M 39-42): standard.</p>
<p>Pung (M 43-45): standard.</p>
<p>Kongs (M 46-52): M distinguishes three types of kong: concealed, claimed (by Kong), and annexed (formed by adding a discard to an exposed pung), and allows claimed kongs to be counted as concealed for the purposes of doubling combinations. I have not seen this anywhere else; normally, a claimed kong is treated as exposed for all purposes. We follow the normal convention; however, the game option KongHas3Types can be set to implement M's rules. In this case, the xmj program will distinguish claimed kongs by displaying them with the last tile face down, whereas annexed kongs are all face up. <br/> Players may declare a concealed kong, or add to a pung, only when they have just drawn a tile from the wall (live or dead); not just after a claiming a discard. (A silly restriction in my view, but one that all rule sets seem to have (M 51).) As from program version 1.11 (protocol version 1110), we also allow a player to add to a pung they have just claimed (see note above in the description of play).</p>
<p>Calling and Mah Jong (M 53-54): standard. (I.e. there is no &quot;Calling&quot; declaration.)</p>
<p>NOTE: M permits players to change their mind about making a claim (M 69); we do not, and all claims are irrevocable. As a special concession, we allow adding to a just claimed pung, so simulating the effect of correcting a pung claim to a kong.</p>
<p>Original Call (M 55): the Original Call declaration must be made simultaneously with the first discard, rather than afterwards. NOTE: the server does *not* check that the declarer does indeed have a calling hand, as a mistaken original call does not damage the other players or the progress of the game. The server does, however, thereafter prevent the declarer from changing their hand; therefore a mistaken original call will make it impossible to go out. (Note: in M, an Original Caller may change their hand, but will thereby lose the ability to go out (M 55(b)); is this a better way to treat it?) Note also: as per M, an original call can be made even if another player has claimed a discard before, unlike the Japanese version.</p>
<p>Robbing a Kong (M 57-60): Robbing a kong is implemented. However, as with discards, we require that kongs are robbed before anything else happens, and in particular before the konger draws a replacement tile. Therefore, after a kong, all other players must either claim Mah Jong or pass. (The provided programs will pass automatically if robbing is not possible.) As for discards, there is a time limit.</p>
<p>Precedence of claims for discard (M 61-65): Many rules allow a discard to be claimed up until the time the next discard is made. M does this, with elaborate rules for the precise specification. For ease of implementation, we do not allow this: instead, all players are required to make a claim or pass, and once all players have claimed, the successful claim is implemented irrevocably. The server imposes a time limit; players that do not claim within the limit are deemed to have passed. This defaults to 15 seconds, but can be changed or disabled by the <b>Timeout</b> game option.</p>
<p>Irregularities in Play (M 66-81): the server does not permit unlawful moves, and so no irregularities can arise.</p>
<p>False Declaration of Mah Jong (M 82-83): such declarations are not permitted by the server.</p>
<p>False Naming of Discards (M 84-88): this also cannot happen.</p>
<p>Incorrect Hands (M 89): cannot happen.</p>
<p>Letting Off a Cannon (M 90-96): as in M. However, if a player makes a dangerous discard, but has no choice, the server will determine this; it is not necessary to plead &quot;no choice&quot; explicitly, and neither is the player's hand revealed to the other players.</p>
<p>Wash-Out (M 97-99): standard.</p>
<p>Points of Etiquette (M 100-102): not applicable.</p>
<p>Displaying the Hand (M 103-106): The format of display is a matter for the client program, and cannot be controlled by the server. <br/> After Mah Jong, the players are responsible for declaring concealed sets in whatever way they wish. The winner, of course, is required to declare a complete hand; but the losers may declare as they wish. Once a set is declared, it cannot be revoked. Note that the losers may declare multiple scoring pairs.</p>
<p>Procedure in Settlement (M 107-111): The settlement is classical: that is, the winner gets the value of their hand from all players; the losers pay one another the differences between their scores; except all payments to or from East are doubled; and if players let off a cannon, they pay everybody's debt. Unlike normal play (M 110), all hands are scored by the server, rather than by the players. Settlement is also computed by the server. Some variations in settlement are provided: if the LosersSettle game option is set to false, there are no payments between losers; if the EastDoubles game option is set to false, payments to or from East are not doubled; if the DiscDoubles game option is set to true, then the discarder of the tile that gave Mah-Jong will pay double to the winner, and a self-draw is paid double by everybody.</p>
<p>Method of Scoring (M 112-122): The method is standard (M 112), viz calculate points obtained from sets and bonuses, and then apply doubles.</p>
<p>The following points are given for tiles:</p>
<dl> 
<dt>Bonus tiles:</dt> 
<dd>4 each (M 114(a))</dd> 
<dt>Pungs:</dt> 
<dd>2 for exposed minor tiles; 4 for exposed major or concealed minor; 8 for concealed major. (M 114(b))</dd> 
<dt>Kongs:</dt> 
<dd>8 for exposed minor; 16 for exposed major or concealed minor; 32 for concealed major. (M 114(c))</dd> 
<dt>Chows:</dt> 
<dd>no score. (M 114(d))</dd> 
<dt>Pair:</dt> 
<dd>2 for a pair of Dragons, Own Wind, or Prevailing Wind. A pair that is both Own and Prevailing Wind scores 4. (M 114(e)) Non-winning hands may score more than one pair.</dd> 
<dt>Basic points:</dt> 
<dd>the winner gets 20 points for going Mah Jong. This can be changed by the <b>MahJongScore</b> game option (M 115(a) has 10 points).</dd> 
<dt>Seven Pairs hand:</dt> 
<dd>If Seven Pairs hands are allowed, they receive an additional score of 20 points, changed by the <b>SevenPairsVal</b> game option.</dd> 
<dt>Winning from wall:</dt> 
<dd>if the final tile is drawn from the wall, 2 points are added (M 115(b)).</dd> 
<dt>Filling the only place:</dt> 
<dd>if the final tile is the only denomination that could have completed the hand, 2 points are added (M 115(c)). NOTE: As in M, if all four copies of a tile are exposed on the table, it does not count as available for completing the hand.</dd> 
<dt>Fishing the eyes:</dt> 
<dd>a player who completes by obtaining a pair gets 2 points if the pair is minor, or 4 if major (M 115(d)). Note: to obtain these points for a discard, the player must actually claim the discard for a pair: e.g. if waiting on 5677, and 7 is discarded, the player must claim for the pair, not the chow.</dd>
</dl>
<p>The following doubles apply to all hands. All possible clauses apply unless stated otherwise.</p>
<dl> 
<dt>Having own flower or own season.</dt> 
<dd>No extra score. Changed by the <b>FlowersOwnEach</b> game option.</dd> 
<dt>Having own flower AND own season,</dt> 
<dd>1 double. (M 116(a)). Changed by the <b>FlowersOwnBoth</b> game option.</dd> 
<dt>Having all four flowers,</dt> 
<dd>1 double. (M 116(b)). Changed by the <b>FlowersBouquet</b> game option.</dd> 
<dt>Having all four seasons,</dt> 
<dd>1 double. (M 116(b)). Changed by the <b>FlowersBouquet</b> game option.  </dd> 
<dt>Each set of dragons,</dt> 
<dd>1 double. (M 116(d))</dd> 
<dt>A set of the player's own wind,</dt> 
<dd>1 double. (M 116(e))</dd> 
<dt>A set of the prevailing wind,</dt> 
<dd>1 double. (M 116(f))</dd> 
<dt>&quot;Little Three Dragons&quot;: two sets and a pair of dragons.</dt> 
<dd>1 double. (M 116(g))</dd> 
<dt>&quot;Big Three Dragons&quot;: three sets of dragons.</dt> 
<dd>2 doubles. (M 116(h))</dd> 
<dt>&quot;Little Four Winds&quot;: three sets and a pair of winds.</dt> 
<dd>1 double. (M 116(i))</dd> 
<dt>&quot;Big Four Winds&quot;: four sets of winds.</dt> 
<dd>2 doubles. (M 116(j)) <p>(Note: the definitions of these last four doubles when applied to non-winning hands are subject to wide variations. Possibly there should be options to allow other possibilities.)</p> </dd> 
<dt>Three concealed pungs:</dt> 
<dd>1 double. (M 116(k)) (Note: if the KongHas3Types game option is set, a claimed kong counts as concealed for this hand; see the note above under &quot;Kongs&quot;.)</dd>
</dl>
<p>The following doubles apply to the winning hand only:</p>
<dl> 
<dt>No score hand: four chows and a non-scoring pair.</dt> 
<dd>1 double. (M 117(a)) (Note: like M, we allow any of the extra points (Fishing the Eyes, etc) to go with this double. Some rules say that the extra points invalidate this hand. Possibly there should be an option for this.)</dd> 
<dt>No chows:</dt> 
<dd>1 double. (M 117(b))</dd> 
<dt>Concealed hand:</dt> 
<dd>1 double (M 117(c)), changeable with the <b>ConcealedFully</b> game option. (Note: this means a hand that is fully concealed after going out. Another common value for this is 3 doubles, in which case 1 double is usually given for a semi-concealed hand (see below).) (Note: if the KongHas3Types game option is set, a claimed kong counts as concealed for this hand; see the note above under &quot;Kongs&quot;.)</dd>
</dl>
<p>The following doubles normally apply to the winning hand only; however, the <b>LosersPurity</b> game option can be set to allow losing hands to score them (this is a highly deprecated American feature, but has been requested by a user).</p>
<dl> 
<dt>Semi-concealed hand:</dt> 
<dd>no doubles, changeable with the <b>ConcealedAlmost</b> game option. (Not in M) (Note: this means a winning hand that is concealed up to the point of going out, or, if enabled, a concealed losing hand. According to a discussion on rec.games.mahjong, a winning semi-concealed hand is classically awarded one double (with three given for fully concealed). One book in my possession (U.S.A., early 1920s) awards this double only to a hand that is concealed except for the pair.) (Note: if the KongHas3Types game option is set, a claimed kong counts as concealed for this hand; see the note above under &quot;Kongs&quot;.)</dd> 
<dt>One suit with honours:</dt> 
<dd>1 double. (M 117(d))</dd> 
<dt>One suit only:</dt> 
<dd>3 doubles. (M 117(e))</dd> 
<dt>All majors:</dt> 
<dd>1 double. (M 117(f))</dd> 
<dt>All honours (in an unlimited game):</dt> 
<dd>2 doubles. (M 117(g)) (Note: such a hand will also score the double for all majors.)</dd> 
<dt>All terminals (in an unlimited game):</dt> 
<dd>2 doubles. (Not in M) (Note: such a hand will also score the double for all majors.)</dd>
</dl>
<p>The following doubles apply only to the winning hand:</p>
<dl> 
<dt>Winning with loose tile:</dt> 
<dd>1 double. (M 117(h)) (Note: with the default settings, replacements for bonus tiles come from the live wall. Hence this double applies only to winning after Kong.)</dd> 
<dt>Winning from the bottom of the sea (winning with last tile),</dt> 
<dd>1 double. (M 117(i))</dd> 
<dt>Catching a fish from the bottom of the sea (winning with last discard),</dt> 
<dd>1 double. (M 117(j))</dd> 
<dt>Robbing a kong,</dt> 
<dd>1 double. (M 117(k))</dd> 
<dt>Completing Original Call,</dt> 
<dd>1 double. (M 117(l))</dd>
</dl>
<p>Limit (M 118-120): the limit is 1000 by default, and can be changed by the <b>ScoreLimit</b> game option. The <b>NoLimit</b> game option can be used to play a game &quot;with the roof off&quot;.</p>

<p>The following hands are limit hands:</p>
<dl> 
<dt>Heaven's Blessing: East wins with dealt hand. (M 122(a))</dt> 
 
<dt>Earth's Blessing: player wins with East's first discard. (M 122(b))</dt> 
 
<dt>Gathering Plum Blossom from the Roof: winning with 5 Circles from the</dt> 
<dd>loose wall. (M 122(c))</dd> 
<dt>Catching the Moon from the Bottom of the Sea: winning with 1 Circle as</dt> 
<dd>the last tile. (M 122(d)) (Note: M says that the tile must be drawn. It seems more reasonable also to allow it to be the last discard, which is what we do. Objections?)</dd> 
<dt>Scratching a Carrying Pole: robbing a kong of 2 Bamboos. (M 122(e))</dt> 
 
<dt>(Note: these last three limits are rather arbitrary, but of the</dt> 
<dd>arbitrary limits they are apparently the most common. There should be options to disable them.)</dd> 
<dt>Kong upon Kong: making a Kong, making another Kong with the loose</dt> 
<dd>tile, and with the second loose tile obtaining Mah Jong. (Also, of course, with three or four successive kongs.) (M 122(f))</dd> 
<dt>Four Kongs. (M 122(g))</dt> 
 
<dt>Buried Treasure: all concealed and no chows. (M 122(h))</dt> 
 
<dt>The Three Great Scholars: three sets of dragons and no chows. (M 122(i))</dt> 
<dd>(Note: in most rules I have seen, there is no restriction to a no chow hand. Since in M's rules, three sets and a chow scores at least (10 (M has 10 for Mah Jong) + 12 (at least 3 pungs)) times 8 (2 for each set of dragons) times 4 (for Big Three Dragons) = 704, this is significant with the default limit. For us, with 20 for going out, Big Three Dragons is over the default limit anyway.)</dd> 
<dt>Four Blessings o'er the Door: four sets of winds and a pair. (M 122(j))</dt> 
 
<dt>All Honours. (M 122(k))</dt> 
 
<dt>Heads and Tails: all terminals. (M 122(l))</dt> 
 
<dt>Imperial Jade: contains only Green Dragon and 2,3,4,6,8 Bamboo. (M 122(m))</dt> 
<dd>(Note: another rather arbitrary hand, but widely adopted.)</dd> 
<dt>Nine Gates: calling on 1-1-1-2-3-4-5-6-7-8-9-9-9 of one suit. (M 122(n)).</dt> 
 
<dt>Wriggling Snake: 1-1-1-2-3-4-5-6-7-8-9-9-9 plus 2, 5 or 8 of</dt> 
<dd>one suit (M 122(o)). (Note: another rather arbitrary hand.)</dd> 
<dt>Concealed Clear Suit: one suit only and all concealed. (M 122(p))</dt> 
 
<dt>Thirteen Unique Wonders: one of each major tile, and a match to any of</dt> 
<dd>them. (M 122(q))</dd> 
<dt>East's 13th consecutive Mah-Jong. (M 122(r))</dt> 

</dl>
<p>General note: there are many other doubles and limits kicking around. I welcome opinions on which should be possible options; and also on which of the above I should eject from the default set. I dislike Imperial Jade, Wriggling Snake, and the ones depending on a specific tile (Gathering Plum Blossom, Catching the Moon, Scratching a Carrying Pole): which of these are so commonly adopted that they should be in even a fairly minimalist default set?</p>
 <h2>GAME OPTIONS</h2>
<p>This section describes the options that can be set in the game. Whether an option can be used, depends on the version of the programs. This is described by a &quot;protocol version number&quot;; this is not strictly speaking a version just of the communication protocol, but a version number reflecting the combination of protocol and programs. When playing by oneself, this does not matter, but in the case of a networked game, players might have different versions of the software, in which case the game is played according to the lowest version of any player.</p>
<p>Game options can be controlled in two ways: the <b>--option-file</b> argument to the <b>mj-server</b> program gives options to be applied to the game, or options can be set by the players, using the interface described in the manual section for <b>xmj</b>.</p>
<p>In the user interface, the options are referred to by a one line description, but each option also has a short name, given here.</p>
<p>Options are of several types:</p>
<dl> 
<dt><b>bool</b></dt> 
<dd>boolean, or on/off, options.</dd> 
<dt><b>int</b></dt> 
<dd>integer options</dd> 
<dt><b>nat</b></dt> 
<dd>non-negative integer options</dd> 
<dt><b>string</b></dt> 
<dd>is a miscellaneous type, whose values are strings of at most 127 characters which must not contain white space</dd> 
<dt><b>score</b></dt> 
<dd>is the type used for options that give the score of some combination or feature in a hand. A score is either a limit (or a half-limit; the underlying protocol supports percentages of limits, but the current user programs only support limits and half limits); or a number of doubles to be awarded; or a number of points to be added. It is possible (though never needed) to have both points and doubles. If points/doubles are specified as well as a limit, they will be used in a no-limit game. (The server implements a hard limit of 100000000 on all scores to avoid arithmetic overflow, but that's unlikely to worry anybody.)  </dd>
</dl> <h3>Currently supported options</h3>
<p>The following options are implemented in the versions of the program with which this document is distributed. If playing against people with older versions of the software, some options may not be available. The list gives for each option the short name, type, and short description, followed by a detailed explanation.</p>

<dl> 
<dt><b>Timeout</b> (<b>nat</b>) time limit for claims</dt> 
<dd>This is the time in seconds allowed to claim a discard, or to rob a kong. If set to zero, there is no timeout. The default is 15 seconds.  </dd> 
<dt><b>TimeoutGrace</b> (<b>nat</b>) grace period when clients handle timeouts</dt> 
<dd>This period (in seconds) is added to the Timeout above before the server actually forces a timeout. This is for when clients handle timeouts locally, and allows for network lags. If this option is zero, clients are not permitted to handle timeouts locally. The current server also only allows players to handle timeouts locally if all of them wish to do so.  </dd> 
<dt><b>ScoreLimit</b> (<b>nat</b>) limit on hand score</dt> 
<dd>This is the limit for the score of a hand. In a no-limit game, it is the notional value of a &quot;limit&quot; hand. The default is 1000.  </dd> 
<dt><b>NoLimit</b> (<b>bool</b>) no-limit game</dt> 
<dd>If this option is set, the game has no limit on hand scores. The default is unset.  </dd> 
<dt><b>MahJongScore</b> (<b>score</b>) base score for going out</dt> 
<dd>This is the number of points for obtaining Mah-Jong. The default is 20.  </dd> 
<dt><b>SevenPairs</b> (<b>bool</b>) seven pairs hand allowed</dt> 
<dd>If this option is set, then Mah-Jong hands of seven pairs (any seven pairs) are allowed. The default is unset.  </dd> 
<dt><b>SevenPairsVal</b> (<b>score</b>) score for a seven pair hand</dt> 
<dd>This gives the score (in addition to the base Mah-Jong score) for a seven pairs hand. The default is 20.  </dd> 
<dt><b>Flowers</b> (<b>bool</b>) play using flowers and seasons</dt> 
<dd>If this option is set, the deal includes four flowers and four seasons in the Chinese Classical style. If unset, only the 136 standard tiles are used. The default is set.  </dd> 
<dt><b>FlowersLoose</b> (<b>bool</b>) flowers replaced by loose tiles</dt> 
<dd>If playing with flowers, this option determines whether flowers and seasons are replaced from the live wall (unset), or by loose tiles (set). The default is unset.  </dd> 
<dt><b>FlowersOwnEach</b> (<b>score</b>) score for each own flower or season</dt> 
<dd>This option gives the score for having one's own flower or season. If one has both, this score will be given twice. The default is no score.  </dd> 
<dt><b>FlowersOwnBoth</b> (<b>score</b>) score for own flower and own season</dt> 
<dd>This is the score for having both one's own flower and one's own season. Note that this is awarded in addition to twice the previous score. The default is 1 double.  </dd> 
<dt><b>FlowersBouquet</b> (<b>score</b>) score for all four flowers or all four seasons</dt> 
<dd>This is the score for having all four flowers or all four seasons. The default is 1 double.  </dd> 
<dt><b>DeadWall</b> (<b>bool</b>) there is a dead wall</dt> 
<dd>This determines whether there is a dead wall, so that play ends when it is reached (set), or whether all tiles may be drawn (unset). The default is set.  </dd> 
<dt><b>DeadWall16</b> (<b>bool</b>) dead wall is 16 tiles, unreplenished</dt> 
<dd>If this option is set, then the dead wall initially has 16 tiles, and does not have any more tiles added to it (this is the set-up described by Millington). If the option is unset, then the dead wall initially has 14 tiles, and after two loose tiles have been taken, two tiles are moved from the live wall to the dead wall (this is the set-up described by almost everyone else). The default is unset in versions 1.1 onwards, and set previously. (To be precise, the protocol level default is set, but all servers from 1.1 onwards will change this to unset.)  </dd> 
<dt><b>ConcealedFully</b> (<b>score</b>) score for fully concealed hand</dt> 
<dd>This is the score for a winning hand with no open sets. The default is 1 double.  </dd> 
<dt><b>ConcealedAlmost</b> (<b>score</b>) score for almost concealed hand</dt> 
<dd>This is the score for a hand that is concealed up to the point of going out. The default is no additional score.  </dd> 
<dt><b>LosersPurity</b> (<b>bool</b>) losing hands score doubles for pure, concealed etc.</dt> 
<dd>If this option is set, losing hands will score various doubles for one suit, almost concealed, etc. See the rules for details. This option is an (Anglo-)Americanism alien to Chinese Classical (see Foster for a spirited but faulty argument in its favour, and Millington for the rejoinder). The default is unset.  </dd> 
<dt><b>KongHas3Types</b> (<b>bool</b>) claimed kongs count as concealed for doubling</dt> 
<dd>If this option is set, claimed kongs count as concealed for various doubling combinations, although they score as exposed for basic points. See the note above under &quot;Kongs&quot;. The default is unset.  </dd> 
<dt><b>LosersSettle</b> (<b>bool</b>) losers pay each other</dt> 
<dd>If this option is set, the losers pay each other the difference between their scores. If it unset, they pay only the winner. The default is set.  </dd> 
<dt><b>EastDoubles</b> (<b>bool</b>) east pays and receives double</dt> 
<dd>If this option is set, payments to and from East Wind are doubled, as in the Chinese Classical game. The default is set.  </dd> 
<dt><b>DiscDoubles</b> (<b>bool</b>) the discarder pays double</dt> 
<dd>If this option is set, the settlement procedure is changed to a style common in Singapore. That is, if the winning player wins off a discard, the discarder pays double the hand value, and the other players pay the hand value. If the winner wins from the wall, then all other players pay double the hand value. The default is unset. Note: EastDoubles and DiscDoubles can be set together, but nobody plays such a rule.  </dd> 
<dt><b>ShowOnWashout</b> (<b>bool</b>) reveal tiles on washout</dt> 
<dd>If this option is set, the players' hands will be revealed in the event of a washout.  </dd> 
<dt><b>NumRounds</b> (<b>nat</b>) number of rounds to play</dt> 
<dd>This option says how many rounds to play in the game. For aesthetic reasons, the possible values are 1, 2, or a multiple of 4. In the 2 round case, the East and South rounds will be played. It defaults to the usual 4 rounds.  </dd>
</dl> <h3>Option file format</h3>
<p>Both in the option file and in the <b>.xmjrc</b> file, options are recorded in the format used by the server protocol. This is a line of the form</p>
<p><b>GameOption 0</b> <i>name type minprot enabled value desc</i></p>
<p>The meanings of the elements are:</p>
<dl> 
<dt><b>GameOption 0</b></dt> 
<dd>identifies this as a game option line (the 0 is an irrelevant field from the protocol).</dd> 
<dt><i>name</i></dt> 
<dd>is the name of the option.</dd> 
<dt><i>type</i></dt> 
<dd>is the type of the option.</dd> 
<dt><i>minprot</i></dt> 
<dd>is the minimum protocol version with which the option can be used (which is not necessarily the version at which it was introduced).</dd> 
<dt><i>enabled</i></dt> 
<dd>will always be 1.</dd> 
<dt><i>value</i></dt> 
<dd>is the value: a decimal (signed) integer for <b>nat</b> and <b>int</b>; 0 or 1 for <b>bool</b>; the string for <b>string</b>; and for <b>score</b>, if the score is <i>c</i> centi-limits, <i>d</i> doubles and <i>p</i> points, the value is <i>c</i>*1000000 + <i>d</i>*10000 + <i>p</i>.</dd> 
<dt><i>desc</i></dt> 
<dd>is a short description of the option, which is not required but is usually copied in from the server.</dd>
</dl>

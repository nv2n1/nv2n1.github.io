---
title: "sgt-net(6)"
name: "sgt-net"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sgt-net/"
description: "sgt-net – Network jigsaw puzzle"
---

<p><b>sgt-net</b> - Network jigsaw puzzle</p> <h2>SYNOPSIS</h2>
<p>sgt-net [--generate n] [--print wxh [--with-solutions] [--scale n] [--colour]] [game-parameters|game-ID|random-seed]</p><p>sgt-net --version</p><h2>DESCRIPTION</h2>
<p>(<i>Note:</i> the Windows version of this game is called <b>NETGAME.EXE</b> to avoid clashing with Windows's own <b>NET.EXE</b>.)</p>
<p>I originally saw this in the form of a Flash game called FreeNet (<b>http://www.jurjans.lv/stuff/net/FreeNet.htm</b>), written by Pavils Jurjans; there are several other implementations under the name NetWalk. The computer prepares a network by connecting up the centres of squares in a grid, and then shuffles the network by rotating every tile randomly. Your job is to rotate it all back into place. The successful solution will be an entirely connected network, with no closed loops. As a visual aid, all tiles which are connected to the one in the middle are highlighted.</p> <h2>Net controls</h2>
<p>This game can be played with either the keyboard or the mouse. The controls are:</p>
<dl> 
<dt><i>Select tile</i>: mouse pointer, arrow keys</dt> 
 
<dt><i>Rotate tile anticlockwise</i>: left mouse button, ‘A’ key</dt> 
 
<dt><i>Rotate tile clockwise</i>: right mouse button, ‘D’ key</dt> 
 
<dt><i>Rotate tile by 180 degrees</i>: ‘F’ key</dt> 
 
<dt><i>Lock (or unlock) tile</i>: middle mouse button, shift-click, ‘S’ key</dt> 
<dd>You can lock a tile once you're sure of its orientation. You can also unlock it again, but while it's locked you can't accidentally turn it.</dd>
</dl>
<p>The following controls are not necessary to complete the game, but may be useful:</p>
<dl> 
<dt><i>Shift grid</i>: Shift + arrow keys</dt> 
<dd>On grids that wrap, you can move the origin of the grid, so that tiles that were on opposite sides of the grid can be seen together.</dd> 
<dt><i>Move centre</i>: Ctrl + arrow keys</dt> 
<dd>You can change which tile is used as the source of highlighting. (It doesn't ultimately matter which tile this is, as every tile will be connected to every other tile in a correct solution, but it may be helpful in the intermediate stages of solving the puzzle.)</dd> 
<dt><i>Jumble tiles</i>: ‘J’ key</dt> 
<dd>This key turns all tiles that are not locked to random orientations.</dd>
</dl>
<p>(All the actions described below are also available.)</p> <h2>Net parameters</h2>
<p>These parameters are available from the ‘Custom...’ option on the ‘Type’ menu.</p>
<dl> 
<dt><i>Width</i>, <i>Height</i></dt> 
<dd>Size of grid in tiles.</dd> 
<dt><i>Walls wrap around</i></dt> 
<dd>If checked, flow can pass from the left edge to the right edge, and from top to bottom, and vice versa.</dd> 
<dt><i>Barrier probability</i></dt> 
<dd>A number between 0.0 and 1.0 controlling whether an immovable barrier is placed between two tiles to prevent flow between them (a higher number gives more barriers). Since barriers are immovable, they act as constraints on the solution (i.e., hints).</dd>
</dl> <p>The grid generation in Net has been carefully arranged so that the barriers are independent of the rest of the grid. This means that if you note down the random seed used to generate the current puzzle (see below), change the <i>Barrier probability</i> parameter, and then re-enter the same random seed, you should see exactly the same starting grid, with the only change being the number of barriers. So if you're stuck on a particular grid and need a hint, you could start up another instance of Net, set up the same parameters but a higher barrier probability, and enter the game seed from the original Net window.</p> <dl> 
<dt><i>Ensure unique solution</i></dt> 
<dd>Normally, Net will make sure that the puzzles it presents have only one solution. Puzzles with ambiguous sections can be more difficult and more subtle, so if you like you can turn off this feature and risk having ambiguous puzzles. (Also, finding <i>all</i> the possible solutions can be an additional challenge for an advanced player.)</dd>
</dl> <h2>Net user preferences</h2>
<p>On platforms that support user preferences, the ‘Preferences’ option on the ‘Game’ menu will let you configure when loops are highlighted as errors. By default, they're always highlighted; by changing this option, you can ask for a loop to be highlighted only if every tile forming part of the loop is locked. This avoids the loop highlighting acting as a spoiler for available deductions about squares you haven't even looked at yet.</p> <h2>Common actions</h2>
<p>These actions are all available from the ‘Game’ menu and via keyboard shortcuts, in addition to any game-specific actions.</p>
<p>(On Mac OS X, to conform with local user interface standards, these actions are situated on the ‘File’ and ‘Edit’ menus instead.)</p>
<dl> 
<dt><i>New game</i> (‘N’, Ctrl+‘N’)</dt> 
<dd>Starts a new game, with a random initial state.</dd> 
<dt><i>Restart game</i></dt> 
<dd>Resets the current game to its initial state. (This can be undone.)</dd> 
<dt><i>Load</i></dt> 
<dd>Loads a saved game from a file on disk.</dd> 
<dt><i>Save</i></dt> 
<dd>Saves the current state of your game to a file on disk.</dd>
</dl> <p>The Load and Save operations preserve your entire game history (so you can save, reload, and still Undo and Redo things you had done before saving).</p> <dl> 
<dt><i>Print</i></dt> 
<dd>Where supported (currently only on Windows), brings up a dialog allowing you to print an arbitrary number of puzzles randomly generated from the current parameters, optionally including the current puzzle. (Only for puzzles which make sense to print, of course – it's hard to think of a sensible printable representation of Fifteen!)</dd> 
<dt><i>Undo</i> (‘U’, Ctrl+‘Z’, Ctrl+‘_’, ‘*’)</dt> 
<dd>Undoes a single move. (You can undo moves back to the start of the session.)</dd> 
<dt><i>Redo</i> (‘R’, Ctrl+‘R’, ‘#’)</dt> 
<dd>Redoes a previously undone move.</dd> 
<dt><i>Copy</i></dt> 
<dd>Copies the current state of your game to the clipboard in text format, so that you can paste it into (say) an e-mail client or a web message board if you're discussing the game with someone else. (Not all games support this feature.)</dd> 
<dt><i>Solve</i></dt> 
<dd>Transforms the puzzle instantly into its solved state. For some games (Cube) this feature is not supported at all because it is of no particular use. For other games (such as Pattern), the solved state can be used to give you information, if you can't see how a solution can exist at all or you want to know where you made a mistake. For still other games (such as Sixteen), automatic solution tells you nothing about how to <i>get</i> to the solution, but it does provide a useful way to get there quickly so that you can experiment with set-piece moves and transformations.</dd>
</dl> <p>Some games (such as Solo) are capable of solving a game ID you have typed in from elsewhere. Other games (such as Rectangles) cannot solve a game ID they didn't invent themself, but when they did invent the game ID they know what the solution is already. Still other games (Pattern) can solve <i>some</i> external game IDs, but only if they aren't too difficult.</p>
<p>The ‘Solve’ command adds the solved state to the end of the undo chain for the puzzle. In other words, if you want to go back to solving it yourself after seeing the answer, you can just press Undo.</p> <dl> 
<dt><i>Quit</i> (‘Q’, Ctrl+‘Q’)</dt> 
<dd>Closes the application entirely.</dd> 
<dt><i>Preferences</i></dt> 
<dd>Where supported, brings up a dialog allowing you to configure personal preferences about a particular game. Some of these preferences will be specific to a particular game; others will be common to all games.</dd>
</dl> <p>One option common to all games allows you to turn off the one-key shortcuts like ‘N’ for new game or ‘Q’ for quit, so that there's less chance of hitting them by accident. You can still access the same shortcuts with the Ctrl key.</p> <h2>Specifying games with the game ID</h2>
<p>There are two ways to save a game specification out of a puzzle and recreate it later, or recreate it in somebody else's copy of the same puzzle.</p>
<p>The ‘Specific’ and ‘Random Seed’ options from the ‘Game’ menu (or the ‘File’ menu, on Mac OS X) each show a piece of text (a ‘game ID’) which is sufficient to reconstruct precisely the same game at a later date.</p>
<p>You can enter either of these pieces of text back into the program (via the same ‘Specific’ or ‘Random Seed’ menu options) at a later point, and it will recreate the same game. You can also use either one as a command line argument (on Windows or Unix); see below for more detail.</p>
<p>The difference between the two forms is that a descriptive game ID is a literal <i>description</i> of the initial state of the game, whereas a random seed is just a piece of arbitrary text which was provided as input to the random number generator used to create the puzzle. This means that:</p>
<dl> 
<dt><b>•</b></dt> 
<dd>Descriptive game IDs tend to be longer in many puzzles (although some, such as Cube (<i>sgt-cube</i>(6)), only need very short descriptions). So a random seed is often a <i>quicker</i> way to note down the puzzle you're currently playing, or to tell it to somebody else so they can play the same one as you.</dd> 
<dt><b>•</b></dt> 
<dd>Any text at all is a valid random seed. The automatically generated ones are fifteen-digit numbers, but anything will do; you can type in your full name, or a word you just made up, and a valid puzzle will be generated from it. This provides a way for two or more people to race to complete the same puzzle: you think of a random seed, then everybody types it in at the same time, and nobody has an advantage due to having seen the generated puzzle before anybody else.</dd> 
<dt><b>•</b></dt> 
<dd>It is often possible to convert puzzles from other sources (such as ‘nonograms’ or ‘sudoku’ from newspapers) into descriptive game IDs suitable for use with these programs.</dd> 
<dt><b>•</b></dt> 
<dd>Random seeds are not guaranteed to produce the same result if you use them with a different <i>version</i> of the puzzle program. This is because the generation algorithm might have been improved or modified in later versions of the code, and will therefore produce a different result when given the same sequence of random numbers. Use a descriptive game ID if you aren't sure that it will be used on the same version of the program as yours.</dd>
</dl> <p>(Use the ‘About’ menu option to find out the version number of the program. Programs with the same version number running on different platforms should still be random-seed compatible.)</p> <p>A descriptive game ID starts with a piece of text which encodes the <i>parameters</i> of the current game (such as grid size). Then there is a colon, and after that is the description of the game's initial state. A random seed starts with a similar string of parameters, but then it contains a hash sign followed by arbitrary data.</p>
<p>If you enter a descriptive game ID, the program will not be able to show you the random seed which generated it, since it wasn't generated <i>from</i> a random seed. If you <i>enter</i> a random seed, however, the program will be able to show you the descriptive game ID derived from that random seed.</p>
<p>Note that the game parameter strings are not always identical between the two forms. For some games, there will be parameter data provided with the random seed which is not included in the descriptive game ID. This is because that parameter information is only relevant when <i>generating</i> puzzle grids, and is not important when playing them. Thus, for example, the difficulty level in Solo (<i>sgt-solo</i>(6)) is not mentioned in the descriptive game ID.</p>
<p>These additional parameters are also not set permanently if you type in a game ID. For example, suppose you have Solo set to ‘Advanced’ difficulty level, and then a friend wants your help with a ‘Trivial’ puzzle; so the friend reads out a random seed specifying ‘Trivial’ difficulty, and you type it in. The program will generate you the same ‘Trivial’ grid which your friend was having trouble with, but once you have finished playing it, when you ask for a new game it will automatically go back to the ‘Advanced’ difficulty which it was previously set on.</p> <h2>The ‘Type’ menu</h2>
<p>The ‘Type’ menu, if present, may contain a list of preset game settings. Selecting one of these will start a new random game with the parameters specified.</p>
<p>The ‘Type’ menu may also contain a ‘Custom’ option which allows you to fine-tune game parameters. The parameters available are specific to each game and are described in the following sections.</p> <h2>Specifying game parameters on the command line</h2>
<p>(This section does not apply to the Mac OS X version.)</p>
<p>The games in this collection deliberately do not ever save information on to the computer they run on: they have no high score tables and no saved preferences. (This is because I expect at least some people to play them at work, and those people will probably appreciate leaving as little evidence as possible!)</p>
<p>However, if you do want to arrange for one of these games to default to a particular set of parameters, you can specify them on the command line.</p>
<p>The easiest way to do this is to set up the parameters you want using the ‘Type’ menu (see above), and then to select ‘Random Seed’ from the ‘Game’ or ‘File’ menu (see above). The text in the ‘Game ID’ box will be composed of two parts, separated by a hash. The first of these parts represents the game parameters (the size of the playing area, for example, and anything else you set using the ‘Type’ menu).</p>
<p>If you run the game with just that parameter text on the command line, it will start up with the settings you specified.</p>
<p>For example: if you run Cube (see <i>sgt-cube</i>(6)), select ‘Octahedron’ from the ‘Type’ menu, and then go to the game ID selection, you will see a string of the form ‘<b>o2x2#338686542711620</b>’. Take only the part before the hash (‘<b>o2x2</b>’), and start Cube with that text on the command line: ‘<b>sgt-cube o2x2</b>’.</p>
<p>If you copy the <i>entire</i> game ID on to the command line, the game will start up in the specific game that was described. This is occasionally a more convenient way to start a particular game ID than by pasting it into the game ID selection box.</p>
<p>(You could also retrieve the encoded game parameters using the ‘Specific’ menu option instead of ‘Random Seed’, but if you do then some options, such as the difficulty level in Solo, will be missing. See above for more details on this.)</p> <h2>Unix command-line options</h2>
<p>(This section only applies to the Unix port.)</p>
<p>In addition to being able to specify game parameters on the command line (see above), there are various other options:</p>
<dl> 
<dt><b>--game</b></dt> 
 
<dt><b>--load</b></dt> 
<dd>These options respectively determine whether the command-line argument is treated as specifying game parameters or a save file to load. Only one should be specified. If neither of these options is specified, a guess is made based on the format of the argument.</dd> 
<dt><b>--generate </b><i>n</i></dt> 
<dd>If this option is specified, instead of a puzzle being displayed, a number of descriptive game IDs will be invented and printed on standard output. This is useful for gaining access to the game generation algorithms without necessarily using the frontend.</dd>
</dl> <p>If game parameters are specified on the command-line, they will be used to generate the game IDs; otherwise a default set of parameters will be used.</p>
<p>The most common use of this option is in conjunction with <b>--print</b>, in which case its behaviour is slightly different; see below.</p> <dl> 
<dt><b>--delete-prefs</b></dt> 
<dd>This option causes the puzzle to delete the configuration file in which its user preferences were stored, if there is one.</dd> 
<dt><b>--print </b><i>w</i><b>x</b><i>h</i></dt> 
<dd>If this option is specified, instead of a puzzle being displayed, a printed representation of one or more unsolved puzzles is sent to standard output, in PostScript format.</dd>
</dl> <p>On each page of puzzles, there will be <i>w</i> across and <i>h</i> down. If there are more puzzles than <i>w</i>×<i>h</i>, more than one page will be printed.</p>
<p>If <b>--generate</b> has also been specified, the invented game IDs will be used to generate the printed output. Otherwise, a list of game IDs is expected on standard input (which can be descriptive or random seeds; see above), in the same format produced by <b>--generate</b>.</p>
<p>For example:</p>

<pre>sgt-net --generate 12 --print 2x3 7x7w | lpr</pre>
<p>will generate two pages of printed Net puzzles (each of which will have a 7×7 wrapping grid), and pipe the output to the <b>lpr</b> command, which on many systems will send them to an actual printer.</p>
<p>There are various other options which affect printing; see below.</p> <dl> 
<dt><b>--save </b><i>file-prefix</i> [ <b>--save-suffix </b><i>file-suffix</i> ]</dt> 
<dd>If this option is specified, instead of a puzzle being displayed, saved-game files for one or more unsolved puzzles are written to files constructed from the supplied prefix and/or suffix.</dd>
</dl> <p>If <b>--generate</b> has also been specified, the invented game IDs will be used to generate the printed output. Otherwise, a list of game IDs is expected on standard input (which can be descriptive or random seeds; see above), in the same format produced by <b>--generate</b>.</p>
<p>For example:</p>

<pre>sgt-net --generate 12 --save game --save-suffix .sav</pre>
<p>will generate twelve Net saved-game files with the names <b>game0.sav</b> to <b>game11.sav</b>.</p> <dl> 
<dt><b>--version</b></dt> 
<dd>Prints version information about the game, and then quits.</dd>
</dl>
<p>The following options are only meaningful if <b>--print</b> is also specified:</p>
<dl> 
<dt><b>--with-solutions</b></dt> 
<dd>The set of pages filled with unsolved puzzles will be followed by the solutions to those puzzles.</dd> 
<dt><b>--scale </b><i>n</i></dt> 
<dd>Adjusts how big each puzzle is when printed. Larger numbers make puzzles bigger; the default is 1.0.</dd> 
<dt><b>--colour</b></dt> 
<dd>Puzzles will be printed in colour, rather than in black and white (if supported by the puzzle).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Full documentation in /usr/share/doc/sgt-puzzles/puzzles.txt.gz.</p>

---
title: "dhex(1)"
name: "dhex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dhex/"
description: "dhex – hex editor with a diff mode"
---

<p><code>dhex</code> – hex editor with a diff mode</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dhex</code></td> <td>[<code>-x</code>]</td> </tr>
</table><table> <tr> <td><code>dhex</code></td> <td>[<code>-h</code>] [<code>-v</code>] [<code>-g</code>] [<code>-k</code>] [<code>-ab</code> <code>-ad</code> <code>-ah</code> <code>-ao</code> <var>base address</var>] [<code>-f</code> <var>config-file</var>] [<code>-m</code> <var>marker-file</var>] [<code>-ob</code> <code>-od</code> <code>-oh</code> <code>-oo</code> <var>offset</var>] [<code>-r</code> <var>searchlog</var>] [<code>-sa</code> <code>-sab</code> <var>string (ascii)</var>] [<code>-sh</code> <code>-shb</code> <var>string (hex)</var>] [<code>-w</code> <var>searchlog</var>] [<var>file</var>]</td> </tr>
</table><table> <tr> <td><code>dhex</code></td> <td>[<code>-h</code>] [<code>-v</code>] [<code>-g</code>] [<code>-k</code>] [<code>-a1b</code> <code>-a1d</code> <code>-a1h</code> <code>-a1o</code> <var>base address 1</var>] [<code>-a2b</code> <code>-a2d</code> <code>-a2h</code> <code>-a2o</code> <var>base address 2</var>] [<code>-cb</code>] [<code>-cd</code> <var>upper-limit</var>] [<code>-cl</code>] [<code>-f</code> <var>config-file</var>] [<code>-m</code> <var>marker-file</var>] [<code>-o1b</code> <code>-o1d</code> <code>-o1h</code> <code>-o1o</code> <var>offset1</var>] [<code>-o2b</code> <code>-o2d</code> <code>-o2h</code> <code>-o2o</code> <var>offset2</var>] [<code>-r1</code> <var>searchlog1</var>] [<code>-r2</code> <var>searchlog2</var>] [<code>-s1a</code> <code>-s1ab</code> <code>-s1h</code> <code>-s1hb</code> <var>string (ascii/hex)</var>] [<code>-s2a</code> <code>-s2ab</code> <code>-s2h</code> <code>-s2hb</code> <var>string (ascii/hex)</var>] [<code>-w1</code> <var>searchlog1</var>] [<code>-w2</code> <var>searchlog2</var>] [<var>file1 file2</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dhex</code> is a hex editor. It can be used to alter individual bytes in large files. Since it is a text-mode program based on ncurses, it can run in numerous scenarios. Its special feature is the diff mode: With it, the user has a visual tool for file comparison. This mode is invoked when <code>dhex</code> is called with two instead of one file as parameters.</p> <h2>OPTIONS</h2>
<p>All the options are case-insensitive and can be given as either upper- or lowercase characters.</p>
<dl> 
<dt><code>-ab</code> <code>-ad</code> <code>-ah</code> <code>-ao</code> <var>base address</var></dt> 
<dd>After loading a file, every address gets a base address other than 0. With this, it is easier to work on partial memory dumps. The base address can be given as a binary one with [<code>-ab</code>] , as a decimal one with [<code>-ad</code>] , as a hexadecimal one with [<code>-ah</code>] or an octal with [<code>-ao</code>].</dd> 
<dt><code>-a1b</code> <code>-a1d</code> <code>-a1h</code> <code>-a1o</code> <var>base address 1</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-a2b</code> <code>-a2d</code> <code>-a2h</code> <code>-a2o</code> <var>base address 2</var></dt> 
<dd>For the diff mode, it is possible to set two different base addresses. Again, a binary address can be given as [<code>-a1b</code> <code>-a2b</code>] , as decimal one with [<code>-a1d</code> <code>-a2d</code>] , as hexadecimal one with [<code>-a1h</code> <code>-a2h</code>] or an octal one with [<code>-a1o</code> <code>-a2o</code>]. <p>This base address is calculated into the marker files as well as the searchlogs.</p> </dd> 
<dt><code>-cb</code> <code>-cl</code></dt> 
<dd>Diff mode only: The input files can be correlated from the command line with the best <code>-cb</code> or longest <code>-cl</code> match. This is very slow.</dd> 
<dt><code>-cd</code> <var>upper-limit</var></dt> 
<dd>Diff mode only: The input files can be correlated from the command line with the minimum difference. To improve the correlation speed, an upper limit can be provided.</dd> 
<dt><code>-f</code> <var>configfile</var></dt> 
<dd>Usually, .dhexrc is being read from the invoker's home directory. With this parameter, any other config file can be loaded. See dhexrc(5) for a description of its file format.</dd> 
<dt><code>-g</code></dt> 
<dd>Shows the license</dd> 
<dt><code>-x</code></dt> 
<dd>Starts the hexcal</dd> 
<dt><code>-h</code></dt> 
<dd>Shows the help screen</dd> 
<dt><code>-k</code></dt> 
<dd>Starts the keyboard setup manually before any file is being loaded. This is very helpful when calling <code>dhex</code> from an exotic terminal.</dd> 
<dt><code>-m</code> <var>markerfile</var></dt> 
<dd>It is possible in <code>dhex</code> to set bookmarks and store them in a markerfile for later use. With this parameter, the markerfile is being read at start time, making it unnecessary to read them later through the gui. Their file format is described in dhex_markers(5).</dd> 
<dt><code>-ob</code> <code>-od</code> <code>-oh</code> <code>-oo</code> <var>offset</var></dt> 
<dd>After loading a file, the cursor is set to 0, and the first page of bytes is being shown on the screen. With one of those parameters it is possible to start at any other location in the file. The cursorposition could be given as a binary number with [<code>-ob</code>] , as a decimal one with [<code>-od</code>] , as a hexadecimal one with [<code>-oh</code>] or an octal with [<code>-oo</code>].</dd> 
<dt><code>-o1b</code> <code>-o1d</code> <code>-o1h</code> <code>-o1o</code> <var>offset1</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-o2b</code> <code>-o2d</code> <code>-o2h</code> <code>-o2o</code> <var>offset2</var></dt> 
<dd>For the diff mode, it is possible to set two different cursorpositions at start time. Again, the cursorpositions can be given as a binary number with [<code>-o1b</code> <code>-o2b</code>] , as decimal one with [<code>-o1d</code> <code>-o2d</code>] , as hexadecimal one with [<code>-o1h</code> <code>-o2h</code>] or an octal one with [<code>-o1o</code> <code>-o2o</code>]. <p>This way, the first few bytes in a file can be skipped, and just the rest can be compared.</p> </dd> 
<dt><code>-r</code> <var>searchlog</var></dt> 
<dd>When searching from the command line, the offsets are being read from this searchlog. Its format is being described in dhex_searchlog(5).</dd> 
<dt><code>-r1</code> <var>searchlog1</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-r2</code> <var>searchlog2</var></dt> 
<dd>When searching in two files simultaneously, the offsets can be read from two different searchlogs.</dd> 
<dt><code>-sa</code> <code>-sab</code> <code>-sh</code> <code>-shb</code> <var>string</var></dt> 
<dd>Instead of setting the cursor offset to an absolute value, it is possible to search for a specific string from the command line. If there is an additional [<code>-ob</code> <code>-od</code> <code>-oh</code> <code>-oo</code> <var>offset</var>] present, the search will start there. It is possible to read and write search logs with [<code>-r</code> <var>searchlog</var>] and [<code>-w</code> <var>searchlog</var>] respectively. With [<code>-sa</code> <var>string</var>] is being interpreted as ASCII. [<code>-sh</code> <var>string</var>] interprets it as hex. For backwards search, [<code>-sab</code> <var>string</var>] or [<code>-shb</code> <var>string</var>] can be applied.</dd> 
<dt><code>-s1a</code> <code>-s1ab</code> <code>-s1h</code> <code>-s1hb</code> <var>string1</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-s2a</code> <code>-s2ab</code> <code>-s2h</code> <code>-s2hb</code> <var>string2</var></dt> 
<dd>In the diff mode, it is possible to search for two strings in two files simultaneously.</dd> 
<dt><code>-v</code></dt> 
<dd>Prints out the version of <code>dhex</code>.</dd> 
<dt><code>-w</code> <var>searchlog</var></dt> 
<dd>When searching from the command line, write the results into this searchlog and quit. It is being written in the format described in dhex_searchlog(5.)</dd> 
<dt><code>-w1</code> <var>searchlog1</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-w2</code> <var>searchlog2</var></dt> 
<dd>When searching in two files simultaneously, write the results from both searches into those log files.</dd>
</dl> <h2>USER INTERFACE</h2> <h3>General</h3>
<p>Menus have hotkeys, they are being presented in a different color. To jump from one menu item to the next, the cursor keys or the TAB key can be used.</p>
<p>Input fields can be closed by pressing ESC, ENTER, or any cursor key. Only pressing ESC will not save the changes made in there.</p> <h3>The keyboard setup</h3>
<p>When running <code>dhex</code> for the first time, without any configfile present, or with the parameter -k, the first screen shown is that of the keyboard setup. In this screen, the program asks the user to press certain keys. Which are (in order) ESCAPE, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, BACKSPACE, DEL, ENTER, TAB, UP, DOWN, RIGHT, LEFT, PG UP, PG DOWN, HOME, END. It also tells the user what it intends to do with those keys later. So the user can decide on any alternative he chooses. If he does not want to bind a specific function to a certain key, he can simply press ESCAPE and skip to the next question.</p>
<p>After pressing all the keys, the user can chose whether or not to write those keys into the config file.</p> <h3>The main screen</h3>
<p>The main screen is broken down into three columns: The first column contains the offset within the file for the current line. The second column contains the bytes in the file in hex format. Finally, the third coumn contains the same bytes, but this time in ascii format. If a byte is not printable, it is being substituted with a '.'. How many bytes are are being shown in a line depends on the width of the terminal. For example, if the terminal is 80 characters wide, 16 bytes are being shown in each line.</p>
<p>If no other [<code>-o</code>] or [<code>-a</code>] parameter was given at start time, the cursor is being set to offset 0. It is also being shown in the hex column. Here, it can be moved with the cursor keys. When entering a hexadecimal number, the file is being edited. The file can be edited in the ascii column as well, simply by pressing the TAB key (or whichever key was substituted for it in the keyboard setup). Pressing TAB again will return the cursor to the hex column. Pressing F9 (or its substitute) will undo the last of the changes. Changes are being shown in a different color.</p>
<p>Editing is not possible in the diff mode. Here, pressing the cursor keys will move both files synchronously.</p> <h3>The goto screen</h3>
<p>Pressing F1 (or its substitute) will open the Goto... screen. Here, it is possible to jump to a specific address directly, without the need of scrolling there with the cursor keys. The address can be entered in the 'To' field, either absolute or relative (to leap over a specified amount of bytes). An absolute address is being chosen by pressing '=', and a relative one by pressing '+' or '-', for a positive or negative leap respectively. Regardless of the addressing mode, it has to be entered as a hexadecimal number.</p>
<p>It is also possible to set up to ten bookmarks in this screen: Pressing '0'...'9' will select one of them. Moving the cursor to &quot;Set&quot; and pressing ENTER will alter one of those book marks. The &quot;Diff:&quot; fields are showing the difference between the actual cursor position and the bookmark.</p>
<p>Bookmarks can be stored and loaded, for this there are the &quot;Save Markers&quot; and &quot;Load Markers&quot; items on the bottom. Upon selecting one of them, the user is being prompted for a filename. It is possible to load a marker file at start time, by providing the [<code>-m</code> <var>markerfile</var>] parameter. dhex_markers(5) describes the format of the marker files.</p> <h3>Searching</h3>
<p>Pressing F2 (or its substitute) will open the Search... screen. Here, a short string can be entered (either in hex, or in ascii). If no logfiles are being selected, the cursor will jump to the next occurrence of this search string upon selection of &quot;Go&quot;. It can be chosen if the search is supposed to be conducted forward of backwards.</p>
<p>To jump to the next occurrence, F3 (or its substitute) has to be pressed. To jump to the previous one, F4 has to be pressed. The search itself wraps at the edges of the file, meaning that when it reaches the end, it will start from the beginning and vice versa.</p>
<p>Searchlogs are an advanced way of searching: Writing to the searchlog does not jump the cursor from one occurrence to the next. Instead, it will write the offsets of all of them into the logfile. Their format is described in dhex_searchlog(5).</p>
<p>Reading from this searchlog means that the search does not cover the whole file: Only the addresses which have been provided in this file are being searched. Thus it is possible to search for specific changes. Like for example the number of lives stored in the save file of a game. dhex_searchlog(5) describes the format of the searchlog.</p> <h3>HexCal</h3>
<p>Pressing F5 (or its substitute) will open a small 64 bit calculator. This calculator is capable of not only performing arithmetic operations (+, -, *, /, modulo), but also logic ones. (and, or, xor, shift). There are three columns to enter numbers as hexadecimals, decimals or in binary format. Pressing 'x' will close this screen. Using the command line argument [<code>-x</code>] will start it from the commandline.</p> <h3>Correlation</h3>
<p>When dhex(1) is running in diff mode, pressing F6 (or its substitute) will open the dialog for file correlation. This will try to find the optimal offset between the two files. There are three algorithms available for finding this offset: Searching for the best match (as many bytes as possible are the same), the longest match (as many consecutive bytes match as possible), or the minimum difference (as little differences between the bytes as possible).</p>
<p>Even though it seems like the same at first, looking for the minimum difference is in fact faster. This can be improved even more, if the user sets an upper difference limit.</p>
<p>Upon selecting Go, the program will search for the optimal offset. This will take some time.</p> <h3>Saving and quitting</h3>
<p>Pressing F10 (or its substitute) will close <code>dhex</code>. In case there have been changes made to the file, a save dialog opens up. Here, it is possible to select whether or not to write the changes back into the file.</p> <h2>FILES</h2>
<p>$HOME/.dhexrc: The default location of the config file. If the $HOME-variable is not set, its location has to be provided manually.</p> <h2>BUGS</h2>
<p>Report bugs to ⟨dettus@dettus.net⟩. Make sure to include DHEX somewhere in the subject.</p> <h2>AUTHOR</h2>
<p>Written by Thomas Dettbarn</p> <h2>SEE ALSO</h2>
<p>dhexrc(5), dhex_markers(5), dhex_searchlog(5)</p>

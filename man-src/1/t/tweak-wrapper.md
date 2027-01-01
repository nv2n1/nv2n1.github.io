---
title: "tweak-wrapper(1)"
name: "tweak-wrapper"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tweak-wrapper/"
description: "tweak – efficient hex editor"
---

<p><b>tweak</b> - efficient hex editor</p> <h2>SYNOPSIS</h2>
<pre><code>tweak [-l | -f] [-e] [-w width] [-o offset] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>tweak</b> is a hex editor. It allows you to edit a file at very low level, letting you see the full and exact binary contents of the file. It can be useful for modifying binary files such as executables, editing disk or CD images, debugging programs that generate binary file formats incorrectly, and many other things.</p>
<p>Unlike simpler hex editors, <b>tweak</b> possesses a fully functional insert mode. This is not useful when editing many of the types of file described above, but can be useful in other situations. Also, an insert mode makes it easy to use <b>tweak</b> to construct new files from scratch.</p>
<p>When you open a file in <b>tweak</b>, you can expect to see the screen contents looking something like this:</p>

<pre>00000000   7F 45 4C 46 01 01 01 00   .ELF....
00000008   00 00 00 00 00 00 00 00   ........
00000010   02 00 03 00 01 00 00 00   ........
00000018   D0 8E 04 08 34 00 00 00   ....4...
00000020   2C EF 01 00 00 00 00 00   ,.......</pre>
<p>The central column shows you the hexadecimal value of each byte in the file you are editing. The column on the right shows the ASCII interpretation of those bytes, where applicable. In the example above, the sequence <b>45 4C 46</b> on the first line translates into the ASCII upper-case letters `ELF', but the subsequent sequence <b>01 01 01 00</b> does not have any printable ASCII representation and so the right-hand column simply prints dots.</p>
<p>The column on the left shows the position within the file of the start of each row.</p>
<p>In fact, when you start <b>tweak</b>, you will usually see 16 bytes of the file per row, not 8 as shown above. However, this is configurable if your screen is narrower - or wider - than the usual 80 columns, or if the file you are editing consists of fixed-size records of some other size.</p>
<p>By default, <b>tweak</b> does not load its entire input file into memory. Instead, it loads it <i>lazily</i>, reading from the file on disk when you request a view of a part of the file it doesn't have stored. When you modify the file, it stores your modifications in memory, but continues to refer to the original disk file for the parts you have not touched. This means you can edit extremely large files (for example, entire CD images) without difficulty; opening such a file is instantaneous, making modifications causes <b>tweak</b>'s memory usage to grow with the size of the changes rather than the size of the whole file, and only when saving the altered version will <b>tweak</b> have to read through the entire input file to write the output.</p>
<p>However, this mode of operation has a disadvantage, which is that if the input file is modified by another program while <b>tweak</b> is running, <b>tweak</b>'s internal data structures will not be sufficient to keep track, and it is likely that the file written out will contain a mixture of the old and new contents of the input file. Therefore, you can disable this lazy loading if you need to; see the <b>-e</b> option below.</p> <h2>OPTIONS</h2>
<p>This section lists the command-line options supported by <b>tweak</b>.</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Runs <b>tweak</b> in `fix' mode, i.e. with the insert function entirely disabled. This might be useful if you are editing a file in which the insert mode is of no use (executables, for example, tend to have strong dependencies on precise file offsets which make it almost impossible to insert data in one without rendering it unusable) and you want to avoid turning it on by mistake.</dd> 
<dt><b>-l</b></dt> 
<dd>Runs <b>tweak</b> in `look' mode. In this mode <b>tweak</b> does not allow you to modify the data at all; it becomes simply a tool for examining a file in detail.</dd> 
<dt><b>-e</b></dt> 
<dd>Runs <b>tweak</b> in `eager' mode. In this mode <b>tweak</b> will read its entire input file when starting up. This causes it to take up more memory, but means that it has no dependency on the input file remaining unmodified, and other programs can alter it if they need to without causing trouble.</dd> 
<dt><b>-w</b> <i>width</i></dt> 
<dd>Specifies the number of bytes <b>tweak</b> will display per line. The default is 16, which fits neatly in an 80-column screen.</dd> 
<dt><b>-o</b> <i>offset</i></dt> 
<dd>If this option is specified, <b>tweak</b> will ensure that the given file offset occurs at the start of a line. For example, if you loaded a file using the options <b>-w 8 -o 0x13</b>, you might see a display a bit like this:</dd>
</dl> 
<pre>00000000                  7F 45 4C        .EL
00000003   46 01 01 01 00 00 00 00   F.......
0000000B   00 00 00 00 00 02 00 03   ........
00000013   00 01 00 00 00 D0 8E 04   ........
0000001B   08 34 00 00 00 2C EF 01   .4...,..</pre>
<p>By putting only three bytes of the file on the very first line, <b>tweak</b> has arranged that the file offset 0x13 (19 in decimal) appears at the beginning of the fourth line.</p>
<p>You might use this option if you knew you were editing a file in a particular format. For example, if your file contained a 53-byte header followed by a series of 22-byte records, you might find it useful to specify the options <b>-w 22 -o 53</b>. This would arrange that after the header, each individual record of the file would appear on precisely one line of <b>tweak</b>'s display.</p> <dl> 
<dt><b>-D</b></dt> 
<dd>If this option is specified, <b>tweak</b> will not attempt to load and edit a file at all, but will simply produce its default <b>.tweakrc</b> file on standard output. This is a useful way to give yourself a starting point if you want to begin reconfiguring <b>tweak</b>'s keyboard layout.</dd>
</dl> <h2>KEYS</h2>
<p>This section describes all the editing keys supported by <b>tweak</b> by default. The default key bindings for <b>tweak</b> are basically Emacs-like.</p> <h3>Movement keys</h3>
<p>The Emacs cursor movement keys should all work, and their counterparts in ordinary function keys ought to work too:</p>
<dl> 
<dt><b>•</b></dt> 
<dd><b>^P</b> and <b>^N</b> go to the previous and next lines; Up and Down should do the same.</dd> 
<dt><b>•</b></dt> 
<dd><b>^B</b> and <b>^F</b> go back and forward one character; Left and Right should do the same.</dd> 
<dt><b>•</b></dt> 
<dd><b>M-v</b> and <b>^V</b> go up and down one screenful at a time; Page Up and Page Down should do the same.</dd> 
<dt><b>•</b></dt> 
<dd><b>^A</b> and <b>^E</b> go to the beginning and end of the line; Home and End should do the same.</dd>
</dl>
<p>Press <b>M-&lt;</b> and <b>M-&gt;</b> go to the beginning and end of the file.</p>
<p>Press <b>^X g</b> to go to a particular byte position in the file; you will be asked to type in the position you want. You can enter it in decimal, or as a hex number with `<b>0x</b>' before it.</p> <h3>Editing keys</h3>
<p>Press Return to move the cursor between the hex section of the screen and the ASCII section.</p>
<p>When in the hex section, you can enter hexadecimal digits to alter data; when in the ASCII section, you can directly type ASCII text.</p>
<p>In ASCII mode, you can also press <b>^Q</b> to literally quote the next input character; for example, if you want to insert a Control-V, you can press <b>^Q^V</b> and <b>tweak</b> will automatically insert the byte value 0x16.</p>
<p>Press <b>^X^I</b>, or the Insert key if you have one, to toggle between overwrite mode and insert mode. In insert mode, typing hex or ASCII input will insert new bytes containing the values you provide. Also, you can then press Backspace to delete the byte to the left of the cursor, or <b>^D</b> or Delete to delete the byte under the cursor.</p> <h3>Cut and paste</h3>
<p>Press <b>^@</b> (this character may be generated by the key combination Control-@, or Control-2, or Control-Space) to mark the end of a selection region. After you do this, the bytes between that mark and the cursor will be highlighted. Press <b>^@</b> again to abandon the selection.</p>
<p>Press <b>M-w</b> while a selection is active to copy the selected region into <b>tweak</b>'s cut buffer.</p>
<p>In insert mode, you also have the option of pressing <b>^W</b> to <i>cut</i> the selected region completely out of the file and place it in the cut buffer.</p>
<p>Finally, press <b>^Y</b> to paste the cut buffer contents back into the file (this will overwrite or insert depending on the current mode).</p> <h3>Searching</h3>
<p>Press <b>^S</b> to search for a byte sequence. You will be asked to enter some text to search for on the bottom line of the screen. You can type this text in ASCII, or as a sequence of hex byte values prefixed with backslashes (<b>\</b>). For example, if you wanted to search for the byte value 5 followed by the word `hello', you might enter <b>\05hello</b>. If you want to specify a literal backslash character, you can either enter it in hex (as <b>\5C</b>), or simply double it on input (<b>\\</b>).</p>
<p>Press <b>^R</b> to search backwards instead of forwards from the current cursor position.</p>
<p>Since <b>tweak</b> deals in pure binary data, searches are always case-sensitive.</p> <h3>Controlling the display</h3>
<p>If you press <b>^X w</b>, you will be asked to enter a new display width. This has the same effect as passing the <b>-w</b> option on the command line. Similarly, pressing <b>^X o</b> allows you to enter a new display offset, equivalent to the <b>-o</b> option.</p>
<p>By default, the current file position and file size are displayed on <b>tweak</b>'s status line in hex. If you prefer them in decimal, you can press <b>^X x</b> or <b>^X h</b> to toggle them between hex and decimal.</p> <h3>Miscellaneous</h3>
<p>Press <b>^L</b> to redraw the screen and recentre the cursor. Press <b>^Z</b> to suspend <b>tweak</b> and return temporarily to the shell.</p>
<p>Press <b>^X^S</b> to save the file you are editing.</p>
<p>Press <b>^X^C</b> to exit <b>tweak</b>. (If you do this with changes unsaved, you will be asked whether you want to save them.)</p> <h2>CONFIGURATION FILE</h2>
<p><b>tweak</b>'s keyboard bindings are configurable. It will attempt to read a file from your home directory called <b>.tweakrc</b>, and if it finds one it will use the keyboard bindings described in it. If it does not find one, it will use its internal default bindings.</p>
<p>Most of the directives in <b>.tweakrc</b> are of the form `<b>bind command-name key</b>'. For example, `<b>bind exit ^X^C</b>'. Additionally, there are two other directives, <b>width</b> and <b>offset</b>, which give the default display parameters if no <b>-w</b> and <b>-o</b> options are specified.</p>
<p>The easiest way to learn about the <b>.tweakrc</b> file is to begin by having <b>tweak</b> output its internal default one:</p>

<pre>tweak -D &gt; $HOME/.tweakrc</pre>
<p>Then you can read the default file, learn the <b>tweak</b> internal command names, and edit the file to do what you want.</p> <h2>BUGS</h2>
<p>This man page probably ought to contain an explicit list of internal command names, rather than simply referring you to the default <b>.tweakrc</b>.</p>

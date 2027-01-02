---
title: "bmore(1)"
name: "bmore"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bmore/"
description: "bmore – browse through a binary file"
---

<p>bmore – browse through a binary file</p> <h2>SYNOPSIS</h2>
<pre><code>bmore [ -acdir ] [ -n lines ] [ -w cols ] [ +linenumber ] [ +/ASCII-pattern ] [ +\Hex-pattern ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>more</b> is a filter that displays the contents of a binary file on the terminal, one screenful at a time. It normally pauses after each screenful, and prints <b>--More--</b> at the bottom of the screen. <b>bmore</b> provides a two-line overlap between screens for continuity. If <b>bmore</b> is reading from a file rather than a pipe, the percentage of characters displayed so far is also shown.</p>
<p><b>bmore</b> scrolls up to display one more screen line in response to a <small>RETURN</small> character; it displays another screenful in response to a <small>SPACE</small> character. Other commands are listed below.</p>
<p>The screen is divided in three sections or panes: The byte offset (extreme left), the hex pane (middle), and an ascii pane (right) which shows as printable characters those bytes in the hex pane. On an 80 column terminal there will be sixteen hex values and their ASCII values on each screen line. Note that (as one would expect) the first byte has the offset '0' (zero).</p>
<p><b>bmore</b> sets the terminal to <i>noecho</i> mode, so that the output can be continuous. Commands that you type do not normally show up on your terminal, except for the <b>/</b> , <b>\</b> and <b>!</b> commands.</p>
<p>If the standard output is not a terminal, <b>more</b> acts just like <b>cat</b>(1V), except that a header is printed before each file in a series.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>ASCII mode: no hex representation of the contents. Non printable characters are displayed as a dot (.)</dd> 
<dt><b>-c</b></dt> 
<dd>Clear before displaying. Redrawing the screen instead of scrolling.</dd> 
<dt><b>-d</b></dt> 
<dd>Display error messages rather than ringing the terminal bell if an unrecognized command is used. This is helpful for inexperienced users.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore case for searching.</dd> 
<dt><b>-n <i>lines</i></b></dt> 
<dd>Displays the indicated number of <i>lines</i> in each screenful, rather than the default (the number of lines in the terminal screen less two).</dd> 
<dt><b>-r</b></dt> 
<dd>Characters between 160 - 254 are displayed as &quot;reverse video text&quot; as used in some legacy systems (Atari, Commodore, Apple II, etc).</dd> 
<dt><b>-w <i>cols</i></b></dt> 
<dd>Display number of <i>cols</i> in each line.</dd> 
<dt><b>+</b><i>linenumber<i></i></i></dt> 
<dd>Start up at <i>linenumber</i>.</dd> 
<dt><b>+/</b><i>ASCII-pattern<i></i></i></dt> 
<dd>Start up at the line containing the regular expression <i>pattern</i>. Note: unlike editors, this construct should <i>not</i> end with a `<b>/</b>'. If it does, then the trailing slash is taken as a character in the search pattern.</dd>
</dl> <h2>USAGE</h2> <h3>Commands</h3>
<p>The commands take effect immediately; it is not necessary to type a carriage return. Up to the time when the command character itself is given, the user may type the line kill character to cancel the numerical argument being formed. In addition, the user may type the erase character to redisplay the `<b>--More--(<i>xx</i>%)</b>' message.</p>
<p>In the following commands, <i>i</i> is a numerical argument (<b>1</b> by default).</p>
<dl> 
<dt><i>i</i>SPACE</dt> 
<dd>Display another screenful, or <i>i</i> more lines if <i>i</i> is specified.</dd> 
<dt><i>i</i>RETURN</dt> 
<dd>Display another line, or <i>i</i> more lines, if specified.</dd> 
<dt><i>i</i><b>^D</b></dt> 
<dd>(CTRL-D) Display (scroll down) 11 more lines. <i>i</i> is given, the scroll size is set to <i>i</i>.</dd> 
<dt><i>i</i>d</dt> 
<dd>Same as <b>^D</b>.</dd> 
<dt><i>i</i><b>z</b></dt> 
<dd>Same as <small>SPACE,</small> except that <i>i</i>, if present, becomes the new default number of lines per screenful.</dd> 
<dt><i>i</i><b>s</b></dt> 
<dd>Skip <i>i</i> lines and then print a screenful.</dd> 
<dt><i>i</i><b>f</b></dt> 
<dd>Skip <i>i</i> screenfuls and then print a screenful.</dd> 
<dt><i>i</i><b>^B</b></dt> 
<dd>(CTRL-B) Skip back <i>i</i> screenfuls and then print a screenful.</dd> 
<dt><i>b</i></dt> 
<dd>Same as <b>^B</b> (CTRL-D).</dd> 
<dt><b>q</b></dt> 
 
<dt><b>Q</b></dt> 
<dd>Exit from <b>more</b>.</dd> 
<dt><b>=</b></dt> 
<dd>Display the current line number.</dd> 
<dt><b>v</b></dt> 
<dd>Drop into the <b>bvi</b>(1) editor at the current offset of the current file.</dd> 
<dt><b>w</b></dt> 
<dd>Drop into the <b>bvi</b>(1) editor at the current offset of the current file. Only the portion of the file displayed on the screen will be loaded.</dd> 
<dt><b>h</b></dt> 
<dd>Help. Give a description of all the <b>more</b> commands.</dd> 
<dt><i>i</i><b>/</b><i>pattern</i></dt> 
<dd>Search for the <i>i</i>th occurrence of the regular expression <i>pattern</i>. Display the screenful starting at the file position that contains the <i>i</i>th match for the regular expression <i>ASCII-pattern</i>, or the end of a pipe, whichever comes first. If <b>bmore</b> is displaying a file and there is no such match, its position in the file remains unchanged. Regular expressions can be edited using erase and kill characters. Erasing back past the first column cancels the search command.</dd> 
<dt><b>'</b></dt> 
<dd>Single quote. Go to the point from which the last search started. If no search has been performed in the current file, go to the beginning of the file.</dd> 
<dt><b>!</b><i>command</i></dt> 
<dd>Invoke a shell to execute <i>command</i>. The characters <b>%</b> and <b>!</b>, when used within <i>command</i> are replaced with the current filename and the previous shell command, respectively. If there is no current filename, <b>%</b> is not expanded. Prepend a backslash to these characters to escape expansion.</dd> 
<dt><i>i</i><b>:n</b></dt> 
<dd>Skip to the <i>i</i>th next filename given in the command line, or to the last filename in the list if <i>i</i> is out of range.</dd> 
<dt><i>i</i><b>:p</b></dt> 
<dd>Skip to the <i>i</i>th previous filename given in the command line, or to the first filename if <i>i</i> is out of range. If given while <b>more</b> is positioned within a file, go to the beginning of the file. If <b>more</b> is reading from a pipe, <b>more</b> simply rings the terminal bell.</dd> 
<dt><b>:f</b></dt> 
<dd>Display the current filename and offset number.</dd> 
<dt><b>:q</b></dt> 
 
<dt><b>:Q</b></dt> 
<dd>Exit from <b>bmore</b> (same as <b>q</b> or <b>Q ).</b></dd> 
<dt><b>.</b></dt> 
<dd>Dot. Repeat the previous command.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/termcap</b></dt> 
<dd>terminal data base</dd> 
<dt><b>/usr/local/share/bmore.help</b></dt> 
<dd>help file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bvi</b>(1), <b><a href="/docs/linux/man/1-more/">more</a></b>(1) <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5)</p> <h2>AUTHOR</h2>
<p>bmore was developed by Gerhard Buergmann, Vienna, Austria <b><i>gerhard@puon.at</i></b></p>

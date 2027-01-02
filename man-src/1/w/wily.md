---
title: "wily(1)"
name: "wily"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wily/"
description: "wily, win, awd – interactive text windows"
---

<p>wily, win, awd – interactive text windows</p> <h2>SYNOPSIS</h2>
<p>wily [ -f varfont ] [ -F fixfont ] [ -c ncol ]</p><p>win [ command ]</p><p>awd [ label ]</p><h2>NOTE</h2>
<p>This manual page is out of date. The original documentation is in /usr/share/doc/wily</p> <h2>DESCRIPTION</h2>
<p><i>Wily</i> manages windows of text that may be edited interactively or by external programs. The interactive interface uses a different interface.</p>
<p>Any named <i>files</i> are read into <i>wily</i> windows before <i>wily</i> accepts input. Plain files display as text; directories display as columnated lists of the names of their components, as in <b>ls -p directory|mc</b> except that the names of subdirectories have a slash appended.</p>
<p>The <b>-f</b> (<b>-F</b>) option sets the default variable-pitch (fixed-pitch) font; the default is <b>/lib/font/bit/lucidasans/euro.8.font</b> (<b>.../lucm/unicode.9.font</b>). Tab intervals are set to the width of 4(8) numeral zeros in the variable-pitch font.</p> <h3>Windows</h3>
<p><i>Wily</i> windows are in two parts: a short <i>tag</i> above a multi-line <i>body</i>. The body typically contains an image of a file, as in <i><a href="/docs/linux/man/1-sam/">sam</a></i>(1), or the output of a program, as in an <i>8½</i>(1) window. The tag contains a number of blank-separated words, followed by a vertical bar character, followed by anything. The first word is the name of the window, typically the name of the associated file or directory, and the other words are commands available in that window. Any text may be added after the bar; examples are strings to search for or commands to execute in that window.</p>
<p>If a window holds a directory, the name (first word of the tag) will end with a slash.</p> <h3>Scrolling</h3>
<p>Each window has a scroll bar to the left of the body. The scroll bar behaves much as in <i><a href="/docs/linux/man/1-sam/">sam</a></i>(1) or <i>8½</i>(1) except that scrolling occurs when the button is pressed, rather than released, and continues as long as the mouse button is held down in the scroll bar. For example, to scroll slowly through a file, hold button 3 down near the top of the scroll bar. Moving the mouse down the scroll bar speeds up the rate of scrolling.</p> <h3>Layout</h3>
<p><i>Wily</i> windows are arranged in columns. By default, it creates two columns when starting; this can be overridden with the <b>-c</b> option. Placement is automatic but may be adjusted using the <i>layout box</i> in the upper left corner of each window and column. Pressing and holding any mouse button in the box drags the associated window or column. For windows, just clicking in the layout box grows the window in place: button 1 grows it a little, button 2 grows it as much as it can, still leaving all other tags in that column visible, and button 3 takes over the column completely, temporarily hiding other windows in the column. (They will return <i>en masse</i> if any of them needs attention.) The layout box in a window is normally white; when it is black in the center, it records that the file is `dirty': <i>Wily</i> believes it is modified from its original contents.</p>
<p>Tags exist at the top of each column and across the whole display. <i>Wily</i> pre-loads them with useful commands. Also, the tag across the top maintains a list of executing long-running commands.</p> <h3>Typing</h3>
<p>The behavior of typed text is similar to that in <i>8½</i>(1) except that the characters are delivered to the tag or body under the mouse; there is no `click to type'. The usual backspacing conventions apply. As in <i><a href="/docs/linux/man/1-sam/">sam</a></i>(1) but not <i>8½</i>, the ESC key selects the text typed since the last mouse action, a feature particularly useful when executing commands. A side effect is that typing ESC with text already selected is identical to a <b>Cut</b> command (<i>q.v.</i>).</p>
<p>All text, including the names of windows, may be edited uniformly.</p>
 <h3>Directory context</h3>
<p>Each window's tag names a directory: explicitly if the window holds a directory; implicitly if it holds a regular file (e.g. the directory <b>/adm</b> if the window holds <b>/adm/users</b>). This directory provides a <i>context</i> for interpreting file names in that window. For example, the string <b>users</b> in a window labeled <b>/adm/</b> or <b>/adm/keys</b> will be interpreted as the file name <b>/adm/users</b>. The directory is defined purely textually, so it can be a non-existent directory or a real directory associated with a non-existent file (e.g. <b>/adm/not-a-file</b>). File names beginning with a slash are assumed to be absolute file names.</p> <h3>Errors</h3>
<p>Windows whose names begin with <b>-</b> or <b>+</b> conventionally hold diagnostics and other data not directly associated with files. A window labeled <b>+Errors</b> receives all diagnostics produced by <i>wily</i> itself. Diagnostics from commands run by <i>wily</i> appear in a window named <i>directory</i><b>/+Errors</b> where <i>directory</i> is identified by the context of the command. These error windows are created when needed.</p> <h3>Mouse button 1</h3>
<p>Mouse button 1 selects text just as in <i><a href="/docs/linux/man/1-sam/">sam</a></i>(1) or <i>8½</i>(1)<i>,</i> including the usual double-clicking conventions.</p> <h3>Mouse button 2</h3>
<p>By an action similar to selecting text with button 1, button 2 indicates text to execute as a command. If the indicated text has multiple white-space-separated words, the first is the command name and the second and subsequent are its arguments. If button 2 is `clicked'—indicates a null string—<i>wily</i> <i>expands</i> the indicated text to find a command to run: if the click is within button-1-selected text, <i>wily</i> takes that selection as the command; otherwise it takes the largest string of valid file name characters containing the click. Valid file name characters are alphanumerics and <b>_</b> <b>.</b> <b>-</b> <b>+</b> <b>/</b>. This behavior is similar to double-clicking with button 1 but, because a null command is meaningless, only a single click is required.</p>
<p>Some commands, all by convention starting with a capital letter, are <i>built-ins</i> that are executed directly by <i>wily</i>:</p>
<dl> 
<dt><b>Cut</b></dt> 
<dd>Delete most recently selected text and place in snarf buffer.</dd> 
<dt><b>Del</b></dt> 
<dd>Delete window. If window is dirty, saves a backup of the file.</dd> 
<dt><b>Delcol</b></dt> 
<dd>Delete column and all its windows, after checking that windows are not dirty.</dd> 
<dt><b>Quit</b></dt> 
<dd>Exit <i>wily</i> after checking that windows are not dirty.</dd> 
<dt><b>Font</b></dt> 
<dd>With no arguments, change the font of the associated window or column from fixed-spaced to proportional-spaced or <i>vice versa.</i> Given a font name argument, change the font of the window to the named font. Other existing windows are unaffected.</dd> 
<dt><b>Get</b></dt> 
<dd>Load file into window, replacing previous contents (after checking for dirtiness as in <b>Del</b>). With no argument, use the existing file name of the window. Given an argument, use that file but do not change the window's file name.</dd> 
<dt><b>Kill</b></dt> 
<dd>Send a <b>kill</b> note to <i>wily</i>-initiated commands named as arguments.</dd> 
<dt><b>Look</b></dt> 
<dd>Search in body for occurrence of literal text indicated by the argument or, if none is given, by the selected text in the body.</dd> 
<dt><b>New</b></dt> 
<dd>Make new window. With arguments, load the named files into windows.</dd> 
<dt><b>Newcol</b></dt> 
<dd>Make new column.</dd> 
<dt><b>Paste</b></dt> 
<dd>Replace most recently selected text with contents of snarf buffer.</dd> 
<dt><b>Put</b></dt> 
<dd>Write window to the named file. With no argument, write to the file named in the tag of the window.</dd> 
<dt><b>Putall</b></dt> 
<dd>Write all dirty windows whose names indicate existing regular files.</dd> 
<dt><b>Redo</b></dt> 
<dd>Complement of <b>Undo</b>.</dd> 
<dt><b>Send</b></dt> 
<dd>Append selected text or snarf buffer to end of body; used mainly with <i>win</i>.</dd> 
<dt><b>Snarf</b></dt> 
<dd>Place selected text in snarf buffer.</dd> 
<dt><b>Sort</b></dt> 
<dd>Arrange the windows in the column from top to bottom in lexicographical order based on their names.</dd> 
<dt><b>Split</b></dt> 
<dd>Create a copy of the window containing most recently selected text.</dd> 
<dt><b>Undo</b></dt> 
<dd>Undo last textual change or set of changes.</dd>
</dl>
<p>A common place to store text for commands is in the tag; in fact <i>wily</i> maintains a set of commands appropriate to the state of the window to the left of the bar in the tag.</p>
<p>If the text indicated with button 2 is not a recognized built-in, it is executed as a shell command. For example, indicating <b>date</b> with button 2 runs <i><a href="/docs/linux/man/1-date/">date</a></i>(1). The standard and error outputs of commands are sent to the error window associated with the directory from which the command was run, which will be created if necessary. For example, in a window <b>/adm/users</b> executing <b>pwd</b> will produce the output <b>/adm</b> in a (possibly newly-created) window labeled <b>/adm/+Errors</b>; in a window containing <b>/sys/src/cmd/sam/sam.c</b> executing <b>make</b> will run <i><a href="/docs/linux/man/1-make/">make</a></i>(1) in <b>/sys/src/cmd/sam</b>, producing output in a window labeled <b>/sys/src/cmd/sam/+Errors</b>.</p> <h3>Mouse button 3</h3>
<p>Pointing at text with button 3 instructs <i>wily</i> to locate or acquire the file, string, etc. described by the indicated text and its context. This description follows the actions taken when button 3 is released after sweeping out some text. In the description, <i>text</i> refers to the text of the original sweep or, if it was null, the result of applying similar expansion rules that apply to button 2 actions.</p>
<p>If the text names an existing window, <i>wily</i> moves the mouse cursor to the selected text in the body of that window. If the text names an existing file with no associated window, <i>wily</i> loads the file into a new window and moves the mouse there.</p>
<p>If the text begins with a colon, it is taken to be an address, in the style of <i><a href="/docs/linux/man/1-sam/">sam</a></i>(1), within the body of the window containing the text. The address is evaluated, the resulting text highlighted, and the mouse moved to it. Thus, in <i>wily</i>, one must type <b>:/regexp</b> or <b>:127</b> not just <b>/regexp</b> or <b>127</b>. (There is an easier way to locate literal text; see below.)</p>
<p>If the text is a file name followed by a colon and an address, <i>wily</i> loads the file and evaluates the address. For example, clicking button 3 anywhere in the text <b>file.c:27</b> will open <b>file.c</b>, select line 27, and put the mouse at the beginning of the line. The rules about Error files, directories, and so on all combine to make this an efficient way to investigate errors from compilers, etc.</p>
<p>If the text is not an address or file, it is taken to be literal text, which is then searched for in the body of the window in which button 3 was clicked. If a match is found, it is selected and the mouse is moved there. Thus, to search for occurrences of a word in a file, just click button 3 on the word. Because of the rule of using the selection as the button 3 action, subsequent clicks will find subsequent occurrences without moving the mouse.</p>
<p>In all these actions, the mouse motion is not done if the text is a null string within a non-null selected string in the tag, so that (for example) complex regular expressions may be selected and applied repeatedly to the body by just clicking button 3 over them.</p> <h3>Chords of mouse buttons</h3>
<p>Several operations are bound to multiple-button actions. After selecting text, with button 1 still down, pressing button 2 executes <b>Cut</b> and button 3 executes <b>Paste</b>. After clicking one button, the other undoes the first; thus (while holding down button 1) 2 followed by 3 is a <b>Snarf</b> that leaves the file undirtied; 3 followed by 2 is a no-op. These actions also apply to text selected by double-clicking because the double-click expansion is made when the second click starts, not when it ends.</p>
<p>Commands may be given extra arguments by a mouse chord with buttons 2 and 1. While holding down button 2 on text to be executed as a command, clicking button 1 appends the text last pointed to by button 1 as a distinct final argument. For example, to search for literal <b>text</b> one may execute <b>Look text</b> with button 2 or instead point at <b>text</b> with button 1 in any window, release button 1, then execute <b>Look</b>, clicking button 1 while 2 is held down.</p>
<p>When an external command (e.g. <i><a href="/docs/linux/man/1-echo/">echo</a></i>(1)) is executed this way, the extra argument is passed as expected and an environment variable <b>$wilyaddr</b> is created that holds, in the form interpreted by button 3, the fully-qualified address of the extra argument.</p> <h3>Support programs</h3>
<p><i>Win</i> creates a new <i>wily</i> window and runs a <i>command</i> (default <b>$SHELL</b>) in it, turning the window into something analogous to an <i>8½</i>(1) window. Executing text in a <i>win</i> window with button 2 is similar to using <b>Send</b>.</p>
<p><i>Awd</i> loads the tag line of its window with the directory in which it's running, suffixed <b>-</b><i>label</i> (default <b>rc</b>); it is intended to be executed by a <b>cd</b> function for use in <i>win</i> windows. An example definition is</p>
<pre>	fn cd { builtin cd $1 &amp;&amp; awd $sysname }
</pre> <h2>FILES</h2>
<dl> 
<dt><b>$home/.wilybak</b></dt> 
<dd>default directory for backup files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>wily</i>(4) <br/> Rob Pike, <i>Acme: A User Interface for Programmers.</i></p>

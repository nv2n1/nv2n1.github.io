---
title: "jed-script(1)"
name: "jed-script"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jed-script/"
description: "Jed – programmers editor"
---

<p>Jed – programmers editor</p> <h2>SYNOPSIS</h2>
<p>jed --version jed-script --version xjed --version</p><p>jed [--secure] [--batch|--script|--help] [options] file ... jed-script [--secure] script file [script options] ... xjed [--secure] [X options] [--batch|--script|--help] [options] file ...</p><h2>DESCRIPTION</h2>
<p><b>Jed - programmers editor</b></p>
<p>Features:</p>
<p>Color syntax <i>highlighting.</i> Emulation of <b>Emacs,</b> <b>EDT,</b> <b>Wordstar,</b> and Brief editors. Extensible in a language resembling C. Completely customizable. Editing TeX files with AUC-TeX style editing (BiBTeX support too). Folding support, and much more...</p>
<p>For complete documentation, see GNU info files, this manual only provides brief tutorial.</p> <h2>OPTIONS</h2> <h3>major options</h3>
<p><i>--version</i></p>
<p>prints the version and compiletime variables.</p><p><i>--help</i></p><p>prints usage information.</p><p><i>--secure</i></p><p>runs Jed in secure mode, e.g. you can't run any external commands with <i>system()</i> or <i>run_shell_cmd().</i></p><p><i>--batch</i></p><p>run Jed in batch mode. This is a non-interactive mode.</p><p><i>--script</i></p><p>this is a mode like <i>--batch</i> but jed does not eval the startup files. It behaves like <i>slsh.</i> You must give the file that should be evaluated as second argument. It's the same as calling <b>jed-script.</b></p> <h3>minor options</h3>
<p><i>-n</i></p>
<p>do not load <i>.jedrc</i> file.</p><p><i>-a 'file'</i></p><p>load <i>file</i> as user configuration file instead of .jedrc.</p><p><i>-e</i></p><p>Set emulation mode. The default in Debian is 'emacs'. Other valid options are 'vi', 'cua', 'ide'.</p><p><i>+ 'n'</i></p><p>goto line <i>n</i> in buffer (notice that in order to this option to take effect, if must appear before the file name in the command line, like 'jed +3 file')</p><p><i>-g 'n'</i></p><p>goto line <i>n</i> in buffer (notice that in order to this option to take effect, if must appear after the file name in the command line, like 'jed file -g 3')</p><p><i>-l 'file'</i></p><p>load <i>file</i> as S-Lang code.</p><p><i>-f 'function'</i></p><p>execute S-Lang function named <i>function</i></p><p><i>-s 'string'</i></p><p>search forward for <i>string</i></p><p><i>-2</i></p><p>split window</p><p><i>-i 'file'</i></p><p>insert <i>file</i> into current buffer.</p> <h3>X options</h3>
<p><b>xjed</b> accepts the common options like <i>-display, -name, -fn and -geometry.</i> Additionally it accepts</p>
<p><i>-facesize SIZE, -fs SIZE</i></p>
<p>if build with XRENDERFONT support, selects the font size <i>SIZE.</i> Use it with the option <i>-fn</i> to select a scalable font.</p><p><i>-foreground COLOR, -fg COLOR</i></p><p>sets the foreground color.</p><p><i>-background COLOR, -bg COLOR</i></p><p>sets the background color.</p><p><i>-fgMouse COLOR, -mfg COLOR</i></p><p>sets the foreground color of the mouse pointer.</p><p><i>-bgMouse COLOR, -mbg COLOR</i></p><p>sets the background color of the mouse pointer.</p><p><i>-Iconic, -ic</i></p><p>start iconified.</p><p><i>-title NAME</i></p><p>sets the window title to <i>NAME.</i></p>
<p>For more options look at <b>xterm.c.</b></p> <h2>CONFIGURATION</h2>
<p><i>Emulating Other Editors</i></p>
<p>JED's ability to create new functions using the <i>S-Lang</i> programming language as well as allowing the user to choose key bindings, makes the emulation of other editors possible. Currently, JED provides reasonable emulation of the <i>Emacs, EDT, and Wordstar</i> editors.</p>

<p><i>Emacs Emulation</i></p>
<p><i>Emacs Emulation</i> is provided by the S-Lang code in <i>emacs.sl.</i> The basic functionality of Emacs is emulated; most Emacs users should have no problem with JED. To enable Emacs emulation in JED, make sure that the line:</p>

<p><i>() = evalfile (&quot;emacs&quot;);</i></p>
<p>is in your <i>jed.rc</i> (.jedrc) startup file. JED is distributed with this line already present in the default jed.rc file.</p>

<p><i>EDT Emulation</i></p>
<p>For <i>EDT</i> emulation, <i>edt.sl</i> must be loaded. This is accomplished by ensuring that the line:</p>

<p><i>() = evalfile (&quot;edt&quot;);</i></p>
<p>is in present in the jed.rc (.jedrc) Startup File.</p>

<p><i>Wordstar Emulation</i></p>
<p>wordstar.sl contains the S-Lang code for JED's Wordstar emulation. Adding the line</p>

<p><i>() = evalfile (&quot;wordstar&quot;);</i></p>
<p>to your jed.rc (.jedrc) startup file will enable JED's Wordstar emulation.</p> <h2>RUN TIME</h2>
<p><i>Status line and Windows</i></p>
<p><i>JED</i> supports multiple windows. Each window may contain the same buffer or different buffers. A status line is displayed immediately below each window. The status line contains information such as the JED version number, the buffer name, <i>mode,</i> etc. Please beware of the following indicators:</p>
<p><i>**</i></p>
<p>buffer has been modified since last save.</p><p><i>%%</i></p><p>buffer is read only.</p><p><i>m</i></p><p>Mark set indicator. This means a region is being defined.</p><p><i>d</i></p><p>File changed on disk indicator. This indicates that the file associated with the buffer is newer than the buffer itself.</p><p><i>s</i></p><p>spot pushed indicator.</p><p><i>+</i></p><p>Undo is enabled for the buffer.</p><p><i>[Narrow]</i></p><p>Buffer is narrowed to a region of LINES.</p><p><i>[Macro]</i></p><p>A macro is being defined.</p>

<p><i>Mini-Buffer.</i></p>
<p>The <i>Mini-Buffer</i> consists of a single line located at the bottom of the screen. Much of the dialog between the user and JED takes place in this buffer. For example, when you search for a string, JED will prompt you for the string in the Mini-Buffer.</p>
<p>The <i>Mini-Buffer</i> also provides a direct link to the S-Lang interpreter. To access the interpreter, press <i>Ctrl-X Esc</i> and the <i>S-Lang&gt;</i> prompt will appear in the Mini-Buffer. Enter any valid S-Lang expression for evaluation by the interpreter.</p>
<p>It is possible to recall data previously entered into the <i>Mini-Buffer</i> by using the up and down arrow keys. This makes it possible to use and edit previous expressions in a convenient and efficient manner.</p>

<p><i>Basic Editing</i></p>
<p><i>Editing with JED</i> is pretty easy - most keys simply insert themselves. Movement around the buffer is usually done using the <i>arrow keys or page up and page down keys.</i> If <i>edt.sl</i> is loaded, the keypads on VTxxx terminals function as well. Here, only the highlights are touched upon (cut/paste operations are not considered `highlights'). In the following, any character prefixed by the <i>^</i> character denotes a Control character. On keyboards without an explicit Escape key, <i>Ctrl-[</i> will most likely generate and Escape character.</p>
<p>A <i>prefix argument</i> to a command may be generated by first hitting the <i>Esc</i> key, then entering the number followed by pressing the desired key. Normally, the prefix argument is used simply for repetition. For example, to move to the right 40 characters, one would press <i>Esc 4 0</i> followed immediately by the right arrow key. This illustrates the use of the repeat argument for repetition. However, the prefix argument may be used in other ways as well. For example, to begin defining a region, one would press the <i>Ctrl-@</i> key. This sets the mark and begins highlighting. Pressing the <i>Ctrl-@</i> key with a prefix argument will abort the act of defining the region and to pop the mark.</p>
<p>The following list of useful keybindings assumes that <i>emacs.sl</i> has been loaded.</p>
<p><i>Ctrl-L</i></p>
<p>Redraw screen.</p><p><i>Ctrl-_</i></p><p>Undo (Control-underscore, also Ctrl-X u').</p><p><i>Esc q</i></p><p>Reformat paragraph (wrap mode). Used with a prefix argument. will justify the paragraph as well.</p><p><i>Esc n</i></p><p>narrow paragraph (wrap mode). Used with a prefix argument will justify the paragraph as well.</p><p><i>Esc ;</i></p><p>Make Language comment (Fortran and C)</p><p><i>Esc \</i></p><p>Trim whitespace around point</p><p><i>Esc !</i></p><p>Execute shell command</p><p><i>Esc $</i></p><p>Ispell word</p><p><i>Ctrl-X ?</i></p><p>Show line/column information.</p><p><i>`</i></p><p>quoted_insert --- insert next char as is (backquote key)</p><p><i>Esc s</i></p><p>Center line.</p><p><i>Esc u</i></p><p>Upcase word.</p><p><i>Esc d</i></p><p>Downcase word.</p><p><i>Esc c</i></p><p>Capitalize word.</p><p><i>Esc x</i></p><p>Get M-x minibuffer prompt with command completion</p><p><i>Ctrl-X Ctrl-B</i></p><p>pop up a list of buffers</p><p><i>Ctrl-X Ctrl-C</i></p><p>exit JED</p><p><i>Ctrl-X 0</i></p><p>Delete Current Window</p><p><i>Ctrl-X 1</i></p><p>One Window.</p><p><i>Ctrl-X 2</i></p><p>Split Window.</p>
<p><i>Ctrl-X o</i></p>
<p>Other window.</p><p><i>Ctrl-X b</i></p><p>switch to buffer</p><p><i>Ctrl-X k</i></p><p>kill buffer</p><p><i>Ctrl-X s</i></p><p>save some buffers</p><p><i>Ctrl-X Esc</i></p><p>Get &quot;S-Lang&gt;&quot; prompt for interface to the S-Lang interpreter.</p><p><i>Esc .</i></p><p>Find tag</p><p><i>Ctrl-@</i></p><p>Set Mark (Begin defining a region). Used with a prefix argument aborts the act of defining the region and pops the Mark.</p> <h2>FILES</h2>
<p><i>JED_ROOT/lib/*.sl</i></p>
<p>these are the default runtime jed slang files (packages like jed-extra can define additional slang library directories)</p><p><i>JED_ROOT/lib/site.sl</i></p><p>This is the default startup file.</p><p><i>/etc/jed.d/*.sl</i></p><p>The system wide configuration files (this is a special Debian feature).</p><p><i>~/.jedrc</i></p><p>Per user configuration file, or</p><p><i>~/.jed/jed.rc</i></p><p>per user configuration file if the Jed_Home_Directory <i>~/.jed/</i> exists.</p> <h2>AUTHOR</h2>
<p><i>John E. Davis &lt;jed@jedsoft.org&gt;</i></p>
<p>Jed's Author</p>
<p>--- This document was <i>translated</i> to nroff by &quot;Boris D. Beletsky&quot; &lt;borik@isracom.co.il&gt;</p>

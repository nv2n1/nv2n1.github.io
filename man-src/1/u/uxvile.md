---
title: "uxvile(1)"
name: "uxvile"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uxvile/"
description: "vile, xvile, uxvile, lxvile – VI Like Emacs"
---

<p>vile, xvile, uxvile, lxvile – <b>VI L</b>ike <b>E</b>macs</p> <h2>SYNOPSIS</h2>
<pre><code>vile [@cmdfile] [+command] [-FhIiRVv] [-gNNN] [-kcryptkey] [-spattern] [-ttag] [filename]...</code></pre><h2>DESCRIPTION</h2>
<p><i>vile</i> is a text editor. This man page is fairly terse. More information can be obtained from the internal help, available with the <b>-h</b> option or by using the “:help” command from within <i>vile</i>.</p>
<p><i>xvile</i> is the same text editor, built as an X-windows application, with fully integrated mouse support, scrollbars, etc.</p>
<p><i>uxvile</i> is a wrapper around <i>xvile</i> which invokes the latter program with the correct locale environment required to use a unicode character set and the “UXVile” X resource class set.</p>
<p><i>lxvile</i> is a wrapper around <i>xvile</i> which invokes the latter program with a font chosen to match the current locale environment.</p> <h2>SPIRIT</h2>
<p><i>vile</i> retains the “finger-feel” if you will, of <i>vi</i>, while adding the multiple buffer and multiple window features of emacs and other editors. It is definitely not a vi clone, in that some substantial stuff is missing, and the screen doesn't look quite the same. The things that you tend to type over and over probably work. Things done less frequently, like configuring a startup file, are somewhat (or very, depending on how ambitious you are) different. But what matters most is that one's “muscle memory” does the right thing to the text in front of you, and that is what <i>vile</i> tries to do for vi users.</p> <h2>OPTIONS</h2>
<p>Vile accumulates most options into two temporary buffers <i>[vileinit]</i> and <i>[vileopts]</i>. The former is executed before reading the first file into a buffer. The latter is executed after reading the first file into a buffer. Each is removed after executing (unless an error is detected).</p> <h3>COMMON OPTIONS</h3>
<dl> 
<dt>-c<i>command</i></dt> 
<dd><i>vile</i> will begin the session on the first file invoking the given command. Legal commands include many ex-style commands, vile-commands, etc., subject to shell quoting. This option is used most often with a line number or search pattern. For example  </dd>
</dl> <pre>vile -c123 filename
vile -c/pattern filename</pre> <dl> 
 
<dd>They correspond to ex-style commands on the given file:  </dd>
</dl> <pre>:123
:/pattern</pre> <dl> 
 
<dd>These are more verbose equivalents:  </dd>
</dl> <pre>vile -c'123 goto-line' filename
vile -c'search-forward /pattern/' filename</pre> <dl> 
 
<dd>You can use more than one command, e.g.,  </dd>
</dl>
<p>vile -c'123' -c'10*goto-col' filename</p>
<dl> 
 
<dd>to put the cursor on column 10 of line 123. The “*”(or “:” separates the repeat count (used by <i>goto-col</i>) from the line- or range-specification used by line-oriented commands.</dd> 
<dt>@<i>cmdfile</i></dt> 
<dd><i>vile</i> will run the specified file as its startup file, and will bypass any normal startup file (i.e. <i>.vilerc</i>) or environment variable (i.e. <i>$VILEINIT</i>). This is added to <i>[vileinit]</i>.</dd> 
<dt>-D</dt> 
<dd>tells <i>vile</i> to trace the results of macro execution into the hidden buffer “[Trace]”.</dd> 
<dt>-e | -E</dt> 
<dd>Invokes <i>vile</i> in “noview” mode - changes are permitted to any buffer while in this mode (see “-v”.</dd> 
<dt>-F</dt> 
<dd>will run the syntax filter that applies to each filename on the command-line, and write the attributed text to the standard output.</dd> 
<dt>-h</dt> 
<dd>Invokes <i>vile</i> on the helpfile. See “-?” for a short usage message.</dd> 
<dt>-i | -I</dt> 
<dd>Tells <i>vile</i> to use <i>vileinit.rc</i> (which is installed) as the initialization file. If you do not have a .vilerc, <i>vile</i> will make a short one that sources <i>vileinit.rc</i> This is added to <i>[vileinit]</i>.</dd> 
<dt>-k <i>cryptkey</i> | -K <i>cryptkey</i></dt> 
<dd>Specifies an encryption/decryption key. See below for further discussion. This option applies only locally to the buffers named on the command-line, and is not added to <i>[vileopts]</i>, since that is executed too late.</dd> 
<dt>-R</dt> 
<dd>Invokes <i>vile</i> in “readonly” mode - no writes are permitted while in this mode. (This will also be true if <i>vile</i> is invoked as <i>view</i>, or if “readonly” mode is set in the startup file.)</dd> 
<dt>-s <i>pattern</i> | -S <i>pattern</i></dt> 
<dd>In the first file, <i>vile</i> will execute an initial search for the given pattern. This is not the same as “-c/<i>pattern</i>” since that positions the cursor to the line matching the pattern. This option positions the cursor within the line.</dd> 
<dt>-t <i>tag</i></dt> 
<dd><i>vile</i> will edit the correct file and move the cursor to the location of the tag. This requires a tagsfile created with the <i><a href="/docs/linux/man/1-ctags/">ctags</a></i>(1) command. The option -T is equivalent, and can be used when X11 option parsing eats the -t.</dd> 
<dt>-U</dt> 
<dd>overrides the $system-crlf variable, making new buffers start in dos mode.</dd> 
<dt>-u</dt> 
<dd>overrides the $system-crlf variable, making new buffers start in nodos mode.</dd> 
<dt>-v</dt> 
<dd>Invokes <i>vile</i> in “view” mode - no changes are permitted to any buffer while in this mode (see “-e”.</dd> 
<dt>-V</dt> 
<dd><i>vile</i> will report its version number.</dd> 
<dt>-?</dt> 
<dd>If an option is not recognized (or the special option “?” is given), <i>vile</i> prints a short usage message. Normally that is sent to the standard output. The GUI <i>winvile</i> displays this information in a window.</dd>
</dl> <h3>SCREENSIZE OPTIONS</h3>
<p>Screensize can be set from the command line for certain configurations:</p>
<dl> 
<dt>-25 -43 -50 -60</dt> 
<dd>On PC systems you may be able to set the initial screen resolution from the command line.</dd> 
<dt>-80 -132</dt> 
<dd>On VMS systems you may be able to set the initial screen resolution from the command line. See <i>vile.hlp</i> for details.</dd>
</dl> <h3>X11 OPTIONS</h3>
<p><i>xvile</i>-specific command-line options are detailed in the help file (see “Standard X command line arguments”. The standard ones (e.g., -display, -fn, -geometry, -name, etc.) are all supported.</p> <h3>OBSOLETE OPTIONS</h3>
<p>vile recognizes some options which duplicate the functionality of the POSIX “-c” option:</p>
<dl> 
<dt>+<i>command</i></dt> 
<dd>This has the same effect as “-c<i>command</i>”</dd> 
<dt>-g <i>NNN</i> | -G <i>NNN</i></dt> 
<dd>This has the same effect as “-c<i>NNN</i>” <i>vile</i> will begin the session on the first file jumping to the given line number <i>NNN</i>.</dd>
</dl> <h2>INVOCATION</h2>
<p>vile will edit the files specified on the command line. If no files are specified, and standard input is not connected to a terminal, then vile will bring up a buffer containing the output of the pipe it is connected to, and will re-open /dev/tty for commands. Files (except for the first) are not actually read into buffers until “visited” All buffers are kept in memory: machines with not much memory or swap space may have trouble with this.</p> <h2>STARTUP</h2>
<p>If the <i>@</i>cmdfile option is given, then the file given as “cmdfile” will be run before any files are loaded. If no <i>@</i> option appears, startup commands will be taken from the user's <i>VILEINIT</i> variable, if it is set, from the file <i>.vilerc</i> in the current directory, if it exists, or from <i>$HOME/.vilerc</i>, as a last resort. See the help file for examples of what sorts of things might go into these command files.</p> <h2>COMMANDS</h2>
<p>Please refer to the help available within <i>vile</i> for <i>vile</i>-specific commands. (That document, however, assumes familiarity with vi.) Short descriptions of each <i>vile</i> command may be obtained with the “:describe-function” and “:describe-key” commands. All commands may be listed with “:show-commands”</p>
<p>Additional documentation on writing macros using the internal scripting language can be found in the file <i>macros.doc</i>, distributed with the vile source.</p> <h2>RELATED PROGRAMS</h2> <h3>xvile</h3>
<p><i>vile</i> may also be built and installed as <i>xvile</i>, in which case it behaves as a native X Windows application, with scrollbars, better mouse support, etc.</p>
<p>The help file has more information on this in the section <i>X Window System specifics</i>.</p> <h3>vile-manfilt</h3>
<p>There is a program distributed with the vile source which is usually installed as <i>vile-manfilt</i>. It may be used in conjunction with <i>vile</i> or <i>xvile</i> (with the help of the macros in the file manpage.rc) to filter and view system manual pages. <i>xvile</i> will even (with your font set properly) display certain portions of the manual page text in bold or italics as appropriate.</p>
<p>See the help file section on <i>Filtering “man” pages</i> for details.</p> <h3>Syntax filters</h3>
<p>Likewise, there are several language filters, e.g., <i>vile-c-filt</i> for C, which can embolden, underline, or perform coloring on program source code.</p>
<p>Again, see the help file section on <i>Syntax Coloring</i> for more information.</p> <h2>UTILITY SCRIPTS</h2>
<p>Vile is not simply an interactive program. Its macro language and use of environment variables lets it be useful in scripting.</p> <h3>vile-libdir-path</h3>
<p>The syntax filters and <i>vile-manfilt</i> may not be installed where you would execute them in your <b>PATH</b>. The <i>vile-libdir-path</i> script looks in the usual places and prints an updated <b>PATH</b> variable which other scripts can use when executing these programs.</p> <h3>vile-pager</h3>
<p>Vile can be used as a <i>pager</i> (typical examples include <i>more</i> and <i>less</i>). This script uses <i>vile-manfilt</i> to preprocess a file which is piped to vile, adding markup which vile displays properly.</p>
<p>Unlike a typical pager, <i>vile-pager</i> handles multi-line color escape sequences, and multiple levels of overstrikes. But unlike a typical pager, <i>vile-pager</i> expects the pipe to be closed before it starts displaying.</p> <h3>vile-to-html</h3>
<p>Vile's “-F” option makes it act like a smart interface to the collection of syntax filters. But its output uses vile's internal markup rather than standard escape sequences. Vile's utilities include programs which translate that markup into different formats:</p>
<dl> 
<dt><i>atr2ansi</i></dt> 
<dd>converts the markup to ANSI escape sequences.</dd> 
<dt><i>atr2html</i></dt> 
<dd>converts the markup to HTML (with color).</dd> 
<dt><i>atr2text</i></dt> 
<dd>converts the markup to plain text.</dd>
</dl>
<p>The <i>vile-to-html</i> script uses <i>atr2html</i> to convert a text file into HTML using color.</p> <h2>ENCRYPTION</h2>
<p>The program <i>vile-crypt</i> can be used to encrypt/decrypt files using the same algorithm as <i>microEmac</i>'s internal crypt algorithm. This program, which uses public domain code written by Dana Hoggatt, is no longer used in vile, though it is provided for compatibility.</p>
<p><i>vile</i> currently uses the <i><a href="/docs/linux/man/3-crypt/">crypt</a>(3)</i> function for encryption/decryption, which is available on most Unix systems. This ensures that <i>vile</i> is able to read and write files compatibly with vi (but not vim, which uses an different algorithm derived from info-zip). The editor's encryption/decryption key can be specified on the command line with “-k key” Text to be encrypted can be specified as filenames on the command line, or provided as the standard input.</p>
<p>On systems with a getpass() library routine, the user will be prompted for the encryption key if it is not given on the command line. To accommodate systems (such as linux) where the getpass() library routine is not interruptible from the keyboard, entering a crypt-key password which ends in ^C will cause the program to quit.</p>
<p>See the help file for more information on <i>vile</i>'s encryption support, including a discussion of a collection of macros that interface with GNU's gpg package.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>VILEINIT</b></dt> 
<dd>Editor initialization commands in lieu of a startup file. These are copied into <i>[vileinit]</i>, and executed.</dd> 
<dt><b>VILE_HELP_FILE</b></dt> 
<dd>Override the name of the help file, normally “vile.hlp”.</dd> 
<dt><b>VILE_LIBDIR_PATH</b></dt> 
<dd>Augment $PATH when searching for a filter program.</dd> 
<dt><b>VILE_STARTUP_FILE</b></dt> 
<dd>Override the name of the startup file, normally “.vilerc” (or “vile.rc” for non-UNIX systems).</dd> 
<dt><b>VILE_STARTUP_PATH</b></dt> 
<dd>Override the search path for the startup and help files.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Your favorite vi document, the file <i>macros.doc</i>, and the <i>vile</i> help page, available with the <i>-h</i> option or as the text file <i>vile.hlp</i>.</p> <h2>DEBTS and CREDITS</h2>
<p><i>vile</i> was originally built from a copy of microEmacs, so a large debt of gratitude is due to the developers of that program. A lot of people have helped with code and bug reports on <i>vile</i>. Names are named at the bottom of the help file.</p> <h2>AUTHORS</h2>
<p><i>vile</i> was created by Paul Fox, Tom Dickey, and Kevin Buettner.</p> <h2>BUGS</h2>
<p>The &quot;<b>VI L</b>ike <b>E</b>macs” joke isn't really funny. It only sounds that way. :-) Other suspicious behavior should be reported via the project mailing list, or via the web-based bug reporting system. Both of these are available here:</p>
<p>https://savannah.nongnu.org/projects/vile</p>

---
title: "vtprint(1)"
name: "vtprint"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vtprint/"
description: "vtprint – print files from UNIX host to printer attached to local terminal"
---

<p>vtprint – print files from UNIX host to printer attached to local terminal</p> <h2>SYNOPSIS</h2>
<pre><code>vtprint [ -bBcCdDeEfFhlnNqQtvw ] [ -L vtprintcap ] [ -T termtype ] [ -V device ] [ filename... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>vtprint</b> is a simple filter that prints ASCII text to a printer connected to a terminal or terminal emulator. It uses terminal escape sequences to print, and can substitute for <b><a href="/docs/linux/man/1-lpr/">lpr</a>(1)</b> in circumstances where the printer is not connected directly to the host or available via TCP/IP.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Causes <b>vtprint</b> to open the output stream in binary modes, overriding any automatic postprocessing done by the host (e.g. CR/LF translations). This has no effect if the output stream is not a tty device.</dd> 
<dt><b>-B</b></dt> 
<dd>Undoes the effect of the <b>-b</b> option. Note that this does <i>not</i> open the output stream in text mode if it would not normally be opened in that mode.</dd> 
<dt><b>-c</b></dt> 
<dd>Causes <b>vtprint</b> to append any linefeeds (ASCII 0xA) with carriage returns (ASCII 0xD). This is useful for printing data from a UNIX or similar host to an MS-DOS system's printer that expects CR/LF line termination.</dd> 
<dt><b>-C</b></dt> 
<dd>Causes <b>vtprint</b> to pass all carriage returns and linefeeds unmodified.</dd> 
<dt><b>-d</b></dt> 
<dd>Use the tty device file instead of stdout for output. This is defined as <b>/dev/tty</b> on this system. (This is operating system specific and may vary from system to system.) This is useful for using <b>vtprint</b> as a pipe called by programs that suppress or redirect the stdout stream of the pipe or printing process.</dd> 
<dt><b>-D</b></dt> 
<dd>Use the stdout stream for output, rather than a tty device file.</dd> 
<dt><b>-e</b></dt> 
<dd>Forces <b>vtprint</b> to ignore the TERM environment variable and use the builtin control codes instead.</dd> 
<dt><b>-E</b></dt> 
<dd>Undoes the effect of the <b>-e</b> option, which allows <b>vtprint</b> to attempt to find an entry in <b>/etc/vtprintcap</b> for the TERM value and use the corresponding control codes.</dd> 
<dt><b>-f</b></dt> 
<dd>Requests <b>vtprint</b> to suppress inclusion of formfeeds (ASCII 0xC) between multiple files. Note that this has no affect on any formfeeds that may be present in the input files already.</dd> 
<dt><b>-F</b></dt> 
<dd>Requests <b>vtprint</b> to include formfeeds between multiple files specified on the command-line and at the end of the last file printed.</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a simple usage message.</dd> 
<dt><b>-l</b></dt> 
<dd>Print out the <b>vtprint</b> license agreement.</dd> 
<dt><b>-L</b><i> vtprintcap</i></dt> 
<dd>Specifies an alternate file to use instead of <b>/etc/vtprintcap</b>.</dd> 
<dt><b>-n</b></dt> 
<dd>Causes <b>vtprint</b> to strip the CR from any CR/LF sequences. This will not affect handling of any CRs present elsewhere in the file.</dd> 
<dt><b>-N</b></dt> 
<dd>Causes <b>vtprint</b> to pass all carriage returns and linefeeds unmodified.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Suppress various status messages from being displayed, useful in situations where <b>vtprint</b> is used as part of a shell script, for example.</dd> 
<dt><b>-Q</b></dt> 
<dd>Cancels the effect of the <b>-q</b> option, allowing normal progress reporting to occur.</dd> 
<dt><b>-t</b></dt> 
<dd>Force the use of the TERM variable to perform a look up of the control sequences to be used in <b>/etc/vtprintcap</b>. If an entry in that file can't be found, <b>vtprint</b> will abort with an error.</dd> 
<dt><b>-T</b><i> termtype</i></dt> 
<dd>Use the value of <i>termtype</i> instead of the value of the TERM environment variable when performing lookups in <b>/etc/vtprintcap</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-V</b><i> device</i></dt> 
<dd>Specifies an alternate device file instead of <b>/dev/tty</b> to use.</dd> 
<dt><b>-w</b></dt> 
<dd>Display important warranty waiver information. NO WARRANTY!</dd> 
<dt><b>--</b></dt> 
<dd>This option changes no special operational parameters of <b>vtprint.</b> But it does indicate to the program that all of the command-line arguments which follow are to be parsed as filenames, even if they begin with a dash. Hence to process a single file with the name &quot;file&quot; you would call <b>vtprint</b> as &quot; <b>vtprint</b> -- -file&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TERM</dt> 
<dd>the type of the terminal <b>vtprint</b> will assume is being used.</dd> 
<dt>VTPRINT</dt> 
<dd>string of options to be used by <b>vtprint.</b></dd>
</dl> <h2>AUTHOR</h2>
<p><b>vtprint</b> was written by Garrett D'Amore, on December 27, 1993 and last modified on October 25, 1994. It is heavily derived from a similar program, called <b>lprint,</b> by the same author. He can be reached via Internet e-mail at garrett@sciences.sdsu.edu.</p> <h2>DISTRIBUTION</h2>
<p>The latest version of <b>vtprint</b> can be obtained by anonymous ftp at ftp.sdsu.edu in the <b>/pub/vtprint</b> directory. Please read the <b>INDEX</b> and <b>README</b> files before downloading.</p>
<p>If you do not have ftp availability, then you can request a uuencoded copy of <b>vtprint</b> be sent to you via e-mail from the author. The author is also willing to make other arrangements as needed, within certain limitations.</p> <h2>MAILING LIST</h2>
<p>A mailing list for the discussion of topics related to and about <b>vtprint</b> exists. To subscribe to this mailing list, send a message to &quot;vtprint-request@sdsu.edu&quot; with the word &quot;subscribe&quot; as the body. An automated list server will reply with information about the mailing list.</p> <h2>COPYRIGHT</h2>
<p><b>vtprint</b> is copyrighted 1994, by Garrett D'Amore. It may be freely redistributed or modified, so long as this and any other copyright notices are included in their original form with the program. The user is granted the right to use this program without limitation.</p> <h2>DISCLAIMER</h2>
<p><b>vtprint</b> is provided WITHOUT WARRANTY. The user agrees to indemnify the author from any claims of damage or loss arising from the use of or inability to use this program. In other words, USE AT YOUR OWN RISK!</p> <h2>CAVEATS</h2>
<p><b>vtprint</b> cannot be used to print files containing non-printable characters, as these may cause conflicts with the terminal or emulator used.</p>
<p>When used over a serial (modem) connection, <b>vtprint</b> may not work properly unless hardware (CTS/RTS) flow control is used. This is due to the fact that most printers are slower than serial connections in common use.</p>
<p><b>vtprint</b> uses terminal escape sequences to print, and not all terminal emulators support these sequences, and of those that do, some support it differently. You can find a listing of some of the programs known to work and not to work with <b>vtprint</b> in the file <b>COMPAT.</b> The best thing to do is try your particular emulator, and find out if it works. The author would appreciate any reports of success or failure, or strange behavior. You can send those to him via Internet e-mail. (See the <b>AUTHOR</b> chapter for how to reach him.)</p>
<p>The <b>/etc/vtprintcap</b> file is still largely incomplete. The author would very much appreciate it if individuals with more information different terminals would get in contact with him so that support can be added for these terminals in the master archive.</p>
<p>Do <i>not</i> background this program, as it has no way of knowing when it is in the background and when it is in the foreground. This will result in your foreground process' output being printed as well as the output from <b>vtprint.</b></p> <h2>FILES</h2>
<p><b>/etc/vtprintcap</b></p> <h2>TODOS</h2>
<p>Fix any bugs present, clean-up the documentation, continue to build upon entries in the <b>COMPAT</b> and <b>/etc/vtprintcap</b> files, and finally, finish getting a college education!</p> <h2>BUGS</h2>
<p><b>vtprint</b> doesn't handle some signals properly, especially the SIGKILL and SIGSTOP signals, which can't be caught anyway. Also it doesn't check to see if you have backgrounded the process. The resulting condition may leave all output directed to the printer instead of the screen. The fix for this condition is to run the provided <b>vtprtoff</b> program with no arguments, which will restore normal screen output. (You probably won't be able to see what you're typing while you start <b>vtprtoff</b> from the shell.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lpr/">lpr</a>(1), </b> <b>vtprintcap(5), </b> <b>vtprtoff(1)</b></p>

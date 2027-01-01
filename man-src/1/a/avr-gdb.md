---

title: "avr-gdb(1)"
name: "avr-gdb"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avr-gdb/"
description: "avr-gdb – The GBU debugger for AVR"
---

<p>avr-gdb – The GBU debugger for AVR</p> <h2>DESCRIPTION</h2>
<p>This is the GNU debugger. Usage:</p>
<dl> 
 
<dd>avr-gdb [options] [executable-file [core-file or process-id]] avr-gdb [options] <b>--args</b> executable-file [inferior-arguments ...]</dd>
</dl>
<p>Selection of debuggee and its files:</p>
<dl> 
<dt><b>--args</b></dt> 
<dd>Arguments after executable-file are passed to inferior.</dd> 
<dt><b>--core</b>=<i>COREFILE</i></dt> 
<dd>Analyze the core dump COREFILE.</dd> 
<dt><b>--exec</b>=<i>EXECFILE</i></dt> 
<dd>Use EXECFILE as the executable.</dd> 
<dt><b>--pid</b>=<i>PID</i></dt> 
<dd>Attach to running process PID.</dd> 
<dt><b>--directory</b>=<i>DIR</i></dt> 
<dd>Search for source files in DIR.</dd> 
<dt><b>--se</b>=<i>FILE</i></dt> 
<dd>Use FILE as symbol file and executable file.</dd> 
<dt><b>--symbols</b>=<i>SYMFILE</i></dt> 
<dd>Read symbols from SYMFILE.</dd> 
<dt><b>--readnow</b></dt> 
<dd>Fully read symbol files on first access.</dd> 
<dt><b>--readnever</b></dt> 
<dd>Do not read symbol files.</dd> 
<dt><b>--write</b></dt> 
<dd>Set writing into executable and core files.</dd>
</dl>
<p>Initial commands and command files:</p>
<p><b>--command</b>=<i>FILE</i>, <b>-x</b> Execute GDB commands from FILE.</p>
<dl> 
<dt><b>--init-command</b>=<i>FILE</i>, <b>-ix</b></dt> 
<dd>Like <b>-x</b> but execute commands before loading inferior.</dd> 
<dt><b>--eval-command</b>=<i>COMMAND</i>, <b>-ex</b></dt> 
<dd>Execute a single GDB command. May be used multiple times and in conjunction with <b>--command</b>.</dd> 
<dt><b>--init-eval-command</b>=<i>COMMAND</i>, <b>-iex</b></dt> 
<dd>Like <b>-ex</b> but before loading inferior.</dd> 
<dt><b>--nh</b></dt> 
<dd>Do not read ~/.gdbinit.</dd> 
<dt><b>--nx</b></dt> 
<dd>Do not read any .gdbinit files in any directory.</dd>
</dl>
<p>Output and user interface control:</p>
<dl> 
<dt><b>--fullname</b></dt> 
<dd>Output information used by emacs-GDB interface.</dd> 
<dt><b>--interpreter</b>=<i>INTERP</i></dt> 
<dd>Select a specific interpreter / user interface.</dd> 
<dt><b>--tty</b>=<i>TTY</i></dt> 
<dd>Use TTY for input/output by the program being debugged.</dd> 
<dt><b>-w</b></dt> 
<dd>Use the GUI interface.</dd> 
<dt><b>--nw</b></dt> 
<dd>Do not use the GUI interface.</dd> 
<dt><b>--tui</b></dt> 
<dd>Use a terminal user interface.</dd> 
<dt><b>--dbx</b></dt> 
<dd>DBX compatibility mode.</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>Do not print version number on startup.</dd>
</dl>
<p>Operating modes:</p>
<dl> 
<dt><b>--batch</b></dt> 
<dd>Exit after processing options.</dd> 
<dt><b>--batch-silent</b></dt> 
<dd>Like <b>--batch</b>, but suppress all gdb stdout output.</dd> 
<dt><b>--return-child-result</b></dt> 
<dd>GDB exit code will be the child's exit code.</dd> 
<dt><b>--configuration</b></dt> 
<dd>Print details about GDB configuration and then exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print this message and then exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and then exit.</dd>
</dl>
<p>Remote debugging options:</p>
<dl> 
<dt><b>-b</b> BAUDRATE</dt> 
<dd>Set serial port baud rate used for remote debugging.</dd> 
<dt><b>-l</b> TIMEOUT</dt> 
<dd>Set timeout in seconds for remote debugging.</dd>
</dl>
<p>Other options:</p>
<dl> 
<dt><b>--cd</b>=<i>DIR</i></dt> 
<dd>Change current directory to DIR.</dd> 
<dt><b>--data-directory</b>=<i>DIR</i>, <b>-D</b></dt> 
<dd>Set GDB's data-directory to DIR.</dd>
</dl>
<p>At startup, GDB reads the following early init files and executes their commands:</p>
<dl> 
 
<dd>None found.</dd>
</dl> <h3>At startup, GDB reads the following init files and executes their commands:</h3>
<dl> 
 
<dd>None found.</dd>
</dl>
<p>For more information, type &quot;help&quot; from within GDB, or consult the GDB manual (available as on-line info or a printed manual).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://www.gnu.org/software/gdb/bugs/&gt;.</p>
<p>You can ask GDB-related questions on the GDB users mailing list (gdb@sourceware.org) or on GDB's IRC channel (#gdb on Freenode).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gdb</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gdb</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gdb</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

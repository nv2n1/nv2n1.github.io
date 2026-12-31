---

title: "gdbserver(1)"
name: "gdbserver"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbserver/"
description: "gdbserver – Remote Server for the GNU Debugger"
---

<p>gdbserver – Remote Server for the GNU Debugger</p> <h2>SYNOPSIS</h2>
<p>gdbserver comm prog [args...]</p><p>gdbserver --attach comm pid</p><p>gdbserver --multi comm</p><h2>DESCRIPTION</h2>
<p><b>gdbserver</b> is a program that allows you to run GDB on a different machine than the one which is running the program being debugged.</p>
<p>Usage (server (target) side):</p>
<p>First, you need to have a copy of the program you want to debug put onto the target system. The program can be stripped to save space if needed, as <b>gdbserver</b> doesn't care about symbols. All symbol handling is taken care of by the GDB running on the host system.</p>
<p>To use the server, you log on to the target system, and run the <b>gdbserver</b> program. You must tell it (a) how to communicate with GDB, (b) the name of your program, and (c) its arguments. The general syntax is:</p>

<pre>        target&gt; gdbserver &lt;comm&gt; &lt;program&gt; [&lt;args&gt; ...]
</pre>
<p>For example, using a serial port, you might say:</p>

<pre>        target&gt; gdbserver /dev/com1 emacs foo.txt
</pre>
<p>This tells <b>gdbserver</b> to debug emacs with an argument of foo.txt, and to communicate with GDB via <i>/dev/com1</i>. <b>gdbserver</b> now waits patiently for the host GDB to communicate with it.</p>
<p>To use a TCP connection, you could say:</p>

<pre>        target&gt; gdbserver host:2345 emacs foo.txt
</pre>
<p>This says pretty much the same thing as the last example, except that we are going to communicate with the &quot;host&quot; GDB via TCP. The &quot;host:2345&quot; argument means that we are expecting to see a TCP connection from &quot;host&quot; to local TCP port 2345. (Currently, the &quot;host&quot; part is ignored.) You can choose any number you want for the port number as long as it does not conflict with any existing TCP ports on the target system. This same port number must be used in the host GDBs &quot;target remote&quot; command, which will be described shortly. Note that if you chose a port number that conflicts with another service, <b>gdbserver</b> will print an error message and exit.</p>
<p><b>gdbserver</b> can also attach to running programs. This is accomplished via the <b>--attach</b> argument. The syntax is:</p>

<pre>        target&gt; gdbserver --attach &lt;comm&gt; &lt;pid&gt;
</pre>
<p><i>pid</i> is the process ID of a currently running process. It isn't necessary to point <b>gdbserver</b> at a binary for the running process.</p>
<p>To start &quot;gdbserver&quot; without supplying an initial command to run or process ID to attach, use the <b>--multi</b> command line option. In such case you should connect using &quot;target extended-remote&quot; to start the program you want to debug.</p>

<pre>        target&gt; gdbserver --multi &lt;comm&gt;
</pre>
<p>Usage (host side):</p>
<p>You need an unstripped copy of the target program on your host system, since GDB needs to examine its symbol tables and such. Start up GDB as you normally would, with the target program as the first argument. (You may need to use the <b>--baud</b> option if the serial line is running at anything except 9600 baud.) That is &quot;gdb TARGET-PROG&quot;, or &quot;gdb --baud BAUD TARGET-PROG&quot;. After that, the only new command you need to know about is &quot;target remote&quot; (or &quot;target extended-remote&quot;). Its argument is either a device name (usually a serial device, like <i>/dev/ttyb</i>), or a &quot;HOST:PORT&quot; descriptor. For example:</p>

<pre>        (gdb) target remote /dev/ttyb
</pre>
<p>communicates with the server via serial line <i>/dev/ttyb</i>, and:</p>

<pre>        (gdb) target remote the-target:2345
</pre>
<p>communicates via a TCP connection to port 2345 on host `the-target', where you previously started up <b>gdbserver</b> with the same port number. Note that for TCP connections, you must start up <b>gdbserver</b> prior to using the `target remote' command, otherwise you may get an error that looks something like `Connection refused'.</p>
<p><b>gdbserver</b> can also debug multiple inferiors at once, described in the GDB manual in node &quot;Inferiors Connections and Programs&quot; -- shell command &quot;info -f gdb -n 'Inferiors Connections and Programs'&quot;. In such case use the &quot;extended-remote&quot; GDB command variant:</p>

<pre>        (gdb) target extended-remote the-target:2345
</pre>
<p>The <b>gdbserver</b> option <b>--multi</b> may or may not be used in such case.</p> <h2>OPTIONS</h2>
<p>There are three different modes for invoking <b>gdbserver</b>:</p>
<ul> <li>Debug a specific program specified by its program name:  <pre>        gdbserver &lt;comm&gt; &lt;prog&gt; [&lt;args&gt;...]
    </pre> <p>The <i>comm</i> parameter specifies how should the server communicate with GDB; it is either a device name (to use a serial line), a TCP port number (&quot;:1234&quot;), or &quot;-&quot; or &quot;stdio&quot; to use stdin/stdout of &quot;gdbserver&quot;. Specify the name of the program to debug in <i>prog</i>. Any remaining arguments will be passed to the program verbatim. When the program exits, GDB will close the connection, and &quot;gdbserver&quot; will exit.</p> </li> <li>Debug a specific program by specifying the process ID of a running program:  <pre>        gdbserver --attach &lt;comm&gt; &lt;pid&gt;
    </pre> <p>The <i>comm</i> parameter is as described above. Supply the process ID of a running program in <i>pid</i>; GDB will do everything else. Like with the previous mode, when the process <i>pid</i> exits, GDB will close the connection, and &quot;gdbserver&quot; will exit.</p> </li> <li>Multi-process mode -- debug more than one program/process:  <pre>        gdbserver --multi &lt;comm&gt;
    </pre> <p>In this mode, GDB can instruct <b>gdbserver</b> which command(s) to run. Unlike the other 2 modes, GDB will not close the connection when a process being debugged exits, so you can debug several processes in the same session.</p> </li>
</ul>
<p>In each of the modes you may specify these options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>List all options, with brief explanations.</dd> 
<dt><b>--version</b></dt> 
<dd>This option causes <b>gdbserver</b> to print its version number and exit.</dd> 
<dt><b>--attach</b></dt> 
<dd><b>gdbserver</b> will attach to a running program. The syntax is:  <pre>        target&gt; gdbserver --attach &lt;comm&gt; &lt;pid&gt;
    </pre> <p><i>pid</i> is the process ID of a currently running process. It isn't necessary to point <b>gdbserver</b> at a binary for the running process.</p> </dd> 
<dt><b>--multi</b></dt> 
<dd>To start &quot;gdbserver&quot; without supplying an initial command to run or process ID to attach, use this command line option. Then you can connect using &quot;target extended-remote&quot; and start the program you want to debug. The syntax is:  <pre>        target&gt; gdbserver --multi &lt;comm&gt;
    </pre> </dd> 
<dt><b>--debug</b>[<b>=option1,option2,...</b>]</dt> 
<dd>Instruct &quot;gdbserver&quot; to display extra status information about the debugging process. This option is intended for &quot;gdbserver&quot; development and for bug reports to the developers. <p>Each <i>option</i> is the name of a component for which debugging should be enabled. The list of possible options is <b>all</b>, <b>threads</b>, <b>event-loop</b>, <b>remote</b>. The special option <b>all</b> enables all components. The option list is processed left to right, and an option can be prefixed with the &quot;-&quot; character to disable output for that component, so you could write:</p>  <pre>        target&gt; gdbserver --debug=all,-event-loop
    </pre> <p>to turn on debug output for all components except <b>event-loop</b>. If no options are passed to <b>--debug</b> then this is treated as equivalent to <b>--debug=threads</b>. This could change in future releases of &quot;gdbserver&quot;.</p> </dd> 
<dt><b>--debug-file=</b><i>filename</i></dt> 
<dd>Instruct &quot;gdbserver&quot; to send any debug output to the given <i>filename</i>. This option is intended for &quot;gdbserver&quot; development and for bug reports to the developers.</dd> 
<dt><b>--debug-format=option1</b>[<b>,option2,...</b>]</dt> 
<dd>Instruct &quot;gdbserver&quot; to include extra information in each line of debugging output.</dd> 
<dt><b>--wrapper</b></dt> 
<dd>Specify a wrapper to launch programs for debugging. The option should be followed by the name of the wrapper, then any command-line arguments to pass to the wrapper, then &quot;--&quot; indicating the end of the wrapper arguments.</dd> 
<dt><b>--once</b></dt> 
<dd>By default, <b>gdbserver</b> keeps the listening TCP port open, so that additional connections are possible. However, if you start &quot;gdbserver&quot; with the <b>--once</b> option, it will stop listening for any further connection attempts after connecting to the first GDB session.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>The full documentation for GDB is maintained as a Texinfo manual. If the &quot;info&quot; and &quot;gdb&quot; programs and GDB's Texinfo documentation are properly installed at your site, the command</p>

<pre>        info gdb
</pre>
<p>should give you access to the complete manual.</p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, Richard M. Stallman and Roland H. Pesch, July 1991.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1988-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Free Software&quot; and &quot;Free Software Needs Free Documentation&quot;, with the Front-Cover Texts being &quot;A GNU Manual,&quot; and with the Back-Cover Texts as in (a) below.</p>
<p>(a) The FSF's Back-Cover Text is: &quot;You are free to copy and modify this GNU Manual. Buying copies from GNU Press supports the FSF in developing GNU and promoting software freedom.&quot;</p>

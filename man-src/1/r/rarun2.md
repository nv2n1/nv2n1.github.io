---
title: "rarun2(1)"
name: "rarun2"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rarun2/"
description: "rarun2 – radare2 utility to run programs in exotic environments"
---

<p><code>rarun2</code> – radare2 utility to run programs in exotic environments</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rarun2</code></td> <td>[<code>-vt</code>] [<var>directives ...</var>] [<var>script.rr2</var>] [Fl- <var>program</var> <var>args ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>A launcher for executing programs with custom environments, arguments, permissions, working directories, and redirected file descriptors.</p>
<p>Supports inline directive arguments, script files, or program specifications after the '--' separator.</p>
<p>Ideal for simplifying complex command lines, preparing specialized environments, and automating testing or exploitation scenarios.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-v</code></dt> 
<dd>Show version</dd> 
<dt><code>-t</code></dt> 
<dd>Show terminal name</dd> 
<dt><code>--</code></dt> 
<dd>Use remaining arguments as program and program arguments</dd>
</dl> <h2>DIRECTIVES</h2>
<p>The rr2 (rarun2) configuration file accepts the following directives, described as key=value entries and comments defined as lines starting with '#'.</p>
<dl> 
<dt><var>program=</var></dt> 
<dd>Path to program to be executed</dd> 
<dt><var>arg0=..argN=</var></dt> 
<dd>Set values for arguments passed to the program</dd> 
<dt><var>aslr=</var></dt> 
<dd>Enable or disable ASLR (yes|no)</dd> 
<dt><var>bits=</var></dt> 
<dd>Set 32 or 64 bit (if the architecture supports it)</dd> 
<dt><var>chdir=</var></dt> 
<dd>Change directory before executing the program</dd> 
<dt><var>chroot=</var></dt> 
<dd>Run the program in chroot (requires some previous setup)</dd> 
<dt><var>clearenv=</var></dt> 
<dd>Unset the whole environment (true|false)</dd> 
<dt><var>connect=</var></dt> 
<dd>Connect stdin/stdout/stderr to a socket (host:port)</dd> 
<dt><var>core=</var></dt> 
<dd>Set no limit to the core file size (true|false)</dd> 
<dt><var>daemon=</var></dt> 
<dd>Run in background, detached from terminal (default: false)</dd> 
<dt><var>envfile=</var></dt> 
<dd>Set a file with lines like 'var=value' to be used as env</dd> 
<dt><var>execve=</var></dt> 
<dd>Use execve instead of posix_spawn (osx tricks)</dd> 
<dt><var>fork=</var></dt> 
<dd>Allow spawning different process for each connection with 'listen'</dd> 
<dt><var>input=</var></dt> 
<dd>Set string to be passed to the program via stdin</dd> 
<dt><var>libpath=</var></dt> 
<dd>Override path where the dynamic loader looks for shared libraries</dd> 
<dt><var>listen=</var></dt> 
<dd>Bind stdin/stdout/stderr to a listening socket (port)</dd> 
<dt><var>maxfd=</var></dt> 
<dd>Set the maximum number of file descriptors</dd> 
<dt><var>maxproc=</var></dt> 
<dd>Set the maximum number of processes</dd> 
<dt><var>maxstack=</var></dt> 
<dd>Set the maximum size for the stack</dd> 
<dt><var>nice=</var></dt> 
<dd>Set the niceness level of the process</dd> 
<dt><var>pid=</var></dt> 
<dd>Set process pid</dd> 
<dt><var>pidfile=</var></dt> 
<dd>Write pid to a file</dd> 
<dt><var>preload=</var></dt> 
<dd>Preload a library (not supported on Windows, only linux,osx,bsd)</dd> 
<dt><var>pty=</var></dt> 
<dd>Use a pty for connection over socket (true|false)</dd> 
<dt><var>r2preload=</var></dt> 
<dd>Preload with libr2, kill -USR1 for r2 shell, -USR2 for webserver</dd> 
<dt><var>r2preweb=</var></dt> 
<dd>Run webserver in a thread at start with r2preload</dd> 
<dt><var>runlib=</var></dt> 
<dd>Path to the library to be executed</dd> 
<dt><var>runlib.fcn=</var></dt> 
<dd>Function name to call from runlib library</dd> 
<dt><var>setegid=</var></dt> 
<dd>Set effective process group id</dd> 
<dt><var>seteuid=</var></dt> 
<dd>Set effective process uid</dd> 
<dt><var>setenv=</var></dt> 
<dd>Set value for given environment variable (NAME=VALUE)</dd> 
<dt><var>setgid=</var></dt> 
<dd>Set process group id</dd> 
<dt><var>setuid=</var></dt> 
<dd>Set process uid</dd> 
<dt><var>sleep=</var></dt> 
<dd>Sleep for the given amount of seconds before execution</dd> 
<dt><var>stderrout=</var></dt> 
<dd>Redirect stderr file descriptor to stdout (true|false)</dd> 
<dt><var>stdio=</var></dt> 
<dd>Select file or terminal for stdout/stderr/stdin</dd> 
<dt><var>stdin=</var></dt> 
<dd>Select file to read data from stdin</dd> 
<dt><var>stdout=</var></dt> 
<dd>Select file to replace stdout file descriptor</dd> 
<dt><var>stderr=</var></dt> 
<dd>Select file to replace stderr file descriptor</dd> 
<dt><var>system=</var></dt> 
<dd>Execute the given command</dd> 
<dt><var>timeout=</var></dt> 
<dd>Set a timeout in seconds</dd> 
<dt><var>timeoutsig=</var></dt> 
<dd>Signal to use when killing child on timeout (SIGTERM)</dd> 
<dt><var>times=</var></dt> 
<dd>Print runtime in milliseconds to stderr (true|false)</dd> 
<dt><var>unsetenv=</var></dt> 
<dd>Unset one environment variable</dd>
</dl> <h2>VALUE PREFIXES</h2>
<p>Every value in this configuration file can contain a special prefix:</p>
<dl> 
<dt><var>@filename</var></dt> 
<dd>Slurp contents of file and put them inside the key</dd> 
<dt><var>text</var></dt> 
<dd>Escape characters useful for hex chars</dd> 
<dt><var>'string'</var></dt> 
<dd>Escape characters useful for hex chars</dd> 
<dt><var>!cmd</var></dt> 
<dd>Run command to store the output in the variable</dd> 
<dt><var>:102030</var></dt> 
<dd>Parse hexpair string and store it in the variable</dd> 
<dt><var>:!cmd</var></dt> 
<dd>Parse hexpair string from output of command and store it in the variable</dd> 
<dt><var>%1234</var></dt> 
<dd>Parses the input string and returns it as integer</dd> 
<dt><var>@300@ABCD</var></dt> 
<dd>300 characters filled with ABCD pattern</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>RARUN2_ARGS</code></dt> 
<dd>Useful to run &quot;rarun2&quot; but parse arguments from environment var</dd>
</dl> <h2>EXAMPLES</h2>
<p>Sample rarun2 script:</p>
<p> <br/> $ cat foo.rr2 <br/> #!/usr/bin/rarun2 <br/> program=./pp400 <br/> arg0=10 <br/> stdin=foo.txt <br/> chdir=/tmp <br/> clearenv=true <br/> setenv=EGG=eggsy <br/> setenv=NOFUN=nogames <br/> unsetenv=NOFUN <br/> # EGG will be the only env variable <br/> #chroot=. <br/> $ ./foo.rr2</p>
<p>Connecting a program to a socket:</p>
<p> <br/> $ nc -l 9999 <br/> $ rarun2 program=/bin/ls connect=localhost:9999</p>
<p>Debugging a program redirecting IO to another terminal:</p>
<p> <br/> ## open a new terminal and type 'tty' to get <br/> $ tty ; clear ; sleep 999999 <br/> /dev/ttyS010 <br/> ## in another terminal run r2 <br/> $ r2 -r foo.rr2 -d ls <br/> $ cat foo.rr2 <br/> #!/usr/bin/rarun2 <br/> stdio=/dev/ttys010 <br/> ## Or you can use -R to set a key=value <br/> r2 -R stdio=/dev/ttys010 -d ls</p>
<p>You can also use the -- flag to specify program and arguments:</p>
<p> <br/> $ rarun2 timeout=2 -- sleep 4</p>
<p>Run a library function:</p>
<p> <br/> $ rarun2 runlib=/lib/libc-2.25.so runlib.fcn=system arg1=&quot;ls /&quot;</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;</p>

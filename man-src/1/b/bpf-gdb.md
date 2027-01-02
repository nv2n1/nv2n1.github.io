---
title: "bpf-gdb(1)"
name: "bpf-gdb"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bpf-gdb/"
description: "gdb – The GNU Debugger"
---

<p>gdb – The GNU Debugger</p> <h2>SYNOPSIS</h2>
<pre><code>gdb [OPTIONS] [prog|prog procID|prog core]</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of a debugger such as GDB is to allow you to see what is going on &quot;inside&quot; another program while it executes -- or what another program was doing at the moment it crashed.</p>
<p>GDB can do four main kinds of things (plus other things in support of these) to help you catch bugs in the act:</p>
<ul> <li>Start your program, specifying anything that might affect its behavior.</li> <li>Make your program stop on specified conditions.</li> <li>Examine what has happened, when your program has stopped.</li> <li>Change things in your program, so you can experiment with correcting the effects of one bug and go on to learn about another.</li>
</ul>
<p>You can use GDB to debug programs written in C, C++, Fortran and Modula-2.</p>
<p>GDB is invoked with the shell command &quot;gdb&quot;. Once started, it reads commands from the terminal until you tell it to exit with the GDB command &quot;quit&quot; or &quot;exit&quot;. You can get online help from GDB itself by using the command &quot;help&quot;.</p>
<p>You can run &quot;gdb&quot; with no arguments or options; but the most usual way to start GDB is with one argument or two, specifying an executable program as the argument:</p>

<pre>        gdb program
</pre>
<p>You can also start with both an executable program and a core file specified:</p>

<pre>        gdb program core
</pre>
<p>You can, instead, specify a process ID as a second argument or use option &quot;-p&quot;, if you want to debug a running process:</p>

<pre>        gdb program 1234
        gdb -p 1234
</pre>
<p>would attach GDB to process 1234. With option <b>-p</b> you can omit the <i>program</i> filename.</p>
<p>Here are some of the most frequently needed GDB commands:</p>
<dl> 
<dt><b>break [</b><i>file</i><b>:][</b><i>function</i><b>|</b><i>line</i><b>]</b></dt> 
<dd>Set a breakpoint at <i>function</i> or <i>line</i> (in <i>file</i>).</dd> 
<dt><b>run [</b><i>arglist</i><b>]</b></dt> 
<dd>Start your program (with <i>arglist</i>, if specified).</dd> 
<dt><b>bt</b></dt> 
<dd>Backtrace: display the program stack.</dd> 
<dt><b>print</b> <i>expr</i></dt> 
<dd>Display the value of an expression.</dd> 
<dt><b>c</b></dt> 
<dd>Continue running your program (after stopping, e.g. at a breakpoint).</dd> 
<dt><b>next</b></dt> 
<dd>Execute next program line (after stopping); step <i>over</i> any function calls in the line.</dd> 
<dt><b>edit [</b><i>file</i><b>:]</b><i>function</i></dt> 
<dd>look at the program line where it is presently stopped.</dd> 
<dt><b>list [</b><i>file</i><b>:]</b><i>function</i></dt> 
<dd>type the text of the program in the vicinity of where it is presently stopped.</dd> 
<dt><b>step</b></dt> 
<dd>Execute next program line (after stopping); step <i>into</i> any function calls in the line.</dd> 
<dt><b>help [</b><i>name</i><b>]</b></dt> 
<dd>Show information about GDB command <i>name</i>, or general information about using GDB.</dd> 
<dt><b>quit</b></dt> 
 
<dt><b>exit</b></dt> 
<dd>Exit from GDB.</dd>
</dl>
<p>For full details on GDB, see <i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, by Richard M. Stallman and Roland H. Pesch. The same text is available online as the &quot;gdb&quot; entry in the &quot;info&quot; program.</p> <h2>OPTIONS</h2>
<p>Any arguments other than options specify an executable file and core file (or process ID); that is, the first argument encountered with no associated option flag is equivalent to a <b>--se</b> option, and the second, if any, is equivalent to a <b>-c</b> option if it's the name of a file. Many options have both long and abbreviated forms; both are shown here. The long forms are also recognized if you truncate them, so long as enough of the option is present to be unambiguous.</p>
<p>The abbreviated forms are shown here with <b>-</b> and long forms are shown with <b>--</b> to reflect how they are shown in <b>--help</b>. However, GDB recognizes all of the following conventions for most options:</p>
<dl> 
<dt>&quot;--option=<i>value</i>&quot;</dt> 
 
<dt>&quot;--option <i>value</i>&quot;</dt> 
 
<dt>&quot;-option=<i>value</i>&quot;</dt> 
 
<dt>&quot;-option <i>value</i>&quot;</dt> 
 
<dt>&quot;--o=<i>value</i>&quot;</dt> 
 
<dt>&quot;--o <i>value</i>&quot;</dt> 
 
<dt>&quot;-o=<i>value</i>&quot;</dt> 
 
<dt>&quot;-o <i>value</i>&quot;</dt> 

</dl>
<p>All the options and command line arguments you give are processed in sequential order. The order makes a difference when the <b>-x</b> option is used.</p>
<dl> 
<dt><b>--help</b></dt> 
 
<dt><b>-h</b></dt> 
<dd>List all options, with brief explanations.</dd> 
<dt><b>--symbols=</b><i>file</i></dt> 
 
<dt><b>-s</b> <i>file</i></dt> 
<dd>Read symbol table from <i>file</i>.</dd> 
<dt><b>--write</b></dt> 
<dd>Enable writing into executable and core files.</dd> 
<dt><b>--exec=</b><i>file</i></dt> 
 
<dt><b>-e</b> <i>file</i></dt> 
<dd>Use <i>file</i> as the executable file to execute when appropriate, and for examining pure data in conjunction with a core dump.</dd> 
<dt><b>--se=</b><i>file</i></dt> 
<dd>Read symbol table from <i>file</i> and use it as the executable file.</dd> 
<dt><b>--core=</b><i>file</i></dt> 
 
<dt><b>-c</b> <i>file</i></dt> 
<dd>Use <i>file</i> as a core dump to examine.</dd> 
<dt><b>--command=</b><i>file</i></dt> 
 
<dt><b>-x</b> <i>file</i></dt> 
<dd>Execute GDB commands from <i>file</i>.</dd> 
<dt><b>--eval-command=</b><i>command</i></dt> 
 
<dt><b>-ex</b> <i>command</i></dt> 
<dd>Execute given GDB <i>command</i>.</dd> 
<dt><b>--init-eval-command=</b><i>command</i></dt> 
 
<dt><b>-iex</b></dt> 
<dd>Execute GDB <i>command</i> before loading the inferior.</dd> 
<dt><b>--directory=</b><i>directory</i></dt> 
 
<dt><b>-d</b> <i>directory</i></dt> 
<dd>Add <i>directory</i> to the path to search for source files.</dd> 
<dt><b>--nh</b></dt> 
<dd>Do not execute commands from <i>~/.config/gdb/gdbinit</i>, <i>~/.gdbinit</i>, <i>~/.config/gdb/gdbearlyinit</i>, or <i>~/.gdbearlyinit</i></dd> 
<dt><b>--nx</b></dt> 
 
<dt><b>-n</b></dt> 
<dd>Do not execute commands from any <i>.gdbinit</i> or <i>.gdbearlyinit</i> initialization files.</dd> 
<dt><b>--quiet</b></dt> 
 
<dt><b>--silent</b></dt> 
 
<dt><b>-q</b></dt> 
<dd>&quot;Quiet&quot;. Do not print the introductory and copyright messages. These messages are also suppressed in batch mode.</dd> 
<dt><b>--batch</b></dt> 
<dd>Run in batch mode. Exit with status 0 after processing all the command files specified with <b>-x</b> (and <i>.gdbinit</i>, if not inhibited). Exit with nonzero status if an error occurs in executing the GDB commands in the command files. <p>Batch mode may be useful for running GDB as a filter, for example to download and run a program on another computer; in order to make this more useful, the message</p>  <pre>        Program exited normally.
    </pre> <p>(which is ordinarily issued whenever a program running under GDB control terminates) is not issued when running in batch mode.</p> </dd> 
<dt><b>--batch-silent</b></dt> 
<dd>Run in batch mode, just like <b>--batch</b>, but totally silent. All GDB output is suppressed (stderr is unaffected). This is much quieter than <b>--silent</b> and would be useless for an interactive session. <p>This is particularly useful when using targets that give <b>Loading section</b> messages, for example.</p> <p>Note that targets that give their output via GDB, as opposed to writing directly to &quot;stdout&quot;, will also be made silent.</p> </dd> 
<dt><b>--args</b> <i>prog</i> <b>[</b><i>arglist</i><b>]</b></dt> 
<dd>Change interpretation of command line so that arguments following this option are passed as arguments to the inferior. As an example, take the following command:  <pre>        gdb ./a.out -q
    </pre> <p>It would start GDB with <b>-q</b>, not printing the introductory message. On the other hand, using:</p>  <pre>        gdb --args ./a.out -q
    </pre> <p>starts GDB with the introductory message, and passes the option to the inferior.</p> </dd> 
<dt><b>--pid=</b><i>pid</i></dt> 
<dd>Attach GDB to an already running program, with the PID <i>pid</i>.</dd> 
<dt><b>--tui</b></dt> 
<dd>Open the terminal user interface.</dd> 
<dt><b>--readnow</b></dt> 
<dd>Read all symbols from the given symfile on the first access.</dd> 
<dt><b>--readnever</b></dt> 
<dd>Do not read symbol files.</dd> 
<dt><b>--return-child-result</b></dt> 
<dd>GDB's exit code will be the same as the child's exit code.</dd> 
<dt><b>--configuration</b></dt> 
<dd>Print details about GDB configuration and then exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and then exit.</dd> 
<dt><b>--cd=</b><i>directory</i></dt> 
<dd>Run GDB using <i>directory</i> as its working directory, instead of the current directory.</dd> 
<dt><b>--data-directory=</b><i>directory</i></dt> 
 
<dt><b>-D</b></dt> 
<dd>Run GDB using <i>directory</i> as its data directory. The data directory is where GDB searches for its auxiliary files.</dd> 
<dt><b>--fullname</b></dt> 
 
<dt><b>-f</b></dt> 
<dd>Emacs sets this option when it runs GDB as a subprocess. It tells GDB to output the full file name and line number in a standard, recognizable fashion each time a stack frame is displayed (which includes each time the program stops). This recognizable format looks like two <b>\032</b> characters, followed by the file name, line number and character position separated by colons, and a newline. The Emacs-to-GDB interface program uses the two <b>\032</b> characters as a signal to display the source code for the frame.</dd> 
<dt><b>-b</b> <i>baudrate</i></dt> 
<dd>Set the line speed (baud rate or bits per second) of any serial interface used by GDB for remote debugging.</dd> 
<dt><b>-l</b> <i>timeout</i></dt> 
<dd>Set timeout, in seconds, for remote debugging.</dd> 
<dt><b>--tty=</b><i>device</i></dt> 
<dd>Run using <i>device</i> for your program's standard input and output.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>The full documentation for GDB is maintained as a Texinfo manual. If the &quot;info&quot; and &quot;gdb&quot; programs and GDB's Texinfo documentation are properly installed at your site, the command</p>

<pre>        info gdb
</pre>
<p>should give you access to the complete manual.</p>
<p><i>Using GDB: A Guide to the GNU Source-Level Debugger</i>, Richard M. Stallman and Roland H. Pesch, July 1991.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1988-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;Free Software&quot; and &quot;Free Software Needs Free Documentation&quot;, with the Front-Cover Texts being &quot;A GNU Manual,&quot; and with the Back-Cover Texts as in (a) below.</p>
<p>(a) The FSF's Back-Cover Text is: &quot;You are free to copy and modify this GNU Manual. Buying copies from GNU Press supports the FSF in developing GNU and promoting software freedom.&quot;</p>

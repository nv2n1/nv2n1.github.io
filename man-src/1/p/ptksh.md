---

title: "ptksh(1)"
name: "ptksh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ptksh/"
description: "ptksh – Perl/Tk script to provide a graphical user interface for testing Perl/Tk commands and scripts."
---

<p>ptksh – Perl/Tk script to provide a graphical user interface for testing Perl/Tk commands and scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>  % ptksh  ?scriptfile?
  ... version information ...
  ptksh&gt; $b=$mw-&gt;Button(-text=&gt;'Hi',-command=&gt;sub{print 'Hi'})
  ptksh&gt; $b-&gt;pack
  ptksh&gt; o $b
  ... list of options ...
  ptksh&gt; help
  ... help information ...
  ptksh&gt; exit
  %</code></pre><h2>DESCRIPTION</h2>
<p>ptksh is a perl/Tk shell to enter perl commands interactively. When one starts ptksh a MainWindow is automatically created, along with a ptksh command window. One can access the main window by typing commands using the variable $mw at the 'ptksh&gt; ' prompt of the command window.</p>
<p>ptksh supports command line editing and history. Just type &quot;&lt;Up&gt;&quot; at the command prompt to see a history list. The last 50 commands entered are saved, then reloaded into history list the next time you start ptksh.</p>
<p>ptksh supports some convenient commands for inspecting Tk widgets. See below.</p>
<p>To exit ptksh use: &quot;exit&quot;.</p>
<p>ptksh is <b>*not*</b> a full symbolic debugger. To debug perl/Tk programs at a low level use the more powerful perl debugger. (Just enter ``O tk'' on debuggers command line to start the Tk eventloop.)</p> <h2>FEATURES</h2> <h3>History</h3>
<p>Press &lt;Up&gt; (the Up Arrow) in the perlwish window to obtain a gui-based history list. Press &lt;Enter&gt; on any history line to enter it into the perlwish window. Then hit return. So, for example, repeat last command is &lt;Up&gt;&lt;Enter&gt;&lt;Enter&gt;. You can quit the history window with &lt;Escape&gt;. NOTE: history is only saved if exit is &quot;graceful&quot; (i.e. by the &quot;exit&quot; command from the console or by quitting all main windows--NOT by interrupt).</p> <h3>Debugging Support</h3>
<p>ptksh provides some convenience function to make browsing in perl/Tk widget easier:</p>
<dl> 
<dt><b>?</b>, or <b>h</b></dt> 
<dd>displays a short help summary.</dd> 
<dt><b>d</b>, or <b>x</b> ?<i>args</i>, ...?</dt> 
<dd>Dumps recursively arguments to stdout. (see Data::Dumper). You must have &lt;Data::Dumper&gt; installed to support this feature. <p><b>x</b> was introduced for perl debugger compatibility.</p> </dd> 
<dt><b>p</b> ?<i>arg</i>, ...?</dt> 
<dd>appends &quot;|\n&quot; to each of it's arguments and prints it. If value is <b>undef</b>, '(undef)' is printed to stdout.</dd> 
<dt><b>o</b> <i>$widget</i><i></i> ?<i>-option</i> ...?</dt> 
<dd>prints the option(s) of <i>$widget</i><i></i> one on each line. If no options are given all options of the widget are listed. See Tk::options for more details on the format and contents of the returned list.</dd> 
<dt><b>o</b> <i>$widget</i><i></i> <b>/</b><i>regexp</i><b>/</b></dt> 
<dd>Lists options of <i>$widget</i><i></i> matching the regular expression <i>regexp</i>.</dd> 
<dt><b>u</b> ?<i>class</i>?</dt> 
<dd>If no argument is given it lists the modules loaded by the commands you executed or since the last time you called &quot;u&quot;. <p>If argument is the empty string lists all modules that are loaded by ptksh.</p> <p>If argument is a string, ``text'' it tries to do a ``use Tk::Text;''.</p> </dd>
</dl> <h3>Packages</h3>
<p>Ptksh compiles into package Tk::ptksh. Your code is eval'ed into package main. The coolness of this is that your eval code should not interfere with ptksh itself.</p> <h3>Multiline Commands</h3>
<p>ptksh will accept multiline commands. Simply put a &quot;\&quot; character immediately before the newline, and ptksh will continue your command onto the next line.</p> <h3>Source File Support</h3>
<p>If you have a perl/Tk script that you want to do debugging on, try running the command</p>

<pre>  ptksh&gt; do 'myscript';
   -- or  (at shell command prompt) --
  % ptksh myscript
</pre>
<p>Then use the perl/Tk commands to try out different operations on your script.</p> <h2>ENVIRONMENT</h2>
<p>Looks for your .ptksh_history in the directory specified by the $HOME environment variable ($HOMEPATH on Win32 systems).</p> <h2>FILES</h2>
<dl> 
<dt><i>.ptksh_init</i></dt> 
<dd>If found in current directory it is read in an evaluated after the mainwindow <i>$mw</i><i></i> is created. <i>.ptksh_init</i> can contain any valid perl code.</dd> 
<dt><i>~/.ptksh_history</i></dt> 
<dd>Contains the last 50 lines entered in ptksh session(s).</dd>
</dl> <h2>PITFALLS</h2>
<p>It is best not to use &quot;my&quot; in the commands you type into ptksh. For example &quot;my $v&quot; will make $v local just to the command or commands entered until &lt;Return&gt; is pressed. For a related reason, there are no file-scopy &quot;my&quot; variables in the ptksh code itself (else the user might trounce on them by accident).</p> <h2>BUGS</h2>
<p><b>Tk::MainLoop</b> function interactively entered or sourced in a init or script file will block ptksh.</p> <h2>SEE ALSO</h2>
<p>Tk perldebug</p> <h2>VERSION</h2>
<p>VERSION 2.03</p> <h2>AUTHORS</h2>
<p>Mike Beller &lt;beller@penvision.com&gt;, Achim Bohnet &lt;ach@mpe.mpg.de&gt;</p>
<p>Copyright (c) 1996 - 1998 Achim Bohnet and Mike Beller. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "System::Command::Reaper(3)"
name: "system-command-reaper"
section: "3"
letter: "s"
url: "/docs/linux/man/3-system-command-reaper/"
description: "System::Command::Reaper – Reap processes started by System::Command"
---

<p>System::Command::Reaper – Reap processes started by System::Command</p> <h2>VERSION</h2>
<p>version 1.122</p> <h2>SYNOPSIS</h2>
<p>This class is used for internal purposes. Move along, nothing to see here.</p><h2>DESCRIPTION</h2>
<p>The System::Command objects delegate the reaping of child processes to System::Command::Reaper objects. This allows a user to create a System::Command and discard it after having obtained one or more references to its handles connected to the child process.</p>
<p>The typical use case looks like this:</p>

<pre>    my $fh = System::Command-&gt;new( @cmd )-&gt;stdout();
</pre>
<p>The child process is reaped either through a direct call to &quot;close()&quot; or when the command object and all its handles have been destroyed, thus avoiding zombies (which would be reaped by the system at the end of the main program).</p>
<p>This is possible thanks to the following reference graph:</p>

<pre>        System::Command
         |   |   |  ^|
         v   v   v  !|
        in out err  !|
        ^|  ^|  ^|  !|
        !v  !v  !v  !v
    System::Command::Reaper
</pre>
<p>Legend: <br/> | normal ref <br/> ! weak ref</p>
<p>The System::Command::Reaper object acts as a sentinel, that takes care of reaping the child process when the original System::Command and its filehandles have been destroyed (or when System::Command &quot;close()&quot; method is being called).</p> <h2>METHODS</h2>
<p>System::Command::Reaper supports the following methods:</p> <h3>new</h3>
<pre>    my $reaper = System::Command::Reaper-&gt;new( $cmd, \%extra );
</pre>
<p>Create a new System::Command::Reaper object attached to the System::Command object passed as a parameter.</p>
<p>An optional hash reference can be used to pass extra attributes to the object.</p> <h3>close</h3>
<pre>    $reaper-&gt;close();
</pre>
<p>Close all the opened filehandles of the main System::Command object, reaps the child process, and updates the main object with the status information of the child process.</p>
<p>&quot;DESTROY&quot; calls &quot;close()&quot; when the sentinel is being destroyed.</p> <h3>is_terminated</h3>
<pre>    if ( $reaper-&gt;is_terminated ) {...}
</pre>
<p>Returns a true value if the underlying process was terminated.</p>
<p>If the process was indeed terminated, collects exit status, etc.</p> <h3>Accessors</h3>
<p>The attributes of a System::Command::Reaper object are also accessible through a number of accessors.</p>
<p>The object returned by &quot;new()&quot; will have the following attributes defined (as copied from the System::Command object that created the reaper):</p>
<dl> 
<dt>pid</dt> 
<dd>The PID of the underlying command.</dd> 
<dt>stdin</dt> 
<dd>A filehandle opened in write mode to the child process' standard input.</dd> 
<dt>stdout</dt> 
<dd>A filehandle opened in read mode to the child process' standard output.</dd> 
<dt>stderr</dt> 
<dd>A filehandle opened in read mode to the child process' standard error output.</dd>
</dl>
<p>After the call to &quot;close()&quot; or after &quot;is_terminated()&quot; returns true, the following attributes will be defined:</p>
<dl> 
<dt>exit</dt> 
<dd>The exit status of the underlying command.</dd> 
<dt>core</dt> 
<dd>A boolean value indicating if the command dumped core.</dd> 
<dt>signal</dt> 
<dd>The signal, if any, that killed the command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This scheme owes a lot to Vincent Pit who on #perlfr provided the general idea (use a proxy to delay object destruction and child process reaping) with code examples, which I then adapted to my needs.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2016 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

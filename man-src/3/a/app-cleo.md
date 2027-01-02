---
title: "App::Cleo(3)"
name: "app-cleo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cleo/"
description: "App::Cleo – Play back shell commands for live demonstrations"
---

<p>App::Cleo – Play back shell commands for live demonstrations</p> <h2>SYNOPSIS</h2>
<pre><code>  use App::Cleo
  my $cleo = App::Cleo-&gt;new(%options);
  $cleo-&gt;run($commands);</code></pre><h2>DESCRIPTION</h2>
<p>App::Cleo is the back-end for the cleo utility. Please see the cleo documentation for details on how to use this.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor accepts arguments as key-value pairs. The following keys are supported:</p>
<dl> 
<dt>delay</dt> 
<dd>Number of milliseconds to wait before displaying each character of the command. The default is &quot;25_000&quot;.</dd> 
<dt>prompt</dt> 
<dd>String to use for the artificial prompt. The token %d will be substituted with the number of the current command. The default is &quot;(%d)$&quot;.</dd> 
<dt>shell</dt> 
<dd>Path to the shell command that will be used to run the commands. Defaults to either the &quot;SHELL&quot; environment variable or &quot;/bin/bash&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>run( $commands )</dt> 
<dd>Starts playback of commands. If the argument is a string, it will be treated as a file name and commands will be read from the file. If the argument is a scalar reference, it will be treated as a string of commands separated by newlines. If the argument is an array reference, then each element of the array will be treated as a command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;thaljef@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014, Imaginative Software Systems</p>

---
title: "Reply::App(3)"
name: "reply-app"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reply-app/"
description: "Reply::App – command line app runner for Reply"
---

<p>Reply::App – command line app runner for Reply</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  use Reply::App;
  exit(Reply::App-&gt;new-&gt;run(@ARGV));</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates the various bits of functionality related to running Reply as a command line application.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Returns a new Reply::App instance. Takes no arguments.</p> <h3>run(@argv)</h3>
<p>Parses the argument list given (typically from @ARGV), along with the user's configuration file, and attempts to start a Reply shell. A default configuration file will be generated for the user if none exists.</p> <h3>generate_default_config($file)</h3>
<p>Generates default configuration file as per specified destination.</p> <h3>usage($exitcode)</h3>
<p>Prints usage information to the screen. If $exitcode is 0, it will be printed to &quot;STDOUT&quot;, otherwise it will be printed to &quot;STDERR&quot;.</p> <h3>version($exitcode)</h3>
<p>Prints version information to the screen. If $exitcode is 0, it will be printed to &quot;STDOUT&quot;, otherwise it will be printed to &quot;STDERR&quot;.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>

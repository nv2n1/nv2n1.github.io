---
title: "reply(1)"
name: "reply"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reply/"
description: "reply – read, eval, print, loop, yay!"
---

<p>reply – read, eval, print, loop, yay!</p> <h2>VERSION</h2>
<p>version 0.42</p> <h2>SYNOPSIS</h2>
<pre><code>  reply [-lb] [-I dir] [-M mod] [--version] [--help] [--cfg file]</code></pre><h2>DESCRIPTION</h2>
<p>This script runs the Reply shell. It looks for a configuration file in &quot;.replyrc&quot; in your home directory, and will generate a basic configuration for you if that file does not exist.</p>
<p>See the Reply documentation for more information about using and configuring this program.</p> <h2>OPTIONS</h2>
<p>reply takes these command line options:</p>
<dl> 
<dt>-I lib</dt> 
<dd>Adds the given directory to @INC.</dd> 
<dt>-l</dt> 
<dd>Equivalent to &quot;-I lib&quot;.</dd> 
<dt>-b</dt> 
<dd>Equivalent to &quot;-I blib/lib -I blib/arch&quot;.</dd> 
<dt>-M Carp::Always</dt> 
<dd>Loads the specified module before starting the repl. It is loaded within the repl, so things like exporting work properly.</dd> 
<dt>--cfg ~/.replyrc</dt> 
<dd>Specifies a different configuration file to use. &quot;~/.replyrc&quot; is the default.</dd> 
<dt>--version</dt> 
<dd>Displays the program version.</dd> 
<dt>--help</dt> 
<dd>Displays usage information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2016 by Jesse Luehrs.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>

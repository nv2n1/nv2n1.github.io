---
title: "IO(3)"
name: "io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io/"
description: "IO – load various IO modules"
---

<p>IO – load various IO modules</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO qw(Handle File); # loads IO modules, here IO::Handle, IO::File
   use IO;                 # DEPRECATED</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO&quot; provides a simple mechanism to load several of the IO modules in one go. The IO modules belonging to the core are:</p>

<pre>      IO::Handle
      IO::Seekable
      IO::File
      IO::Pipe
      IO::Socket
      IO::Dir
      IO::Select
      IO::Poll
</pre>
<p>Some other IO modules don't belong to the perl core but can be loaded as well if they have been installed from CPAN. You can discover which ones exist with this query: &lt;https://metacpan.org/search?q=IO%3A%3A&gt;.</p>
<p>For more information on any of these modules, please see its respective documentation.</p> <h2>DEPRECATED</h2>
<pre>    use IO;                # loads all the modules listed below
</pre>
<p>The loaded modules are IO::Handle, IO::Seekable, IO::File, IO::Pipe, IO::Socket, IO::Dir. You should instead explicitly import the IO modules you want.</p>

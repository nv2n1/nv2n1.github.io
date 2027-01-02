---
title: "Log::Dispatch::File::Locked(3)"
name: "log-dispatch-file-locked"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-file-locked/"
description: "Log::Dispatch::File::Locked – Subclass of Log::Dispatch::File to facilitate locking"
---

<p>Log::Dispatch::File::Locked – Subclass of Log::Dispatch::File to facilitate locking</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'File::Locked',
              min_level =&gt; 'info',
              filename  =&gt; 'Somefile.log',
              mode      =&gt; '&gt;&gt;',
              newline   =&gt; 1
          ]
      ],
  );
  $log-&gt;emerg("I've fallen and I can't get up");</code></pre><h2>DESCRIPTION</h2>
<p>This module acts exactly like Log::Dispatch::File except that it obtains an exclusive lock on the file while opening it.</p>
<p>Note that if you are using this output because you want to write to a file from multiple processes, you should open the file with the append &quot;mode&quot; (&quot;&gt;&gt;&quot;), or else it's quite likely that one process will overwrite another.</p> <h2>SEE ALSO</h2>
<p>&quot;flock&quot; in perlfunc</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

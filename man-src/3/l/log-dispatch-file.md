---
title: "Log::Dispatch::File(3)"
name: "log-dispatch-file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-file/"
description: "Log::Dispatch::File – Object for logging to files"
---

<p>Log::Dispatch::File – Object for logging to files</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'File',
              min_level =&gt; 'info',
              filename  =&gt; 'Somefile.log',
              mode      =&gt; '&gt;&gt;',
              newline   =&gt; 1
          ]
      ],
  );
  $log-&gt;emerg("I've fallen and I can't get up");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple object for logging to files under the Log::Dispatch::* system.</p>
<p>Note that a newline will <i>not</i> be added automatically at the end of a message by default. To do that, pass &quot;newline =&gt; 1&quot;.</p>
<p><b>NOTE:</b> If you are writing to a single log file from multiple processes, the log output may become interleaved and garbled. Use the Log::Dispatch::File::Locked output instead, which allows multiple processes to safely share a single file.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the standard parameters documented in Log::Dispatch::Output:</p>
<ul> <li>filename ($) <p>The filename to be opened for writing.</p> </li> <li>mode ($) <p>The mode the file should be opened with. Valid options are 'write', '&gt;', 'append', '&gt;&gt;', or the relevant constants from Fcntl. The default is 'write'.</p> </li> <li>binmode ($) <p>A layer name to be passed to binmode, like &quot;:encoding(UTF-8)&quot; or &quot;:raw&quot;.</p> </li> <li>close_after_write ($) <p>Whether or not the file should be closed after each write. This defaults to false.</p> <p>If this is true, then the mode will always be append, so that the file is not re-written for each new message.</p> </li> <li>lazy_open ($) <p>Whether or not the file should be opened only on first write. This defaults to false.</p> </li> <li>autoflush ($) <p>Whether or not the file should be autoflushed. This defaults to true.</p> </li> <li>syswrite ($) <p>Whether or not to perform the write using &quot;syswrite&quot; in perlfunc(), as opposed to &quot;print&quot; in perlfunc(). This defaults to false. The usual caveats and warnings as documented in &quot;syswrite&quot; in perlfunc apply.</p> </li> <li>permissions ($) <p>If the file does not already exist, the permissions that it should be created with. Optional. The argument passed must be a valid octal value, such as 0600 or the constants available from Fcntl, like S_IRUSR|S_IWUSR.</p> <p>See &quot;chmod&quot; in perlfunc for more on potential traps when passing octal values around. Most importantly, remember that if you pass a string that looks like an octal value, like this:</p>  <pre> my $mode = '0644';
    </pre> <p>Then the resulting file will end up with permissions like this:</p>  <pre> --w----r-T
    </pre> <p>which is probably not what you want.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

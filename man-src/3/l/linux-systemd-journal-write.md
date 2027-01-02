---
title: "Linux::Systemd::Journal::Write(3)"
name: "linux-systemd-journal-write"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-systemd-journal-write/"
description: "Linux::Systemd::Journal::Write – XS wrapper around sd-journal"
---

<p>Linux::Systemd::Journal::Write – XS wrapper around sd-journal</p> <h2>VERSION</h2>
<p>version 1.201600</p> <h2>SYNOPSIS</h2>
<pre><code>  use Linux::Systemd::Journal::Write;
  my $jnl = Linux::Systemd::Journal::Write-&gt;new;
  # basic log messages
  $jnl-&gt;print('flarg');          # with default log level
  $jnl-&gt;print('Hello world', 4); # WARN level
  # add abitrary data to the log entry
  my %hash = (DAY_ONE =&gt; 'Monday', DAY_TWO =&gt; 'Tuesday', DAY_THREE =&gt; 'Wednesday');
  $jnl-&gt;send('Here is a message', \%hash); # add abitrary data to the log entry
  # will log "Failed to open file: No such file or directory" and ERRNO=2
  open my $fh, '&lt;', 'nosuchfile'
    or $jnl-&gt;perror('Failed to open file');</code></pre><h2>DESCRIPTION</h2> <h3>Log Levels</h3>
<p>The log levels use by &quot;journald&quot; and by &quot;priority&quot; are the same as those use by &quot;syslog&quot;, so instead of using numeric priorities you can</p>

<pre>  use Sys::Syslog ':macros';
</pre>
<p>giving you access to the &quot;LOG_*&quot; &quot;level constants&quot;</p> <h2>ATTRIBUTES</h2> <h3>&quot;app_id&quot;</h3>
<p>Will be used to set &quot;SYSLOG_IDENTIFIER&quot;. Defaults to basename($0);</p> <h3>&quot;priority&quot;</h3>
<p>Default log priority. See &quot;Log Levels&quot;</p> <h3>&quot;caller_details&quot;</h3>
<p>Boolean controlling whether to log the &quot;CODE_FILE&quot;, &quot;CODE_LINE&quot;, and &quot;CODE_FUNC&quot; of the caller.</p>
<p>Optional. Defaults to &quot;true&quot;;</p>
<p>See also <b><a href="/docs/linux/man/7-systemd-journal-fields/">systemd.journal-fields</a></b>(7)</p> <h3>&quot;caller_level&quot;</h3>
<p>If this module is not being used directly, but through some proxy module for instance, &quot;caller_level&quot; is used to determine the number of frames to look back through.</p>
<p>Optional. Defaults to 0;</p> <h2>METHODS</h2> <h3>&quot;print($msg, $pri?)&quot;</h3>
<p>$msg should be either a string. $pri is optional, and defaults to $self-&gt;priority</p> <h3>&quot;send($msg_or_data, $data?)&quot;</h3>
<p>If there is one arg, it may be a simple string to log. Or, it could be a hashref <br/> or an arrayref. In this case, one of the keys sent MUST be 'message'.</p>
<p>If there are two args, the first must be the string to use as a message, the second a hashref or arrayref. In this case, a key called message should not be set.</p>
<p>Finally, &quot;send&quot; can also be called with an array of key =&gt; values, one of which must be message.</p>
<p>Keys will be uppercased.</p> <h3>perror($msg)</h3>
<p>Logs the string of the current set &quot;errno&quot;, prefixed with $msg.</p> <h2>SEE ALSO</h2>
<ul> <li>Log::Journald <p>At some point between me writing this module and getting around to releasing it, another module was released to write the journal.</p> </li> <li>systemd &lt;http://www.freedesktop.org/wiki/Software/systemd/&gt; <p>The main &quot;systemd&quot; page.</p> </li> <li><b><a href="/docs/linux/man/3-sd-journal/">sd-journal</a></b>(3) <p>Man page of the C API</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Ioan Rogers &lt;ioanr@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Ioan Rogers.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

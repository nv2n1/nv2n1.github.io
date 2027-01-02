---
title: "Net::Daemon::Log(3)"
name: "net-daemon-log"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-daemon-log/"
description: "Net::Daemon::Log – Utility functions for logging"
---

<p>Net::Daemon::Log – Utility functions for logging</p> <h2>SYNOPSIS</h2>
<pre><code>  # Choose logging method: syslog or Win32::EventLog
  $self-&gt;{'facility'} = 'mail'; # Default: Daemon
  $self-&gt;{'logfile'} = undef;   # Default
  # Choose logging method: stderr
  $self-&gt;{'logfile'} = 1;
  # Choose logging method: IO handle
  my $file = IO::File-&gt;new("my.log", "a");
  $self-&gt;{'logfile'} = $file;
  # Debugging messages (equivalent):
  $self-&gt;Log('debug', "This is a debugging message");
  $self-&gt;Debug("This is a debugging message");
  # Error messages (equivalent):
  $self-&gt;Log('err', "This is an error message");
  $self-&gt;Error("This is an error message");
  # Fatal error messages (implies 'die')
  $self-&gt;Fatal("This is a fatal error message");</code></pre><h2>DESCRIPTION</h2>
<p>Net::Daemon::Log is a utility class for portable logging messages. By default it uses syslog (Unix) or Win32::EventLog (Windows), but logging messages can also be redirected to stderr or a log file.</p> <h3>Generic Logging</h3>
<pre>    $self-&gt;Log($level, $msg, @args);
</pre>
<p>This is the generic interface. The logging level is in syslog style, thus one of the words 'debug', 'info', 'notice', 'err' or 'crit'. You'll rarely need info and notice and I can hardly imagine a reason for crit (critical). In 95% of all cases debug and err will be sufficient.</p>
<p>The logging string $msg is a format string similar to printf.</p> <h3>Utility methods</h3>
<pre>    $self-&gt;Debug($msg, @args);
    $self-&gt;Error($msg, @args);
    $self-&gt;Fatal($msg, @args);
</pre>
<p>These are replacements for logging with levels debug and err. The difference between the latter two is that Fatal includes throwing a Perl exception.</p> <h3>Choosing a logging target</h3>
<p>By default logging will happen to syslog (Unix) or EventLog (Windows). However you may choose logging to stderr by setting</p>

<pre>    $self-&gt;{'logfile'} = 1;
</pre>
<p>This is required if neither of syslog and EventLog is available. An alternative option is setting</p>

<pre>    $self-&gt;{'logfile'} = $handle;
</pre>
<p>where $handle is any object supporting a <i>print</i> method, for example an IO::Handle object. Usually the logging target is chosen as soon as you call $self-&gt;<b>Log()</b> the first time. However, you may force choosing the target by doing a</p>

<pre>    $self-&gt;OpenLog();
</pre>
<p>before calling Log the first time.</p> <h2>MULTITHREADING</h2>
<p>The Multithreading capabilities of this class are depending heavily on the underlying classes Sys::Syslog, Win32::EventLog or IO::Handle. If they are thread safe, you can well assume that this package is too. (The exception being that you should better call $self-&gt;<b>OpenLog()</b> before threading.)</p> <h2>AUTHOR AND COPYRIGHT</h2>
<pre>  Net::Daemon is Copyright (C) 1998, Jochen Wiedmann
                                     Am Eisteich 9
                                     72555 Metzingen
                                     Germany
                                     Phone: +49 7123 14887
                                     Email: joe@ispsoft.de
  All rights reserved.
  You may distribute this package under the terms of either the GNU
  General Public License or the Artistic License, as specified in the
  Perl README file.
</pre> <h2>SEE ALSO</h2>
<p><b>Net::Daemon</b>(3), <b>Sys::Syslog</b>(3), <b>Win32::EventLog</b>(3), <b>IO::Handle</b>(3)</p>

---
title: "Perlbal::Manual::Logging(3)"
name: "perlbal-manual-logging"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-logging/"
description: "Perlbal::Manual::Logging – How Perlbal's logging system works"
---

<p>Perlbal::Manual::Logging – How Perlbal's logging system works</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>Perlbal supports logging of a few messages (and you can log your messages in your plugins, for instance).</p>
<p>This document describes how to achieve that.</p> <h3>IMPORTANT: foreground vs. background</h3>
<p>If Perlbal is running on the foreground, it logs by calling &quot;printf&quot;, which means you should get the logs on &quot;STDOUT&quot;.</p>
<p>If Perlbal is running on the background, it logs through Sys::Syslog. If Sys::Syslog is not available, there will be no logging, and THAT'S THE MOST IMPORTANT THING TO KNOW ABOUT PERLBAL'S LOGGING SYSTEM.</p> <h3>How to log a message</h3>
<p>You can log a message by calling &quot;Perlbal::log&quot; as you'd call Sys::Syslog's &quot;syslog&quot;:</p>

<pre>    Perlbal::log( $priority, $format, @args );
</pre>
<p>You should read the documentation for Sys::Syslog for more information, but here's an example:</p>

<pre>    Perlbal::log( 'info', 'beginning run' );
</pre>
<p>And here's another example:</p>

<pre>    Perlbal::log( 'crit', &quot;this thing crashed: $!&quot; );
</pre> <h3>What is logged?</h3>
<ul> <li>When we try to read from or write to a filehandle that is undefined, Perlbal::AIO logs a critical message:  <pre>    Perlbal::log(&quot;crit&quot;, &quot;Undef \$fh: $stack_trace&quot;);
    </pre> </li> <li>When failing to create a socket, Perlbal::BackendHTTP logs a critical message:  <pre>    Perlbal::log('crit', &quot;Error creating socket: $!&quot;);
    </pre> </li> <li>When &quot;inet_aton&quot; fails to create a socket, Perlbal::BackendHTTP logs a critical message:  <pre>    Perlbal::log('crit', &quot;inet_aton failed creating socket for $ip&quot;);
    </pre> </li> <li>When writing to a client, if we try to read more than we should from the backend, Perlbal::ClientHTTPBase logs a warning message:  <pre>    Perlbal::log('warning', &quot;tried to readahead negative bytes.  filesize=$self-&gt;{reproxy_file_size}, offset=$self-&gt;{reproxy_file_offset}&quot;);
    </pre> </li> <li>When opening a file being PUT for writing to disk, if there's an error (which is going to originate a 500 server error), Perlbal::ClientHTTPBase logs a warning message:  <pre>    Perlbal::log('warning', &quot;system error: $msg ($info)&quot;);
    </pre> </li> <li>If we receive a request with a content length different from the actual length of the request, Perlbal::ClientProxy logs a critical message:  <pre>    Perlbal::log('crit', &quot;Content length of $clen declared but $self-&gt;{buoutpos} bytes written to disk&quot;);
    </pre> </li> <li>When trying to buffer data to disk, if the operation fails Perlbal::ClientProxy logs a critical message:  <pre>    Perlbal::log('crit', &quot;Failure to open $fn for buffered upload output&quot;);
    </pre> </li> <li>After buffering data to disk, if the file is empty, Perlbal::ClientProxy logs a critical message:  <pre>    Perlbal::log('crit', &quot;Error writing buffered upload: $!.  Tried to do $len bytes at $self-&gt;{buoutpos}.&quot;);
    </pre> </li> <li>When purging a buffered upload on the disk, if an error occurs, Perlbal::ClientProxy logs a critical message:  <pre>    Perlbal::log('warning', &quot;Unable to link $self-&gt;{bufilename}: $!&quot;);
    </pre> </li> <li>When marking a backend as pending, if there's already another one in that ip/port, Perlbal::Service will log a couple of warning messages:  <pre>    Perlbal::log('warning', &quot;Warning: attempting to spawn backend connection that already existed.&quot;);
    Perlbal::log('warning', &quot;          -- [$filename:$line] $package::$subroutine&quot;);
    </pre> </li> <li>When deciding whether we should spawn one or more backend connections, if the total of pending conections is negative, Perlbal::Service will log a critical message:  <pre>    Perlbal::log('crit', &quot;Bogus: service $self-&gt;{name} has pending connect count of $self-&gt;{pending_connect_count}?!  Resetting.&quot;);
    </pre> </li> <li>When spawning a backend connection, if there is no IP address for the backend, Perlbal::Service will log a critical message:  <pre>    Perlbal::log('crit', &quot;No backend IP for service $self-&gt;{name}&quot;);
    </pre> </li> <li>When starting, Perlbal will log an info message:  <pre>    Perlbal::log('info', 'beginning run');
    </pre> </li> <li>When shutting down, Perlbal will log an info message:  <pre>    Perlbal::log('info', 'ending run');
    </pre> </li> <li>After each loop, is some error occurred, Perlbal will log a critical message:  <pre>    Perlbal::log('crit', &quot;crash log: $_&quot;) foreach split(/\r?\n/, $@);
    </pre> </li> <li>When attempting to create the pidfile, if unsuccessful, Perlbal will log an info message:  <pre>    Perlbal::log('info', &quot;couldn't create pidfile '$file': $!&quot; );
    </pre> </li> <li>When attempting to write to the pidfile, if unsuccessful, Perlbal will log an info message:  <pre>    Perlbal::log('info', &quot;couldn't write into pidfile '$file': $!&quot; );
    </pre> </li>
</ul> <h3>Generating more logs by sending a USR1 signal to perlbal</h3>
<p>If you send a USR1 signal to perlbal, that tells it to log some basic statistics to the syslog.</p>
<p>It's similar to connecting to a management service and issue a &quot;show service&quot; for each service, plus a &quot;states&quot; and a &quot;queues&quot; commands.</p> <h3>Where is it logged to?</h3>
<p>The way Perlbal opens Sys::Syslog, it logs to <i>/var/log/daemon.log</i> by default.</p> <h3>SEE ALSO</h3>
<p>You can tweek Sys::Syslog's configuration under <i>/etc/syslog.conf</i>. See Sys::Syslog for more details.</p>

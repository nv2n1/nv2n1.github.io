---
title: "Linux::Systemd::Daemon(3)"
name: "linux-systemd-daemon"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linux-systemd-daemon/"
description: "Linux::Systemd::Daemon – Systemd daemon API"
---

<p>Linux::Systemd::Daemon – Systemd daemon API</p> <h2>VERSION</h2>
<p>version 1.201600</p> <h2>SYNOPSIS</h2>
<pre><code>  use Linux::Systemd::Daemon 'sd_ready';
  # program initialisation
  sd_ready;
  while (1) {
      sd_notify(watchdog =&gt; 1, status =&gt; 'Main loop running');
      # do something here
  }
  sd_notify(stopping =&gt; 1, status =&gt; 'Shutting down...');</code></pre><h2>DESCRIPTION</h2>
<p>An XS wrapper for sd-daemon &lt;https://www.freedesktop.org/software/systemd/man/sd-daemon.html&gt;, the systemd daemon interface.</p>
<p>Exports one function, &quot;sd_notify&quot;, by default. A variety of convenience functions are also available for import, either individually or with the &quot;:all&quot; tag.</p>
<p>For a fully featured example, see the &quot;perl-daemon&quot; script and &quot;perl-daemon.service&quot; examples in &quot;eg&quot;.</p> <h2>FUNCTIONS</h2> <h3>sd_notify(@array_of_pairs)</h3>
<p>The main function, exported by default. Takes a list of pairs and converts them to a string to be passed to the C function <b>man:sd_notify</b>(3) &lt;https://www.freedesktop.org/software/systemd/man/sd_notify.html&gt;</p>
<p>e.g.</p>

<pre>  sd_notify(ready =&gt; 1, status =&gt; 'Processing requests');
</pre> <h3>sd_watchdog()</h3>
<p>Convenience function. Optional export.</p> <h3>sd_ready()</h3>
<p>Convenience function. Optional export.</p> <h3>sd_stopping()</h3>
<p>Convenience function. Optional export.</p> <h3>sd_reloading()</h3>
<p>Convenience function. Optional export.</p> <h3>&quot;sd_status(Str $status_message)&quot;</h3>
<p>Convenience function. Optional export.</p> <h2>SEE ALSO</h2>
<p>https://www.freedesktop.org/software/systemd/man/sd-daemon.html</p> <h2>AUTHOR</h2>
<p>Ioan Rogers &lt;ioanr@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Ioan Rogers.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>

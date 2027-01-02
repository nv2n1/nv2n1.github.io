---
title: "Munin::Common::Daemon(3)"
name: "munin-common-daemon"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-common-daemon/"
description: "Munin::Common::Daemon – utilities for daemons."
---

<p>Munin::Common::Daemon – utilities for daemons.</p> <h2>SYNOPSIS</h2>
<p>The following daemon-related features are supported:</p><dl> 
<dt>sd_notify: signal readiness of the daemon</dt> 

</dl><h2>SUBROUTINES</h2> <h3>emit_sd_notify_message</h3>
<p>Example:</p>

<pre> emit_sd_notify_message();
</pre>
<p>Send a &quot;ready&quot; signal according to the &quot;sd_notify&quot; interface:</p>
<dl> 
<dt>1. check whether the environment variable &quot;NOTIFY_SOCKET&quot; is defined</dt> 
 
<dt>2. remove this variable from the environment (this interface is not propagated to children)</dt> 
 
<dt>3. send the string &quot;READY=1&quot; to the socket</dt> 

</dl>
<p>The function returns silently, if something fails.</p>
<p>The function should be called as soon as the service is ready to accept requests. Calling this function is always safe - independent of the caller supporting the &quot;sd_notify&quot; interface or not.</p>
<p>Examples for callers supporting the &quot;sd_notify&quot; interface:</p>
<dl> 
<dt>systemd: see &quot;Type=Notify&quot; in &quot;5&quot; in systemd.exec</dt> 
 
<dt>start-stop-daemon: see &quot;--notify-await&quot; in &quot;8&quot; in start-stop-daemon</dt> 

</dl>
<p>See the specification of &quot;sd_notify&quot; &lt;https://www.freedesktop.org/software/systemd/man/sd_notify.html&gt; for further details of this interface.</p>

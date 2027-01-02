---
title: "meterec-init-conf(1)"
name: "meterec-init-conf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-meterec-init-conf/"
description: "meterec-init-conf – session-file creation for meterec."
---

<p>meterec-init-conf – session-file creation for meterec.</p>
 <h2>SYNOPSIS</h2>
<pre><code>meterec-init-conf &lt;session-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>meterec-init-conf</b> is a batch script that will create an initial configuration file for meterec session. The script should be called while <b>jackd</b> is running. The session-file created will contain enough ports to match system:capture ports. Each <b>meterec</b> port will be connected to coresponding system:capture and system:playback.All ports will be in REC mode, THRU will be enabled and MUTE disabled (unmuted). all time indexes will be cleared and sampling rate informations will not be filled.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>&lt;session-name&gt;</dt> 
<dd>Name of the session. If a file called &lt;session-name&gt;.mrec already exists, it will be overwriten.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>&lt;session-name&gt;.mrec</dt> 
<dd>Contains current state of session: list of ports with connections, record mode, mute state, name, takes map. List of time indexes. Sampling rate.</dd>
</dl> <h2>BUGS</h2>
<p>Please report and monitor bugs using http://sourceforge.net/projects/meterec/</p>
 <h2>SEE ALSO</h2>
<p><b>meterec(1)</b> <b><a href="/docs/linux/man/1-jackd/">jackd</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>Fabrice Lebas &lt;fabrice@kotoubas.net&gt;</p>

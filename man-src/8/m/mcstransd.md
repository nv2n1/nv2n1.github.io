---
title: "mcstransd(8)"
name: "mcstransd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mcstransd/"
description: "mcstransd – MCS (Multiple Category System) daemon. Translates SELinux MCS/MLS labels to human readable form."
---

<p>mcstransd – MCS (Multiple Category System) daemon. Translates SELinux MCS/MLS labels to human readable form.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mcstransd [-f] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>mcstransd</b> program.</p>
<p>This daemon reads /etc/selinux/{SELINUXTYPE}/setrans.conf configuration file, and communicates with libselinux via a socket in /var/run/setrans.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Run mcstransd in the foreground. Do not run as a daemon.</dd> 
<dt>-h</dt> 
<dd>Output a short summary of available command line options.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This man page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;. The program was originally written by Dan Walsh &lt;dwalsh@redhat.com&gt;. The program was enhanced/rewritten by Joe Nall &lt;joe@nall.com&gt;.</p>
 <h2>FILES</h2>
<p>/etc/selinux/{SELINUXTYPE}/setrans.conf</p>
 <h2>SEE ALSO</h2>
<p><b>setrans.conf</b>(5),<b><a href="/docs/linux/man/8-mcs/">mcs</a></b>(8)</p>

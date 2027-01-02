---
title: "rplay.hosts(5)"
name: "rplay-hosts"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rplay-hosts/"
description: "rplay.hosts – rplay host authentication database"
---

<p>rplay.hosts – rplay host authentication database</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/local/etc/rplay.hosts</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rplay.hosts</i> file contains a list of hosts and access permissions which <i>rplayd</i> uses to validate incoming connections. Each line is of the form:</p>
<dl> 
 
<dd>hostname[:permission]</dd>
</dl>
<p>where</p>
<dl> 
<dt><b>hostname</b></dt> 
<dd>is the name of a remote host or a host's IP address. Wildcards can be used within IP addresses to match multiple hosts. The wildcard character is &quot;*&quot;.</dd> 
<dt><b>permission</b></dt> 
<dd>is an optional field containing any combination of the following characters:</dd>
</dl> <dl> 
<dt><b>r</b></dt> 
<dd>the host can read sounds.</dd> 
<dt><b>w</b></dt> 
<dd>the host can write sounds.</dd> 
<dt><b>x</b></dt> 
<dd>the host can play, stop, pause, and continue sounds. This is normally called execute permission.</dd> 
<dt><b>m</b></dt> 
<dd>the host can monitor the audio stream written by rplayd to the audio device.</dd>
</dl> <dl> 
<dt>&quot;rx&quot; permissions are used when no permissions are specified.</dt> 

</dl> <h2>EXAMPLE</h2>
<pre>#
# All hosts have read access:
#
*:r
#
# Trusted hosts:
#
nice-guy.sdsu.edu:rwx
friend.sdsu.edu:rwx
amigo.sdsu.edu:rwx
130.191.224.224:rwx
#
# Hosts which can read and execute:
#
foo.bar.com:rx
130.190.*:rx
146.244.234.*:rx
using.default.perms.edu
#
# Hosts which can monitor the audio stream
#
nsa.sdsu.edu:m
</pre> <h2>FILES</h2>
<p><b>/usr/local/etc/rplay.hosts</b></p> <h2>SEE ALSO</h2>
<p><b>rplayd</b>(1)</p> <h2>BUGS</h2>
<p>The permissions for an &quot;*&quot; entry apply to <b>all</b> matching hosts. The order of this file does not matter. Specific hosts can have access disabled with entries like:</p>

<pre>bad.guy.edu:</pre>
<p>however, any matching &quot;*&quot; entries will still apply.</p>

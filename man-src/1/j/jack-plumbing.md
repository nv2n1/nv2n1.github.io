---
title: "jack-plumbing(1)"
name: "jack-plumbing"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-plumbing/"
description: "jack-plumbing – JACK Plumbing Daemon"
---

<p>jack-plumbing – JACK Plumbing Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>jack-plumbing [options] [rule-files]</code></pre><h2>OPTIONS</h2>
<p><b>-d</b> : Do not operate as a daemon.</p>
<p><b>-o</b> : Do not load ordinary rule files.</p>
<p><b>-q</b> : Quiet operation.</p>
<p><b>-u</b> : Set the time, in micro-seconds, that must elapse after a connection notification to indicate the end of a notification set (default=30000). This is an optimization switch.</p> <h2>DESCRIPTION</h2>
<p>jack-plumbing maintains a set of port connection rules and manages these as clients register ports with JACK- Port names are implicitly bounded regular expressions and support sub-expression patterns.</p>
<p>There are four rules: connect, disconnect, also-connect and connect-exclusive.</p>
 <pre>(connect &quot;SuperCollider:out_(.*)&quot; &quot;system:playback_\1&quot;)</pre> <p>This connect rule ensures that whenever scsynth(1) is running any output ports it registers are connected to appropriate ALSA playback ports. The connect rule only makes a connection if none already exist.</p>
 <pre>(also-connect &quot;system:playback_1&quot; &quot;jack-udp-[0-9]*:in_1&quot;)</pre> <p>This also-connect rule ensures that when jack-udp(1) is running in send mode all signals that are ordinarily sent to the local audio interface will also be sent to the network destination. The also-connect aliasing applies to both the left and right hand side of connect rules.</p>
 <pre>(connect-exclusive &quot;SuperCollider:out_(.*)&quot; &quot;ardour:sc3_in_\1/in 1&quot;)</pre> <p>This connect-exclusive rule ensures that if SuperCollider and an <a href="/docs/linux/man/1-ardour/">ardour</a>(1) session with appropriate tracks are both running that SuperCollider gets connected to ardour and disconnected from everything else.</p>
<p>This type of connection daemon has the following advantages over both environment variables and command line arguments:</p>

<p>•it does not require any client connection support or logic at all</p>

<p>•it provides a uniform user interface to all clients</p>

<p>•it has a somewhat declarative style</p>
<p>This type of daemon is very lightweight and non-intrusive: it requires no arguments, it runs from an unprivileged thread, if the rule set is empty it is a no-op, it does not write any files, it does not require any modification to clients or to how clients are started.</p>
<p>When a set of port registrations is made it checks the modification time of the rule set files, <i>/etc/jack-plumbing</i> and <i>~/.jack-plumbing</i>, and any files specified by the user, rereads the rule set if it has been updated, then makes the JACK graph obey the rules.</p>
<p>Any lines beginning with a semi-colon are ignored.</p>
<p>The rule set is sorted, disconnect rules are applied first, then connect rules, then connect-exclusive rules.</p> <h2>FILES</h2>
<p>•/etc/jack-plumbing</p>

<p>•~/.jack-plumbing</p> <h2>AUTHOR</h2>
<p>Written by Rohan Drape http://slavepianos.org/rd/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>

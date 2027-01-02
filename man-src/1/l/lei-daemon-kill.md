---
title: "lei-daemon-kill(1)"
name: "lei-daemon-kill"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-daemon-kill/"
description: "lei-daemon-kill – signal the lei-daemon"
---

<p>lei-daemon-kill – signal the lei-daemon</p> <h2>SYNOPSIS</h2>
<pre><code>lei daemon-kill [-SIGNAL | -s SIGNAL | --signal SIGNAL]</code></pre><h2>DESCRIPTION</h2>
<p>Send a signal to the <b>lei-daemon</b>(8). &quot;SIGNAL&quot; defaults to &quot;TERM&quot;.</p>
<p>This command should be run after updating the code of lei.</p> <h2>SIGNALS</h2>
<dl> 
<dt>SIGTERM</dt> 
<dd>Send a graceful termination signal. <b>lei-daemon</b>(8) will exit when all currently running lei commands are done. The listen socket will be released as soon as the signal is processed so another <b>lei-daemon</b>(8) process can take its place.</dd> 
<dt>SIGKILL</dt> 
<dd>Kills <b>lei-daemon</b>(8) immediately. Some worker processes may remain running after a short while after this takes effect.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-daemon-pid</b>(1), <b>lei-daemon</b>(8)</p>

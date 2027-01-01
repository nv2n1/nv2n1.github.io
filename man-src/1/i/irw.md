---
title: "irw(1)"
name: "irw"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irw/"
description: "irw – Send data from Unix domain socket to stdout"
---

<p><b>irw</b> - Send data from Unix domain socket to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>irw [socket]</code></pre><h2>DESCRIPTION</h2>
<p><b>irw</b> will connect to any Unix domain socket and print the received data to stdout. Without a <i>socket</i> argument it will watch <i>/var/run/lirc/lircd</i>. Useful for debugging.</p>
<p>Options:</p>
<dl> 
<dt><b>-h</b> <i>--help</i></dt> 
<dd>Display usage summary</dd> 
<dt><b>-v</b> <i>--version</i></dt> 
<dd>Display version</dd>
</dl> <h2>SIGNALS</h2>
<p>On receiving SIGUSR1 <b>irw</b> makes a clean exit.</p>
 <h2>EXAMPLE</h2>
<p>Dumping the default socket while pressing one button:</p>

<pre>    myhost $ irw
    0000000000f40bf0 00 KEY_POWER ANIMAX
    0000000000f40bf0 01 KEY_POWER ANIMAX
    0000000000f40bf0 02 KEY_POWER ANIMAX
    0000000000f40bf0 03 KEY_POWER ANIMAX
    0000000000f40bf0 04 KEY_POWER ANIMAX
    0000000000f40bf0 05 KEY_POWER ANIMAX
    ^C
    myhost $
</pre>
<pre>Note that the second counter is incremented for each new event generated
by the single key press. This is important for correct lircd operation.
</pre> <h2>NOTES</h2>
<p>Since the lircd socket supports multiple clients, <b>irw</b> can run in parallel with other applications.</p>
<p><b>irw</b> does nothing more than dumps a unix-domain socket, a task which many standard tools also can do. E. g., the <a href="/docs/linux/man/1-ncat/">ncat</a>(1) tool can be used instead of irw to provide more flexibility (but without a sane default socket):</p>
<pre>    ncat -U /var/run/lirc/lircd</pre>
 <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>

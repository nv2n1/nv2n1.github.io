---
title: "amservice(8)"
name: "amservice"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amservice/"
description: "amservice – run an amanda service on a client"
---

<p>amservice – run an amanda service on a client</p> <h2>SYNOPSIS</h2>
<pre><code>amservice [-f input_file [-s]] [--config CONFIG] [--features FEATURES-STRING] [--stream NAME,IN,OUT]*
[-o configoption...] hostname auth service</code></pre><h2>DESCRIPTION</h2>
<p><b>Amservice</b> execute an Amanda service on a client. It can be used without amanda server configuration (amanda.conf and disklist). It can be used to check communication between a server and a client. Amservice reads stdin to capture the REQ packet to send to the client.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>hostname</b></p>
<p>The hostname of the client.</p>
<p><b>auth</b></p>
<p>The auth to use, one of: bsd, bsdudp, bsdtcp, ssh, rsh or krb5. The client must be configured with this auth.</p>
<p><b>service</b></p>
<p>The amanda service to execute on the client. One of noop, selfcheck or sendsize.</p>
<p><b>-f input_file</b></p>
<p>Use the file input_file instead of stdin to read the REQ packet from.</p>
<p><b>-s</b></p>
<p>Redirect the first connected stream to stdin/stdout. The -f argument is required for the REQ packet, the REP packet is not printed on stdout.</p>
<p><b>--config</b></p>
<p>The amanda configuration.</p>
<p><b>--features</b> <i>FEATURES-STRING</i></p>
<p>The features of the remote client.</p>
<p><b>--stream</b> <i>NAME,IN,OUT</i></p>
<p>The vstream to open, their name and the two file descriptors.</p>
<p><b>-o </b><b></b><i>configoption</i></p>
<p>See the &quot;CONFIGURATION OVERRIDE&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLE</h2>
<p>The noop service is easy to execute because it does not require a REQ packet:</p>
<pre>amservice hostname bsdtcp noop &lt; /dev/null</pre>
<p>The example executes the noop service on the client using bsdtcp auth. This is useful for debugging connection problems. It print an OPTIONS line upon success.</p>
<p>It is more difficult to execute the selfcheck or sendsize service, as these require a valid REQ packet. If you have already uccessfully run amanda, you can find valid REQ packets in the amandad.*.debug files.</p> <h2>EXIT CODE</h2>
<p>The exit code of <b>amservice</b> is one of:</p>
<pre> 0  = success
 1  = error executing amandad on the client.</pre>
<p>As <b>amservice</b> doesn't parse the REP packet, it can only detect failures in executing amandad on the client. <b>amservice</b> can exit with value 0 even if the user is not authorized to execute the service. An error message will be printed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amcheck/">amcheck</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>

---
title: "profanity-register(1)"
name: "profanity-register"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-register/"
description: "/register – the Profanity /register command."
---

<p>/register – the Profanity /register command.</p>
 <h2>DESCRIPTION</h2>
<p>Register an account on a server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/register &lt;username&gt; &lt;server&gt; [port &lt;port&gt;] [tls force|allow|trust|direct|disable|legacy]</code></pre><h2>ARGUMENTS</h2>
<p><b>&lt;username&gt;</b></p>
<p>Username to register with.</p>
<p><b>&lt;server&gt;</b></p>
<p>Server to register account on.</p>
<p><b>port &lt;port&gt;</b></p>
<p>The port to use if different to the default (5222, or 5223 for SSL).</p>
<p><b>tls force</b></p>
<p>Force TLS connection, and fail if one cannot be established. This is the default behavior.</p>
<p><b>tls allow</b></p>
<p>Use TLS for the connection if it is available.</p>
<p><b>tls trust</b></p>
<p>Force TLS connection and trust the server's certificate.</p>
<p><b>tls direct</b></p>
<p>Use direct TLS for the connection. It means TLS handshake is started right after TCP connection is established.</p>
<p><b>tls disable</b></p>
<p>Disable TLS for the connection.</p>
<p><b>tls legacy</b></p>
<p>Alternative keyword for 'direct', which was created when one still thought that 'STARTTLS' is the future.</p>
 <h2>EXAMPLES</h2>
<p>/register odin valhalla.edda</p>

<p>/register freyr vanaheimr.edda port 5678</p>

<p>/register me 127.0.0.1 tls disable</p>

<p>/register someuser my.xmppserv.er port 5443 tls force</p>

---
title: "profanity-connect(1)"
name: "profanity-connect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-connect/"
description: "/connect – the Profanity /connect command."
---

<p>/connect – the Profanity /connect command.</p>
 <h2>DESCRIPTION</h2>
<p>Login to a chat service. If no account is specified, the default is used if one is configured. A local account is created with the JID as it's name if it doesn't already exist. In case you want to connect to a server via SASL ANONYMOUS (c.f. XEP-0175) you can also do that.</p>
 <h2>SYNOPSIS</h2>
<p>/connect [&lt;account&gt;]</p><p>/connect &lt;account&gt; [server &lt;server&gt;] [port &lt;port&gt;] [tls force|allow|trust|direct|disable|legacy] [auth default|legacy]</p><p>/connect &lt;server&gt;</p><h2>ARGUMENTS</h2>
<p><b>&lt;account&gt;</b></p>
<p>The local account you wish to connect with, or a JID if connecting for the first time.</p>
<p><b>server &lt;server&gt;</b></p>
<p>Supply a server if it is different to the domain part of your JID.</p>
<p><b>port &lt;port&gt;</b></p>
<p>The port to use if different to the default (5222, or 5223 for SSL).</p>
<p><b>&lt;server&gt;</b></p>
<p>Connect to said server in an anonymous way. (Be aware: There aren't many servers that support this.)</p>
<p><b>tls force</b></p>
<p>Force TLS connection, and fail if one cannot be established, this is default behaviour.</p>
<p><b>tls allow</b></p>
<p>Use TLS for the connection if it is available.</p>
<p><b>tls trust</b></p>
<p>Force TLS connection and trust server's certificate.</p>
<p><b>tls direct</b></p>
<p>Use direct TLS for the connection. It means TLS handshake is started right after TCP connection is established.</p>
<p><b>tls disable</b></p>
<p>Disable TLS for the connection.</p>
<p><b>tls legacy</b></p>
<p>Alternative keyword for 'direct', which was created when one still thought that 'STARTTLS' is the future.</p>
<p><b>auth default</b></p>
<p>Default authentication process.</p>
<p><b>auth legacy</b></p>
<p>Allow legacy authentication.</p>
 <h2>EXAMPLES</h2>
<p>/connect</p>

<p>/connect odin@valhalla.edda</p>

<p>/connect odin@valhalla.edda server talk.google.com</p>

<p>/connect freyr@vanaheimr.edda port 5678</p>

<p>/connect me@localhost.test.org server 127.0.0.1 tls disable</p>

<p>/connect me@chatty server chatty.com port 5443</p>

<p>/connect server.supporting.sasl.anonymous.example</p>

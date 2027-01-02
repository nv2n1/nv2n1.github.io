---
title: "Sisimai::Lhost::MessagingServer(3)"
name: "sisimai-lhost-messagingserver"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-lhost-messagingserver/"
description: "Sisimai::Lhost::MessagingServer – bounce mail decoder class for \"Sun Java System Messaging Server\" and \"Oracle Communications Messaging Server\"..."
---

<p>Sisimai::Lhost::MessagingServer – bounce mail decoder class for &quot;Sun Java System Messaging Server&quot; and &quot;Oracle Communications Messaging Server&quot; &lt;https://docs.oracle.com/en/industries/communications/messaging-server/index.html&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::Lhost::MessagingServer;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::Lhost::MessagingServer&quot; decodes a bounce email which created by Oracle Communications Messaging Server &lt;https://docs.oracle.com/en/industries/communications/messaging-server/index.html&gt; and Sun Java System Messaging Server. Methods in the module are called from only &quot;Sisimai::Message&quot;.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>description()</b>&quot;</h3>
<p>description() returns description string of this module.</p>

<pre>    print Sisimai::Lhost::MessagingServer-&gt;description;
</pre> <h3>&quot;<b>inquire(header data, reference to body string)</b>&quot;</h3>
<p>inquire() method decodes a bounced email and return results as a array reference. See &quot;Sisimai::Message&quot; for more details.</p> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2026 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>

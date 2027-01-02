---
title: "greflector(1)"
name: "greflector"
section: "1"
letter: "g"
url: "/docs/linux/man/1-greflector/"
description: "greflector – A program that will reflect data to all connections"
---

<p>greflector – A program that will reflect data to all connections</p>
 <h2>SYNOPSIS</h2>
<pre><code>greflector [-c] [-t] &lt;gensio accepter&gt; [&lt;gensio accepter&gt; [...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>greflector</b> program accepts gensio connections on the given accepters. For all connections, if data comes in, it will send that data out to all other connections.</p>
<p>This is useful for debugging. For instance, if you wanted to simulate an AX25 KISS TNC connection and the air connecting them, and you wanted to observe the data, you could do:</p>
<dl> 
 
<dd>$ greflector -t kiss,tcp,1234</dd>
</dl>
<p>If you want to make a connection instead of accept a connection, use the <b>conacc</b> gensio. See gensio(5) for details.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i></dt> 
<dd>When all connections have closed, shut down the reflector.</dd> 
<dt><i>-t</i></dt> 
<dd>Trace all connections and incoming data to stdout.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>gensio(5)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>None.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>

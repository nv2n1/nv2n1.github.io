---
title: "agreety(1)"
name: "agreety"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agreety/"
description: "agreety – A text-based greeter for greetd"
---

<p>agreety – A text-based greeter for greetd</p> <h2>SYNOPSIS</h2>
<pre><code>agreety [options]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-c, --cmd &lt;command&gt;</b></p>
<p>Specifies the command to run on successful login. agreety will ask if none is specified.</p>
<p><b>-f, --max-failures &lt;num&gt;</b></p>
<p>Specifies the maximum number of login failures to accept before terminating. Defaults to 5.</p> <h2>DESCRIPTION</h2>
<p>agreety is a very simple text-based greeter, with an appearance similar to <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8) and <b><a href="/docs/linux/man/1-login/">login</a></b>(1). It is bundled with <b>greetd</b>(1).</p>
<p>To use agreety, configure it as your greeter in your greetd config file.</p> <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;. For more information about greetd development, see https://git.sr.ht/~kennylevinsen/greetd.</p> <h2>SEE ALSO</h2>
<p><b>greetd</b>(1) <b>greetd</b>(5)</p>

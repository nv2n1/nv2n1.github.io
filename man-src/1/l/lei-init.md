---
title: "lei-init(1)"
name: "lei-init"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-init/"
description: "lei-init – initialize storage"
---

<p>lei-init – initialize storage</p> <h2>SYNOPSIS</h2>
<pre><code>lei init [OPTIONS] [DIRNAME]</code></pre><h2>DESCRIPTION</h2>
<p>Initialize local writable storage for <b>lei</b>(1). If &quot;DIRNAME&quot; is unspecified, the storage is created at &quot;$XDG_DATA_HOME/lei/store&quot;. &quot;leistore.dir&quot; in &quot;$XDG_CONFIG_HOME/lei/config&quot; records this location.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-add-external</b>(1)</p>

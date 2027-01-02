---
title: "lei-inspect(1)"
name: "lei-inspect"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-inspect/"
description: "lei-inspect – general purpose inspector"
---

<p>lei-inspect – general purpose inspector</p> <h2>SYNOPSIS</h2>
<p>lei inspect [OPTIONS] ITEM [ITEM...]</p><pre><code>lei inspect [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>This is a diagnostic command that provides a general purpose inspector of various things, including blobs, message IDs, Xapian document IDs, and mail sync sources.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d DIR</dt> 
 
<dt>--dir=DIR</dt> 
<dd>An inboxdir, extindex topdir, or Xapian shard</dd> 
<dt>--pretty</dt> 
<dd>Pretty print output. If stdout is opened to a tty, &quot;--pretty&quot; is enabled by default.</dd>
</dl>
<dl> 
<dt>-</dt> 

</dl>
<dl> 
<dt>--stdin</dt> 
<dd>Read message from stdin. This is implicit if no arguments are given and stdin is a pipe or regular file.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-mail-diff</b>(1)</p>

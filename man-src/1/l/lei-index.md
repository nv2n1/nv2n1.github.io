---
title: "lei-index(1)"
name: "lei-index"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-index/"
description: "lei-index – index messages without importing them into lei/store"
---

<p>lei-index – index messages without importing them into lei/store</p> <h2>SYNOPSIS</h2>
<pre><code>lei index [OPTIONS] FOLDER</code></pre><h2>DESCRIPTION</h2>
<p>Similar to <b>lei-import</b>(1), but does not store a copy of messages into &quot;lei/store&quot;.</p>
<p>This command only makes sense for messages stored in Maildir folders. Other folder types may be supported in the future (they can all be indexed, but the message isn't automatically retrieved by <b>lei-q</b>(1) or <b>lei-lcat</b>(1)).</p>
<p>Combined with <b>lei-q</b>(1), &quot;lei index&quot; allows Maildir users to have similar functionality to <b><a href="/docs/linux/man/1-mairix/">mairix</a></b>(1) by not duplicating messages into &quot;lei/store&quot;.</p>
<p>Occasional invocations of &quot;lei-refresh-mail-sync --all=local&quot; are recommended to keep indexed messages retrievable.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F MAIL_FORMAT</dt> 
 
<dt>--in-format=MAIL_FORMAT</dt> 
<dd>There is currently no need for this option. It will support &quot;mh&quot;, eventually. For now, the default (and only supported) format is &quot;maildir&quot;. When IMAP and NNTP support are fleshed out, those formats will be inferred from their URLs. <p>Default: &quot;maildir&quot;</p> </dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-refresh-mail-sync</b>(1), <b>lei-store-format</b>(5), <b>lei-import</b>(1)</p>

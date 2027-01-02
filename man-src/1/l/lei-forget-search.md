---
title: "lei-forget-search(1)"
name: "lei-forget-search"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-forget-search/"
description: "lei-forget-search – forget saved search"
---

<p>lei-forget-search – forget saved search</p> <h2>SYNOPSIS</h2>
<pre><code>lei forget-search [OPTIONS] OUTPUT</code></pre><h2>DESCRIPTION</h2>
<p>Forget a saved search at &quot;OUTPUT&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--prune[=&lt;local|remote&gt;]</dt> 
<dd>&quot;--prune&quot; will forget saved searches if the &quot;OUTPUT&quot; no longer exists. &quot;--prune=local&quot; only prunes local mailboxes, &quot;--prune=remote&quot; only prunes remote mailboxes (currently &quot;imap://&quot; and &quot;imaps://&quot;).</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-edit-search</b>(1), <b>lei-ls-search</b>(1), <b>lei-up</b>(1), <b>lei-q</b>(1)</p>

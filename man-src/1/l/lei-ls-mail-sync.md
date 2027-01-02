---
title: "lei-ls-mail-sync(1)"
name: "lei-ls-mail-sync"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-ls-mail-sync/"
description: "lei-ls-mail-sync – list mail sync folders"
---

<p>lei-ls-mail-sync – list mail sync folders</p> <h2>SYNOPSIS</h2>
<pre><code>lei mail-sync [OPTIONS] [FILTER]</code></pre><h2>DESCRIPTION</h2>
<p>List mail sync folders. If &quot;FILTER&quot; is given, restrict the output to matching entries.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-g</dt> 
 
<dt>--globoff</dt> 
<dd>Do not match &quot;FILTER&quot; using &quot;*?&quot; wildcards and &quot;[]&quot; ranges.</dd> 
<dt>--local</dt> 
<dd>Limit operations to the local filesystem.</dd> 
<dt>--remote</dt> 
<dd>Limit operations to those requiring network access.</dd> 
<dt>-z</dt> 
 
<dt>-0</dt> 
<dd>Use &quot;\0&quot; (NUL) instead of newline (CR) to delimit lines.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-refresh-mail-sync</b>(1), <b>lei-export-kw</b>(1)</p>

---
title: "lei-ls-search(1)"
name: "lei-ls-search"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-ls-search/"
description: "lei-ls-search – list saved search queries"
---

<p>lei-ls-search – list saved search queries</p> <h2>SYNOPSIS</h2>
<pre><code>lei ls-search [OPTIONS] [PREFIX]</code></pre><h2>DESCRIPTION</h2>
<p>List saved search queries. If &quot;PREFIX&quot; is given, restrict the output to entries that start with the specified value.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f FORMAT</dt> 
 
<dt>--format=FORMAT</dt> 
<dd>Display JSON output rather than default short output that includes only the saved search location. Possible values are &quot;json&quot;, &quot;jsonl&quot;, or &quot;concatjson&quot;.</dd> 
<dt>--pretty</dt> 
<dd>Pretty print &quot;json&quot; or &quot;concatjson&quot; output. If stdout is opened to a tty and used as the &quot;--output&quot; destination, &quot;--pretty&quot; is enabled by default.</dd> 
<dt>-l</dt> 
<dd>Long listing format (shortcut for &quot;--format=json&quot;).</dd> 
<dt>--ascii</dt> 
<dd>Escape non-ASCII characters.</dd> 
<dt>-z</dt> 
 
<dt>-0</dt> 
<dd>Use &quot;\0&quot; (NUL) instead of newline (CR) to delimit lines. This option is incompatible with &quot;--format&quot;.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-q</b>(1), <b>lei-up</b>(1), <b>lei-edit-search</b>(1), <b>lei-forget-search</b>(1)</p>

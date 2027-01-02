---
title: "lei-ls-mail-source(1)"
name: "lei-ls-mail-source"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-ls-mail-source/"
description: "lei-ls-mail-source – list IMAP or NNTP mail source folders"
---

<p>lei-ls-mail-source – list IMAP or NNTP mail source folders</p> <h2>SYNOPSIS</h2>
<pre><code>lei ls-mail-source [OPTIONS] URL</code></pre><h2>DESCRIPTION</h2>
<p>List information about the IMAP or NNTP mail source at &quot;URL&quot;. This command populates the cache used for Bash shell completion and is handy for writing <b>lei-import</b>(1) invocations.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-z</dt> 
 
<dt>-0</dt> 
<dd>Use &quot;\0&quot; (NUL) instead of newline (CR) to delimit lines.</dd> 
<dt>-l</dt> 
<dd>Format output as JSON and include more information.</dd> 
<dt>--pretty</dt> 
<dd>Pretty print JSON output. If stdout is opened to a tty, &quot;--pretty&quot; is enabled by default.</dd> 
<dt>--ascii</dt> 
<dd>Escape non-ASCII characters.</dd> 
<dt>--url</dt> 
<dd>Show full URL of newsgroup or IMAP folder.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-import</b>(1)</p>

---
title: "lei-rm(1)"
name: "lei-rm"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-rm/"
description: "lei-rm – unindex a message in lei/store"
---

<p>lei-rm – unindex a message in lei/store</p> <h2>SYNOPSIS</h2>
<pre><code>lei rm [OPTIONS] (-|--stdin)</code></pre><p>lei rm [OPTIONS] LOCATION</p><h2>DESCRIPTION</h2>
<p>Removes message(s) and associated private metadata from lei/store indices. It does not affect messages stored in externals, so it's still possible to get &quot;removed&quot; messages from externals in lei-q search results.</p>
<p>This does not remove the message from underlying git storage nor does it remove messages from Maildir/mbox/IMAP/etc. sources.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-</dt> 

</dl>
<dl> 
<dt>--stdin</dt> 
<dd>Read input from standard input. This is the default if standard input is a pipe or regular file and there are no arguments on the command-line.</dd> 
<dt>-F MAIL_FORMAT</dt> 
 
<dt>--in-format=MAIL_FORMAT</dt> 
<dd>Message input format: &quot;eml&quot;, &quot;mboxrd&quot;, &quot;mboxcl2&quot;, &quot;mboxcl&quot;, or &quot;mboxo&quot; when reading from stdin or using one of the mbox variants. <p>Not necessary when using an IMAP URL, NNTP URL or Maildir.</p> <p>Default: &quot;eml&quot; when reading from stdin or if the file suffix ends in &quot;.patch&quot; or &quot;.eml&quot;.</p> </dd> 
<dt>--lock=METHOD</dt> 
<dd><b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) locking method(s) to use: &quot;dotlock&quot;, &quot;fcntl&quot;, &quot;flock&quot; or &quot;none&quot;. <p>Default: fcntl,dotlock</p> </dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-store-format</b>(5)</p>

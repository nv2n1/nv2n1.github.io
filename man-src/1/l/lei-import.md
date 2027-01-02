---
title: "lei-import(1)"
name: "lei-import"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-import/"
description: "lei-import – one-time import of messages into local store"
---

<p>lei-import – one-time import of messages into local store</p> <h2>SYNOPSIS</h2>
<p>lei import [OPTIONS] LOCATION [LOCATION...] [+L:LABEL]</p><pre><code>lei import [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>Import messages into the local storage of <b>lei</b>(1). &quot;LOCATION&quot; is a source of messages: a directory (Maildir), a file, or a URL (&quot;imap://&quot;, &quot;imaps://&quot;, &quot;nntp://&quot;, or &quot;nntps://&quot;). URLs requiring authentication use <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) to fill in the username and password.</p>
<p>For a regular file, the &quot;LOCATION&quot; must have a &quot;&lt;format&gt;:&quot; prefix specifying one of the following formats: &quot;mboxrd&quot;, &quot;mboxcl2&quot;, &quot;mboxcl&quot;, or &quot;mboxo&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F MAIL_FORMAT</dt> 
 
<dt>--in-format=MAIL_FORMAT</dt> 
<dd>Message input format. Unless messages are given on stdin, using a format prefix with &quot;LOCATION&quot; is preferred.</dd> 
<dt>--stdin</dt> 
<dd>Read messages from stdin.</dd> 
<dt>--lock</dt> 
<dd><b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5) locking method(s) to use: &quot;dotlock&quot;, &quot;fcntl&quot;, &quot;flock&quot; or &quot;none&quot;. <p>Default: fcntl,dotlock</p> </dd> 
<dt>+L:LABEL</dt> 
<dd>Add the given &quot;LABEL&quot; to all messages imported, where &quot;LABEL&quot; is an arbitrary user-defined value consisting of lowercase and digits. See <b>lei-tag</b>(1) for more info on labels. <p>For example, specifying &quot;+L:inbox&quot; applies the &quot;inbox&quot; label to all messages being imported.</p> <p>May be specified multiple times to apply multiple labels.</p> <p>Default: none</p> </dd> 
<dt>+kw:KEYWORD</dt> 
<dd>Apply &quot;KEYWORD&quot; to all messages being imported in addition to any per-message keywords from the store (unless &quot;--no-kw&quot; is specified). See <b>lei-tag</b>(1) for more info on keywords. <p>May be specified multiple times to apply multiple keywords.</p> <p>Default: none</p> </dd> 
<dt>--no-kw</dt> 
<dd>Don't import message keywords (or &quot;flags&quot; in IMAP terminology).</dd> 
<dt>--no-incremental</dt> 
<dd>Import already seen IMAP and NNTP articles.</dd> 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
<dd>Whether to wrap <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) commands with <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1). <p>Default: &quot;auto&quot;</p> </dd> 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 
<dd>Use the specified proxy (e.g., &quot;socks5h://0:9050&quot;).</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-index</b>(1)</p>

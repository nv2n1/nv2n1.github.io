---
title: "lei-convert(1)"
name: "lei-convert"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-convert/"
description: "lei-convert – one-time conversion from one mail format to another"
---

<p>lei-convert – one-time conversion from one mail format to another</p> <h2>SYNOPSIS</h2>
<p>lei convert -o OUTPUT [OPTIONS] LOCATION</p><pre><code>lei convert -o OUTPUT [OPTIONS] (--stdin|-)</code></pre><h2>DESCRIPTION</h2>
<p>Convert messages to another format. &quot;LOCATION&quot; is a source of messages: a directory (Maildir), a file (various mbox), or a URL (&quot;imap://&quot;, &quot;imaps://&quot;, &quot;nntp://&quot;, or &quot;nntps://&quot;). URLs requiring authentication use <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) to fill in the username and password.</p>
<p>For a regular file, the location must have a &quot;&lt;format&gt;:&quot; prefix specifying one of the following formats: &quot;mboxrd&quot;, &quot;mboxcl2&quot;, &quot;mboxcl&quot;, or &quot;mboxo&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F MAIL_FORMAT</dt> 
 
<dt>--in-format=MAIL_FORMAT</dt> 
<dd>Message input format. Unless messages are given on stdin, using a format prefix with &quot;LOCATION&quot; is preferred.</dd>
</dl>
<p>The following options are also supported and are described in <b>lei-q</b>(1).</p>
<dl> 
<dt>-o MFOLDER, --output=MFOLDER</dt> 
 
<dt>--lock METHOD</dt> 
 
<dt>--no-kw</dt> 
 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
 
<dt>--proxy=PROTOCOL://HOST[:PORT]</dt> 

</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-mail-formats</b>(5)</p>

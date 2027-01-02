---
title: "public-inbox-imapd(1)"
name: "public-inbox-imapd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-imapd/"
description: "public-inbox-imapd – IMAP server for sharing public-inboxes"
---

<p>public-inbox-imapd – IMAP server for sharing public-inboxes</p> <h2>SYNOPSIS</h2>
<pre><code>  public-inbox-imapd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-imapd provides a read-only IMAP daemon for public-inbox. It uses options and environment variables common to all <b>public-inbox-daemon</b>(8) implementations.</p>
<p>Like <b>public-inbox-nntpd</b>(1) and <b>public-inbox-httpd</b>(1), &quot;public-inbox-imapd&quot; will never require write access to the directory where the public-inboxes are stored, so it may be run as a different user than the user running <b>public-inbox-watch</b>(1), <b>public-inbox-mda</b>(1), or <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</p> <h2>OPTIONS</h2>
<p>See common options in &quot;OPTIONS&quot; in <b>public-inbox-daemon</b>(8). Additionally, IMAP-specific behavior for certain options are supported and documented below.</p>
<dl> 
<dt>-l PROTOCOL://ADDRESS/?cert=/path/to/cert,key=/path/to/key</dt> 
 
<dt>--listen PROTOCOL://ADDRESS/?cert=/path/to/cert,key=/path/to/key</dt> 
<dd>In addition to the normal &quot;-l&quot;/&quot;--listen&quot; switch described in <b>public-inbox-daemon</b>(8), the &quot;PROTOCOL&quot; prefix (e.g. &quot;imap://&quot; or &quot;imaps://&quot;) may be specified to force a given protocol. <p>For STARTTLS and IMAPS support, the &quot;cert&quot; and &quot;key&quot; may be specified on a per-listener basis after a &quot;?&quot; character and separated by &quot;,&quot;. These directives are per-directive, and it's possible to use a different cert for every listener.</p> </dd> 
<dt>--cert /path/to/cert</dt> 
<dd>The default TLS certificate for optional STARTTLS and IMAPS support if the &quot;cert&quot; option is not given with &quot;--listen&quot;. <p>If using systemd-compatible socket activation and a TCP listener on port 993 is inherited, it is automatically IMAPS when this option is given. When a listener on port 143 is inherited and this option is given, it automatically gets STARTTLS support.</p> </dd> 
<dt>--key /path/to/key</dt> 
<dd>The default private TLS certificate key for optional STARTTLS and IMAPS support if the &quot;key&quot; option is not given with &quot;--listen&quot;. The private key may be concatenated into the path used by &quot;--cert&quot;, in which case this option is not needed.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>&quot;public-inbox-imapd&quot; uses the same configuration knobs as <b>public-inbox-nntpd</b>(1), see <b>public-inbox-nntpd</b>(1) and <b>public-inbox-config</b>(5).</p>
<dl> 
<dt>publicinbox.&lt;name&gt;.newsgroup</dt> 
<dd>The newsgroup name maps to an IMAP folder name.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt;, and &lt;nntp://news.public-inbox.org/inbox.comp.mail.public-inbox.meta&gt;, &lt;nntp://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/inbox.comp.mail.public-inbox.meta&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-daemon</b>(8), <b>public-inbox-config</b>(5), <b>public-inbox-nntpd</b>(1)</p>

---
title: "lei-config(1)"
name: "lei-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-config/"
description: "lei-config – git-config wrapper for lei configuration file"
---

<p>lei-config – git-config wrapper for lei configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>lei config [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Call <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) with &quot;$XDG_CONFIG_HOME/lei/config&quot; as the configuration file. All &quot;OPTIONS&quot; are passed through, but those that override the configuration file are not permitted.</p>
<p>All &quot;imap&quot; and &quot;nntp&quot; options may be specified per-host or (if using git 2.26+) with wildcards:</p>

<pre>        [imap &quot;imap://*.onion&quot;]
                proxy = socks5h://127.0.0.1:9050
        [nntp &quot;nntp://example.com&quot;]
                proxy = socks5h://127.0.0.1:1080
</pre> <h3>VARIABLES</h3>
<dl> 
<dt>external.*</dt> 
<dd>Managed by <b>lei-add-external</b>(1) and <b>lei-forget-external</b>(1)</dd> 
<dt>imap.proxy</dt> 
 
<dt>nntp.proxy</dt> 
<dd>The &quot;socks5h://&quot; proxy address. Older versions of SOCKS may be supported if there is user demand.</dd> 
<dt>imap.starttls</dt> 
 
<dt>nntp.starttls</dt> 
<dd>Enable or disable STARTTLS on non-imaps:// and non-nntps:// hosts. By default, STARTTLS is enabled if available unless connecting to a Tor .onion or localhost.</dd> 
<dt>imap.compress</dt> 
 
<dt>nntp.compress</dt> 
<dd>Enable protocol-level compression. This may be incompatible or broken with some servers. <p>Note: Net::NNTP compression support is pending: &lt;https://rt.cpan.org/Ticket/Display.html?id=129967&gt;</p> </dd> 
<dt>imap.debug</dt> 
 
<dt>nntp.debug</dt> 
<dd>Enable debugging output of underlying IMAP and NNTP libraries, currently Mail::IMAPClient and Net::NNTP, respectively. If using imap.proxy or nntp.proxy point to a SOCKS proxy, debugging output for IO::Socket::Socks will be enabled, as well. <p>Disabling imap.compress may be required for readability.</p> </dd> 
<dt>imap.timeout</dt> 
 
<dt>nntp.timeout</dt> 
<dd>The read timeout for responses. <p>Default: 600 seconds (IMAP); 120 seconds (NNTP)</p> </dd> 
<dt>imap.fetchBatchSize</dt> 
<dd>Number of full messages to fetch at once. Larger values reduce network round trips at the cost of higher memory use, especially when retrieving large messages. <p>Small responses for IMAP flags are fetched at 10000 times this value.</p> <p>Default: 1</p> </dd> 
<dt>color.SLOT</dt> 
<dd>&quot;quoted&quot;, &quot;hdrdefault&quot;, &quot;status&quot;, &quot;attachment&quot; color slots are supported for the &quot;-f text&quot; and &quot;-f reply&quot; output formats of <b>lei-lcat</b>(1) and <b>lei-q</b>(1). <p>Any per-project .git/config, and global ~/.gitconfig files will also be parsed for diff coloring. git diff color slots (&quot;color.diff.SLOT&quot;) supported are &quot;new&quot;, &quot;old&quot;, &quot;meta&quot;, &quot;frag&quot;, &quot;func&quot;, and &quot;context&quot;.</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p>

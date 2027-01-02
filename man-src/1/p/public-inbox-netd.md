---
title: "public-inbox-netd(1)"
name: "public-inbox-netd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-netd/"
description: "public-inbox-netd – read-only network daemon for sharing public-inboxes"
---

<p>public-inbox-netd – read-only network daemon for sharing public-inboxes</p> <h2>SYNOPSIS</h2>
<pre><code>  public-inbox-netd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-netd provides a read-only multi-protocol (HTTP/IMAP/NNTP/POP3) daemon for public-inbox. It uses options and environment variables common to all <b>public-inbox-daemon</b>(8) implementations.</p>
<p>The default configuration will never require write access to the directory where the public-inbox is stored, so it may be run as a different user than the user running <b>public-inbox-watch</b>(1), <b>public-inbox-mda</b>(1), or <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</p> <h2>OPTIONS</h2>
<p>See common options in &quot;OPTIONS&quot; in <b>public-inbox-daemon</b>(8).</p>
<dl> 
<dt>-l PROTOCOL://ADDRESS/?cert=/path/to/cert,key=/path/to/key</dt> 
 
<dt>--listen PROTOCOL://ADDRESS/?cert=/path/to/cert,key=/path/to/key</dt> 
 
<dt>-l http://ADDRESS/?env.PI_CONFIG=/path/to/cfg,psgi=/path/to/app.psgi</dt> 
<dd>In addition to the normal &quot;-l&quot;/&quot;--listen&quot; switch described in <b>public-inbox-daemon</b>(8), the protocol prefix (e.g. &quot;nntp://&quot; or &quot;nntps://&quot;) may be specified to force a given protocol. <p>Environment variable overrides in effect during loading and reloading (SIGHUP) can be specified as &quot;env.NAME=VALUE&quot; for all protocols.</p> <p>HTTP(S) listeners may also specify &quot;psgi=&quot; to use a different &quot;.psgi&quot; file for each listener.</p> <p>&quot;err=/path/to/errors.log&quot; may be used to isolate error/debug output for a particular listener away from &quot;--stderr&quot;.</p> <p>Non-HTTP(S) listeners may also specify &quot;out=&quot; for logging to &quot;stdout&quot;. HTTP(S) users are encouraged to configure Plack::Middleware::AccessLog or Plack::Middleware::AccessLog::Timed, instead.</p> </dd> 
<dt>--cert /path/to/cert</dt> 
<dd>See <b>public-inbox-daemon</b>(1).</dd> 
<dt>--key /path/to/key</dt> 
<dd>See <b>public-inbox-daemon</b>(1).</dd>
</dl> <h2>CONFIGURATION</h2>
<p>These configuration knobs should be used in the <b>public-inbox-config</b>(5).</p>
<dl> 
<dt>publicinbox.&lt;name&gt;.newsgroup</dt> 
 
<dt>publicinbox.nntpserver</dt> 
 
<dt>publicinbox.pop3state</dt> 

</dl>
<p>See <b>public-inbox-config</b>(5) for documentation on them.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt;, and &lt;nntp://news.public-inbox.org/inbox.comp.mail.public-inbox.meta&gt;, &lt;nntp://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/inbox.comp.mail.public-inbox.meta&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-daemon</b>(8), <b>public-inbox-config</b>(5)</p>

---
title: "public-inbox-httpd(1)"
name: "public-inbox-httpd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-httpd/"
description: "public-inbox-httpd – PSGI server optimized for public-inbox"
---

<p>public-inbox-httpd – PSGI server optimized for public-inbox</p> <h2>SYNOPSIS</h2>
<pre><code>  public-inbox-httpd [OPTIONS] [/path/to/myapp.psgi]</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-httpd is a PSGI/Plack server supporting HTTP/1.1 and HTTP/1.0. It uses options and environment variables common to all <b>public-inbox-daemon</b>(8) implementations in addition to the PSGI file.</p>
<p>If a PSGI file is not specified, PublicInbox::WWW is loaded with a default middleware stack consisting of Plack::Middleware::ReverseProxy, and Plack::Middleware::Head</p>
<p>This may point to a PSGI file for supporting generic PSGI apps.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GIT_HTTP_MAX_REQUEST_BUFFER</dt> 
<dd>Shared with <b><a href="/docs/linux/man/1-git-http-backend/">git-http-backend</a></b>(1), this governs the maximum upload size of an HTTP request. <p>Default: 10m</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1), <b>public-inbox-daemon</b>(8), Plack</p>

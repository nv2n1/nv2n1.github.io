---
title: "public-inbox.cgi(1)"
name: "public-inbox-cgi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-cgi/"
description: "public-inbox.cgi – CGI wrapper for PublicInbox::WWW"
---

<p>public-inbox.cgi – CGI wrapper for PublicInbox::WWW</p> <h2>SYNOPSIS</h2>
<pre><code>You generally want to run public-inbox-httpd, instead</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox.cgi provides a CGI interface wrapper on top of the PSGI/Plack PublicInbox::WWW module. It is only provided for compatibility reasons and NOT recommended.</p>
<p>CGI with Perl is slow due to code loading overhead and web servers lack the scheduling fairness of <b>public-inbox-httpd</b>(1) for handling git clones and streaming large mbox downloads.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-httpd</b>(1), PublicInbox::WWW, <b>public-inbox-daemon</b>(8),</p>

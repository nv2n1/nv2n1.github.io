---
title: "PublicInbox::WWW(3)"
name: "publicinbox-www"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publicinbox-www/"
description: "PublicInbox::WWW – PSGI interface for public-inbox"
---

<p>PublicInbox::WWW – PSGI interface for public-inbox</p> <h2>SYNOPSIS</h2>
<p>In your .psgi file:</p><pre><code>        use PublicInbox::WWW;
        my $www = PublicInbox::WWW-&gt;new;
        builder {
                enable 'Head';
                mount '/inboxes' =&gt; sub { $www-&gt;call(@_) };
        };</code></pre><h2>DESCRIPTION</h2>
<p>The PSGI web interface for public-inbox.</p>
<p>Using this directly is not needed unless you wish to customize your public-inbox PSGI deployment or are using a PSGI server other than <b>public-inbox-httpd</b>(1).</p>
<p>While this PSGI application works with all PSGI/Plack web servers such as <b>starman</b>(1), <b>starlet</b>(1) or <b>twiggy</b>(1); PublicInbox::WWW takes advantage of currently-undocumented APIs of <b>public-inbox-httpd</b>(1) to improve fairness when serving large responses for thread views and git clones.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>Used to override the default &quot;~/.public-inbox/config&quot; value.</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;http://plackperl.org/&gt;, Plack, <b>public-inbox-httpd</b>(1)</p>

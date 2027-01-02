---
title: "Mail::Milter::Module::HeloUnqualified(3)"
name: "mail-milter-module-helounqualified"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-helounqualified/"
description: "Mail::Milter::Module::HeloUnqualified – milter to check for an unqualified HELO name"
---

<p>Mail::Milter::Module::HeloUnqualified – milter to check for an unqualified HELO name</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeloUnqualified;
    my $milter = new Mail::Milter::Module::HeloUnqualified([EXCEPT]);
    my $milter2 = &amp;HeloUnqualified([EXCEPT]); # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any domain name that HELOs without a dot, and which is not an IPv4/IPv6 literal. Whether or not the HELO value corresponds to the connecting host is not checked by this module.</p>
<p>If the EXCEPT argument is supplied, it should be a regex enclosed in a string which will be exempted from this check. Commonly, '^localhost' is excepted.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p>

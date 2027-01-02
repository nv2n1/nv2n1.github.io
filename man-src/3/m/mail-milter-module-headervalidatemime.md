---
title: "Mail::Milter::Module::HeaderValidateMIME(3)"
name: "mail-milter-module-headervalidatemime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-headervalidatemime/"
description: "Mail::Milter::Module::HeaderValidateMIME – enforce MIME header conformance"
---

<p>Mail::Milter::Module::HeaderValidateMIME – enforce MIME header conformance</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeaderValidateMIME;
    my $milter = new Mail::Milter::Module::HeaderValidateMIME();
    my $milter2 = &amp;HeaderValidateMIME; # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any message at the DATA stage that has one of the Content-Type: or MIME-Version: headers, but not the other. In the future, this module may enforce stricter MIME checks.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p>

---
title: "Mail::Milter::Module::HeloRawLiteral(3)"
name: "mail-milter-module-helorawliteral"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-helorawliteral/"
description: "Mail::Milter::Module::HeloRawLiteral – milter to check for an IP literal without brackets in HELO"
---

<p>Mail::Milter::Module::HeloRawLiteral – milter to check for an IP literal without brackets in HELO</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeloRawLiteral;
    my $milter = new Mail::Milter::Module::HeloRawLiteral();
    my $milter2 = &amp;HeloRawLiteral; # convenience</code></pre><h2>DESCRIPTION</h2>
<p>RFC2821:4.1.3 specifies that raw IP addresses may be used in HELO, but only if they are enclosed in [square brackets]. Spam engines sometimes forget the brackets, so this milter will catch them.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p>

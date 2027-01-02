---
title: "Email::Valid::Loose(3)"
name: "email-valid-loose"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-valid-loose/"
description: "Email::Valid::Loose – Email::Valid which allows dot before at mark"
---

<p>Email::Valid::Loose – Email::Valid which allows dot before at mark</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Valid::Loose;
  # same as Email::Valid
  my $addr     = 'read_rfc822.@docomo.ne.jp';
  my $is_valid = Email::Valid::Loose-&gt;address($addr);</code></pre><h2>DESCRIPTION</h2>
<p>Email::Valid::Loose is a subclass of Email::Valid, which allows . (dot) before @ (at-mark). It is invalid in RFC822, but is commonly used in some of mobile phone addresses in Japan (like docomo.ne.jp or jp-t.ne.jp).</p> <h2>IMPLEMENTATION</h2>
<p>This module overrides &quot;rfc822&quot; method in Email::Valid.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Email::Valid, Mail::Address::MobileJp</p>

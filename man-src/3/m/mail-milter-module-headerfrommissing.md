---
title: "Mail::Milter::Module::HeaderFromMissing(3)"
name: "mail-milter-module-headerfrommissing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-module-headerfrommissing/"
description: "Mail::Milter::Module::HeaderFromMissing – milter to reject messages missing a From: header"
---

<p>Mail::Milter::Module::HeaderFromMissing – milter to reject messages missing a From: header</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Module::HeaderFromMissing;
    my $milter = new Mail::Milter::Module::HeaderFromMissing();
    my $milter2 = &amp;HeaderFromMissing; # convenience</code></pre><h2>DESCRIPTION</h2>
<p>This milter module rejects any message at the DATA stage that is missing the From: header. This header should never be absent on any message, even if that message is missing Date: or Subject:.</p> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter::Object</p>

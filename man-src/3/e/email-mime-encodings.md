---
title: "Email::MIME::Encodings(3)"
name: "email-mime-encodings"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-encodings/"
description: "Email::MIME::Encodings – A unified interface to MIME encoding and decoding"
---

<p>Email::MIME::Encodings – A unified interface to MIME encoding and decoding</p> <h2>VERSION</h2>
<p>version 1.317</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::MIME::Encodings;
  my $encoded = Email::MIME::Encodings::encode(base64 =&gt; $body);
  my $decoded = Email::MIME::Encodings::decode(base64 =&gt; $encoded);</code></pre><p>If a third argument is given, it is the encoding to which to fall back. If no valid codec can be found (considering both the first and third arguments) then an exception is raised.</p><h2>DESCRIPTION</h2>
<p>This module simply wraps &quot;MIME::Base64&quot; and &quot;MIME::QuotedPrint&quot; so that you can throw the contents of a &quot;Content-Transfer-Encoding&quot; header at some text and have the right thing happen.</p>
<p>&quot;MIME::Base64&quot;, &quot;MIME::QuotedPrint&quot;, &quot;Email::MIME&quot;.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Simon Cozens &lt;simon@cpan.org&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens and Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

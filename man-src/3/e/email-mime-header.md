---
title: "Email::MIME::Header(3)"
name: "email-mime-header"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-mime-header/"
description: "Email::MIME::Header – the header of a MIME message"
---

<p>Email::MIME::Header – the header of a MIME message</p> <h2>VERSION</h2>
<p>version 1.954</p> <h2>DESCRIPTION</h2>
<p>This object behaves like a standard Email::Simple header, with the following changes:</p>
<ul> <li>the &quot;header&quot; method automatically decodes encoded headers if possible</li> <li>the &quot;header_as_obj&quot; method returns an object representation of the header value</li> <li>the &quot;header_raw&quot; method returns the raw header; (read only for now)</li> <li>stringification uses &quot;header_raw&quot; rather than &quot;header&quot;</li>
</ul>
<p>Note that &quot;header_set&quot; does not do encoding for you, and expects an encoded header. Thus, &quot;header_set&quot; round-trips with &quot;header_raw&quot;, not &quot;header&quot;! Be sure to properly encode your headers with &quot;Encode::encode('MIME-Header', $value)&quot; before passing them to &quot;header_set&quot;. And be sure to use minimal version 2.83 of Encode module due to bugs in MIME-Header.</p>
<p>Alternately, if you have Unicode (character) strings to set in headers, use the &quot;header_str_set&quot; method.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li> <li>Simon Cozens &lt;simon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens and Casey West.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

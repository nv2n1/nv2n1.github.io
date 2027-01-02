---
title: "Pod::Weaver::Section::Legal(3)"
name: "pod-weaver-section-legal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-legal/"
description: "Pod::Weaver::Section::Legal – a section for the copyright and license"
---

<p>Pod::Weaver::Section::Legal – a section for the copyright and license</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section plugin will produce a hunk of Pod giving the copyright and license information for the document, like this:</p>

<pre>  =head1 COPYRIGHT AND LICENSE
  This document is copyright (C) 1991, Ricardo Signes.
  This document is available under the blah blah blah.
</pre>
<p>This plugin will do nothing if no &quot;license&quot; input parameter is available. The &quot;license&quot; is expected to be a Software::License object.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>license_file</h3>
<p>Specify the name of the license file and an extra line of text will be added telling users to check the file for the full text of the license.</p>
<p>Defaults to none.</p> <h3>header</h3>
<p>The title of the header to be added. (default: &quot;COPYRIGHT AND LICENSE&quot;)</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Pod::Weaver::Section::Name(3)"
name: "pod-weaver-section-name"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-name/"
description: "Pod::Weaver::Section::Name – add a NAME section with abstract (for your Perl module)"
---

<p>Pod::Weaver::Section::Name – add a NAME section with abstract (for your Perl module)</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section plugin will produce a hunk of Pod giving the name of the document as well as an abstract, like this:</p>

<pre>  =head1 NAME
  Some::Document - a document for some
</pre>
<p>It will determine the name and abstract by inspecting the &quot;ppi_document&quot; which must be given. It looks for comments in the form:</p>

<pre>  # ABSTRACT: a document for some
  # PODNAME: Some::Package::Name
</pre>
<p>If no &quot;PODNAME&quot; comment is present, but a package declaration can be found, the package name will be used as the document name.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>header</h3>
<p>The title of the header to be added. (default: &quot;NAME&quot;)</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

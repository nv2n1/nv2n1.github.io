---
title: "Pod::Weaver::Section::Bugs(3)"
name: "pod-weaver-section-bugs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-section-bugs/"
description: "Pod::Weaver::Section::Bugs – a section for bugtracker info"
---

<p>Pod::Weaver::Section::Bugs – a section for bugtracker info</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This section plugin will produce a hunk of Pod giving bug reporting information for the document, like this:</p>

<pre>  =head1 BUGS
  Please report any bugs or feature requests on the bugtracker website
  http://rt.cpan.org/Dist/Display.html?Queue=Pod-Weaver
  When submitting a bug or request, please include a test-file or a
  patch to an existing test-file that illustrates the bug or desired
  feature.
</pre>
<p>This plugin requires a &quot;distmeta&quot; parameter containing a hash reference of CPAN::Meta::Spec distribution metadata and at least one of one of the parameters &quot;web&quot; or &quot;mailto&quot; defined in &quot;$meta-&gt;{resources}{bugtracker}&quot;.</p> <h3>Using Pod::Weaver::Section::Bugs with Dist::Zilla</h3>
<p>When the PodWeaver plugin is used, the &quot;distmeta&quot; parameter comes from the dist's distmeta data. Since this section is skipped when no bugtracker data is in the distmeta, you'll need to make sure it's there. A number of plugins set this data up automatically. To manually configure your bugtracker data, you can add something like the following to &quot;dist.ini&quot;:</p>

<pre>  [MetaResources]
  bugtracker.web = http://rt.cpan.org/NoAuth/Bugs.html?Dist=Pod-Weaver-Example
  bugtracker.mailto = bug-pod-weaver-example@rt.cpan.org
  ; Perhaps add repository stuff here:
  repository.url =
  repository.web =
  repository.type =
  [PodWeaver]
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>header</h3>
<p>The title of the header to be added. (default: &quot;BUGS&quot;)</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

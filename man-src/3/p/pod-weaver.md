---
title: "Pod::Weaver(3)"
name: "pod-weaver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver/"
description: "Pod::Weaver – weave together a Pod document from an outline"
---

<p>Pod::Weaver – weave together a Pod document from an outline</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>SYNOPSIS</h2>
<pre><code>  my $weaver = Pod::Weaver-&gt;new_with_default_config;
  my $document = $weaver-&gt;weave_document({
    pod_document =&gt; $pod_elemental_document,
    ppi_document =&gt; $ppi_document,
    license  =&gt; $software_license,
    version  =&gt; $version_string,
    authors  =&gt; \@author_names,
  })</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Weaver is a system for building Pod documents from templates. It doesn't perform simple text substitution, but instead builds a Pod::Elemental::Document. Its plugins sketch out a series of sections that will be produced based on an existing Pod document or other provided information.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>logger</h3>
<p>This attribute stores the logger, which must provide a log method. The weaver's log method delegates to the logger's log method.</p> <h3>plugins</h3>
<p>This attribute is an arrayref of objects that can perform the Pod::Weaver::Role::Plugin role. In general, its contents are found through the &quot;plugins_with&quot; method.</p> <h2>METHODS</h2> <h3>plugins_with</h3>
<pre>  my $plugins_array_ref = $weaver-&gt;plugins_with('-Section');
</pre>
<p>This method will return an arrayref of plugins that perform the given role, in the order of their registration. If the role name begins with a hyphen, the method will prepend &quot;Pod::Weaver::Role::&quot;.</p> <h3>weave_document</h3>
<pre>  my $document = $weaver-&gt;weave_document(\%input);
</pre>
<p>This is the most important method in Pod::Weaver. Given a set of input parameters, it will weave a new document. Different section plugins will expect different input parameters to be present, but some common ones include:</p>

<pre>  pod_document - a Pod::Elemental::Document for the original Pod document
  ppi_document - a PPI document for the source of the module being documented
  license      - a Software::License object for the source module's license
  version      - a version (string) to use in produced documentation
</pre>
<p>The &quot;pod_document&quot; should have gone through a Pod5 transformer, and should probably have had its &quot;=head1&quot; elements nested.</p>
<p>The method will return a new Pod::Elemental::Document. The input documents may be destructively altered during the weaving process. If they should be untouched, pass in copies.</p> <h3>new_with_default_config</h3>
<p>This method returns a new Pod::Weaver with a stock configuration by using only Pod::Weaver::PluginBundle::Default.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Peters &lt;lxp@cpan.org&gt;</li> <li>Apocalypse &lt;perl@0ne.us&gt;</li> <li>Blabos de Blebe &lt;blabos@cpan.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Christopher J. Madsen &lt;perl@cjmweb.net&gt;</li> <li>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</li> <li>Dave Houston &lt;dave.houston@gmail.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Miguel Susano Pinto &lt;carandraug+dev@gmail.com&gt;</li> <li>David Zurborg &lt;post@david-zurb.org&gt;</li> <li>Doug Bell &lt;doug@preaction.me&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt;</li> <li>Joshua Keroes &lt;joshua.keroes@integratelecom.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Kivanc Yazan &lt;kyzn@cpan.org&gt;</li> <li>Marcel Gruenauer &lt;hanekomu@gmail.com&gt;</li> <li>Randy Stauner &lt;randy@magnificent-tears.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Sam Graham &lt;git@illusori.co.uk&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

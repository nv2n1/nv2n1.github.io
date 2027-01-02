---
title: "XML::SemanticDiff::BasicHandler(3)"
name: "xml-semanticdiff-basichandler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-semanticdiff-basichandler/"
description: "XML::SemanticDiff::BasicHandler – Default handler class for XML::SemanticDiff"
---

<p>XML::SemanticDiff::BasicHandler – Default handler class for XML::SemanticDiff</p> <h2>VERSION</h2>
<p>version 1.0007</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SemanticDiff;
  my $diff = XML::SemanticDiff-&gt;new();
  foreach my $change ($diff-&gt;compare($file, $file2)) {
      print "$change-&gt;{message} in context $change-&gt;{context}\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the default event handler for XML::SemanticDiff. It implements nothing useful apart from the parent class and should never be used directly.</p>
<p>Please run perldoc XML::SemanticDiff for more information.</p> <h2>VERSION</h2>
<p>version 1.0007</p> <h2>IMPLEMENTED METHODS (FOR INTERNAL USE)</h2> <h3>new =head2 rogue_element =head2 missing_element =head2 element_value =head2 rogue_attribute =head2 missing_attribute =head2 attribute_value =head2 namespace_uri =head2 parent_and_name</h3> <h2>AUTHOR</h2>
<p>Kip Hampton khampton@totalcinema.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Kip Hampton. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::SemanticDiff</p> <h2>AUTHORS</h2>
<ul> <li>Shlomi Fish &lt;shlomif@cpan.org&gt;</li> <li>Chris Prather &lt;chris.prather@tamarou.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Kip Hampton.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-XML-SemanticDiff/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc XML::SemanticDiff::BasicHandler
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/XML-SemanticDiff&gt;</p> </li> <li>Search CPAN <p>The default CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://search.cpan.org/dist/XML-SemanticDiff&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=XML-SemanticDiff&gt;</p> </li> <li>AnnoCPAN <p>The AnnoCPAN is a website that allows community annotations of Perl module documentation.</p> <p>&lt;http://annocpan.org/dist/XML-SemanticDiff&gt;</p> </li> <li>CPAN Ratings <p>The CPAN Ratings is a website that allows community ratings and reviews of Perl modules.</p> <p>&lt;http://cpanratings.perl.org/d/XML-SemanticDiff&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/X/XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=XML::SemanticDiff&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-xml-semanticdiff at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=XML-SemanticDiff&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-XML-SemanticDiff&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-XML-SemanticDiff.git
</pre>

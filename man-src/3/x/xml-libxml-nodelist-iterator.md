---
title: "XML::LibXML::NodeList::Iterator(3)"
name: "xml-libxml-nodelist-iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-nodelist-iterator/"
description: "XML::LibXML::NodeList::Iterator – Iteration Class for XML::LibXML XPath results"
---

<p>XML::LibXML::NodeList::Iterator – Iteration Class for XML::LibXML XPath results</p> <h2>VERSION</h2>
<p>version 1.06</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  use XML::LibXML::NodeList::Iterator;
  my $doc = XML::LibXML-&gt;new-&gt;parse_string( $somedata );
  my $nodelist = $doc-&gt;findnodes( $somexpathquery );
  my $iter= XML::LibXML::NodeList::Iterator-&gt;new( $nodelist );
  # more control on the flow
  while ( $iter-&gt;nextNode ) {
      # do something
  }
  # operate on the entire tree
  $iter-&gt;iterate( \&amp;operate );</code></pre><h2>DESCRIPTION</h2>
<p>XML::LibXML::NodeList::Iterator is very similar to XML::LibXML::Iterator, but it does not iterate on the tree structure but on a XML::LibXML::NodeList object. Because XML::LibXML::NodeList is basically an array the functionality of XML::LibXML::NodeList::Iterator is more restircted to stepwise foreward and backward than XML::LibXML::Iterator is.</p> <h2>METHODS</h2>
<ul> <li>accept_node</li> <li>add_filter</li> <li>current</li> <li>first</li> <li>index</li> <li>iterate</li> <li>last</li> <li>new</li> <li>next</li> <li>nextNode</li> <li>previous</li> <li>previousNode</li> <li>set_filter</li>
</ul> <h2>SEE ALSO</h2>
<p>XML::LibXML::NodeList, XML::NodeFilter, XML::LibXML::Iterator</p> <h2>AUTHOR</h2>
<p>Christian Glahn, &lt;phish@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) 2002-2007, Christian Glahn. All rights reserved.</p>
<p>This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/XML-LibXML-Iterator&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=XML-LibXML-Iterator&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/XML-LibXML-Iterator&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/X/XML-LibXML-Iterator&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=XML-LibXML-Iterator&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=XML::LibXML::Iterator&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-xml-libxml-iterator at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=XML-LibXML-Iterator&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/xml-libxml-iterator&gt;</p>

<pre>  git clone git://github.com/shlomif/xml-libxml-iterator.git
</pre> <h2>AUTHOR</h2>
<p>unknown</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/xml-libxml-iterator/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by unknown.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

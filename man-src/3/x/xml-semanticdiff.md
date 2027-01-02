---
title: "XML::SemanticDiff(3)"
name: "xml-semanticdiff"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-semanticdiff/"
description: "XML::SemanticDiff – Perl extension for comparing XML documents."
---

<p>XML::SemanticDiff – Perl extension for comparing XML documents.</p> <h2>VERSION</h2>
<p>version 1.0007</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SemanticDiff;
  my $diff = XML::SemanticDiff-&gt;new();
  foreach my $change ($diff-&gt;compare($file, $file2)) {
      print "$change-&gt;{message} in context $change-&gt;{context}\n";
  }
  # or, if you want line numbers:
  my $diff = XML::SemanticDiff-&gt;new(keeplinenums =&gt; 1);
  foreach my $change ($diff-&gt;compare($file, $file2)) {
      print "$change-&gt;{message} (between lines $change-&gt;{startline} and $change-&gt;{endline})\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>XML::SematicDiff provides a way to compare the contents and structure of two XML documents. By default, it returns a list of hashrefs where each hashref describes a single difference between the two docs.</p> <h2>VERSION</h2>
<p>version 1.0007</p> <h2>METHODS</h2> <h3>$obj-&gt;new([%options])</h3>
<p>Ye olde object constructor.</p>
<p>The <b>new()</b> method recognizes the following options:</p>
<ul> <li>keeplinenums <p>When this option is enabled XML::SemanticDiff will add the 'startline' and 'endline' properties (containing the line numbers for the reported element's start tag and end tag) to each warning. For attribute events these numbers reflect the start and end tags of the element which contains that attribute.</p> </li> <li>keepdata <p>When this option is enabled XML::SemanticDiff will add the 'old_value' and 'new_value' properties to each warning. These properties contain, surprisingly, the old and new values for the element or attribute being reported.</p> <p>In the case of missing elements or attributes (those in the first document, not in the second) only the 'old_value' property will be defined. Similarly, in the case of rogue elements or attributes (those in the second document but not in the first) only the 'new_value' property will be defined.</p> <p>Note that using this option will greatly increase the amount of memory used by your application.</p> </li> <li>diffhandler <p>Taking a blessed object as it's sole argument, this option provides a way to hook the basic semantic diff engine into your own custom handler class.</p> <p>Please see the section on 'CUSTOM HANDLERS' below.</p> </li> <li>ignorexpath <p>This option takes array of strings as argument. Strings are interpreted as simple xpath expressions. Nodes matching these expressions are ignored during comparison. All xpath expressions should be absolute (start with '/').</p> <p>Current implementation ignores namespaces during comparison.</p> </li>
</ul> <h3>@results = $differ-&gt;compare($xml1, $xml2)</h3>
<p>Compares the XMLs $xml1 and $xml2 . $xml1 and $xml2 can be:</p>
<ul> <li>filenames <p>This will be considered if it is a string that does not contain newlines and exists in the filesystem.</p> </li> <li>the XML text itself. <p>This will be considered if it's any kind of string.</p> </li> <li>the results of <b>read_xml()</b>. (see below) <p>This will be considered if it's a hash reference.</p> </li>
</ul> <h3>my $doc = read_xml($xml_location)</h3>
<p>This will read the XML, process it for comparison and return it. See <b>compare()</b> for how it is determined.</p> <h2>CUSTOM HANDLERS</h2>
<p>Internally, XML::SemanticDiff uses an event-based model somewhat reminiscent of SAX where the various 'semantic diff events' are handed off to a separate handler class to cope with the details. For most general cases where the user only cares about reporting the differences between two docs, the default handler, XML::SemanticDiff::BasicHandler, will probably suffice. However, it is often desirable to add side-effects to the diff process (updating datastores, widget callbacks, etc.) and a custom handler allows you to be creative with what to do about differences between two XML documents and how those differences are reported back to the application through the <b>compare()</b> method.</p> <h2>HANDLER METHODS</h2>
<p>The following is a list of handler methods that can be used for your custom diff-handler class.</p> <h3>init($self, $diff_obj)</h3>
<p>The &quot;init&quot; method is called immediately before the the two document HASHes are compared. The blessed XML::SemanticDiff object is passed as the sole argument, so any values that you wish to pass from your application to your custom handler can safely be added to the call to XML::SemanticDiff's constructor method.</p> <h3>rogue_element($self, $element_name, $todoc_element_properties)</h3>
<p>The &quot;rogue_element&quot; method handles those cases where a given element exists in the to-file but not in the from-file.</p> <h3>missing_element($self, $element_name, $fromdoc_element_properties)</h3>
<p>The &quot;missing_element&quot; method handles those cases where a given element exists in the from-file but not in the to-file.</p> <h3>element_value($self, $element, $to_element_properties, $fromdoc_element_properties)</h3>
<p>The &quot;element_value&quot; method handles those cases where the text data differs between two elements that have the same name, namespace URI, and are at the same location in the document tree. Note that all whitespace is normalized and the text from mixed-content elements (those containing both text and child elements mixed together) is aggregated down to a single value.</p> <h3>namespace_uri($self, $element, $todoc_element_properties, $fromdoc_element_properties)</h3>
<p>The &quot;namespace_uri&quot; method handles case where the XML namespace URI differs between a given element in the two documents. Note that the namespace URI is checked, not the element prefixes since &lt;foo:element/&gt; &lt;bar:element/&gt; and &lt;element/&gt; are all considered equivalent as long as they are bound to the same namespace URI.</p> <h3>rogue_attribute($self, $attr_name, $element, $todoc_element_properties)</h3>
<p>The &quot;rogue_attribute&quot; method handles those cases where an attribute exists in a given element the to-file but not in the from-file.</p> <h3>missing_attribute($self, $attr_name, $element, $todoc_element_properties, $fromdoc_element_properties)</h3>
<p>The &quot;missing_attribute&quot; method handles those cases where an attribute exists in a given element exists in the from-file but not in the to-file.</p> <h3>attribute_value($self, $attr_name, $element, $todoc_element_properties, $fromdoc_element_properties)</h3>
<p>The &quot;attribute_value&quot; method handles those cases where the value of an attribute varies between the same element in both documents.</p> <h3>final($self, $diff_obj)</h3>
<p>The &quot;final&quot; method is called immediately after the two document HASHes are compared. Like the &quot;init&quot; handler, it is passed a copy of the XML::SemanticDiff object as it's sole argument.</p>
<p>Note that if a given method is not implemented in your custom handler class, XML::SemanticDiff will not complain; but it means that all of those events will be silently ignored. Consider yourself warned.</p> <h2>AUTHOR</h2>
<p>Originally by Kip Hampton, khampton@totalcinema.com .</p>
<p>Further Maintained by Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 Kip Hampton. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Shlomi Fish hereby disclaims any implicit or explicit copyrights on this software.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>AUTHORS</h2>
<ul> <li>Shlomi Fish &lt;shlomif@cpan.org&gt;</li> <li>Chris Prather &lt;chris.prather@tamarou.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Kip Hampton.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-XML-SemanticDiff/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc XML::SemanticDiff
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/XML-SemanticDiff&gt;</p> </li> <li>Search CPAN <p>The default CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://search.cpan.org/dist/XML-SemanticDiff&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=XML-SemanticDiff&gt;</p> </li> <li>AnnoCPAN <p>The AnnoCPAN is a website that allows community annotations of Perl module documentation.</p> <p>&lt;http://annocpan.org/dist/XML-SemanticDiff&gt;</p> </li> <li>CPAN Ratings <p>The CPAN Ratings is a website that allows community ratings and reviews of Perl modules.</p> <p>&lt;http://cpanratings.perl.org/d/XML-SemanticDiff&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/X/XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=XML-SemanticDiff&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=XML::SemanticDiff&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-xml-semanticdiff at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=XML-SemanticDiff&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-XML-SemanticDiff&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-XML-SemanticDiff.git
</pre>

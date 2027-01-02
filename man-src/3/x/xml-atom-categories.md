---
title: "XML::Atom::Categories(3)"
name: "xml-atom-categories"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-categories/"
description: "XML::Atom::Categories – Atom Category Document object"
---

<p>XML::Atom::Categories – Atom Category Document object</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Atom::Service;
  my $category = XML::Atom::Category-&gt;new;
  $category-&gt;term('joke');
  $category-&gt;scheme('http://example.org/extra-cats/');
  my $categories = XML::Atom::Categories-&gt;new;
  $categories-&gt;add_category($category);
  my $xml = $categories-&gt;as_xml;
  # Get a list of the category elements.
  my @category = $categories-&gt;category;</code></pre><h2>DESCRIPTION</h2>
<p>Category Documents contain lists of categories described using the &quot;atom:category&quot; element from the Atom Syndication Format [RFC4287].</p>
<p>The Category Document is defined in &quot;The Atom Publishing Protocol,&quot; IETF Internet-Draft.</p> <h2>METHODS</h2> <h3>XML::Atom::Categories-&gt;new([ $stream ])</h3>
<p>Creates a new Category Document object, and if $stream is supplied, fills it with the data specified by $stream.</p>
<p>Automatically handles autodiscovery if $stream is a URI (see below).</p>
<p>Returns the new XML::Atom::Categories object. On failure, returns &quot;undef&quot;.</p>
<p>$stream can be any one of the following:</p>
<ul> <li>Reference to a scalar <p>This is treated as the XML body of the Category Document.</p> </li> <li>Scalar <p>This is treated as the name of a file containing the Category Document XML.</p> </li> <li>Filehandle <p>This is treated as an open filehandle from which the Category Document XML can be read.</p> </li> <li>URI object <p>This is treated as a URI, and the Category Document XML will be retrieved from the URI.</p> </li>
</ul> <h3>$categories-&gt;categoryk([ $category ])</h3>
<p>If called in scalar context, returns an XML::Atom::Category object corresponding to the first &quot;app:category&quot; element found in the Category Document.</p>
<p>If called in list context, returns a list of XML::Atom::Category objects corresponding to all of the &quot;app:category&quot; elements found in the Service Document.</p> <h3>$service-&gt;add_category($category)</h3>
<p>Adds the category $category, which must be an XML::Atom::Category object, to the Service Document as a new &quot;app:category&quot; element. For example:</p>

<pre>    my $category = XML::Atom::Category-&gt;new;
    $category-&gt;term('joke');
    $categories-&gt;add_category($category);
</pre> <h3>$categories-&gt;fixed</h3> <h3>$categories-&gt;scheme</h3> <h3>$categories-&gt;href</h3> <h3>$categories-&gt;element_name</h3> <h3>$categories-&gt;element_ns</h3> <h2>SEE ALSO</h2>
<p>XML::Atom XML::Atom::Service Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

---
title: "XML::Atom::Service(3)"
name: "xml-atom-service"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-service/"
description: "XML::Atom::Service – Atom Service Document object"
---

<p>XML::Atom::Service – Atom Service Document object</p> <h2>COMPATIBILITY ISSUES</h2>
<p>XML::Atom::Service has <b>changed the default namespace</b> since v0.15.0. The new namespaces are 'http://www.w3.org/2005/Atom' and 'http://www.w3.org/2007/app'.</p>
<p>See NAMESPACES in details.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Atom::Service;
  my $category = XML::Atom::Category-&gt;new;
  $category-&gt;term('joke');
  $category-&gt;scheme('http://example.org/extra-cats/');
  my $categories = XML::Atom::Categories-&gt;new;
  $categories-&gt;add_category($category);
  my $collection = XML::Atom::Collection-&gt;new;
  $collection-&gt;href('http://example.org/reilly/main');
  $collection-&gt;title('My Blog Entries');
  $collection-&gt;add_accept('application/atom+xml;type=entry');
  $collection-&gt;add_categories($categories);
  my $workspace = XML::Atom::Workspace-&gt;new;
  $workspace-&gt;title('Main Site');
  $workspace-&gt;add_collection($collection);
  my $service = XML::Atom::Service-&gt;new;
  $service-&gt;add_workspace($workspace);
  my $xml = $service-&gt;as_xml;
  # Get lists of the workspace, collection, and categories elements
  my @workspace = $service-&gt;workspaces;
  my @collection = $workspace[0]-&gt;collections;
  my @categories = $collection[0]-&gt;categories;</code></pre><h2>DESCRIPTION</h2>
<p>The Atom Publishing Protocol (Atompub) is a protocol for publishing and editing Web resources described at &lt;http://www.ietf.org/internet-drafts/draft-ietf-atompub-protocol-17.txt&gt;.</p>
<p>XML::Atom::Service is an Service Document implementation. In the Atom Publishing Protocol, a client needs to first discover the capabilities and locations of Collections. The Service Document is designed to support this discovery process. The document describes the location and capabilities of Collections.</p>
<p>The Atom Publishing Protocol introduces some new XML elements, such as <i>app:edited</i> and <i>app:draft</i>, which are imported into XML::Atom. See XML::Atom::Atompub in detail.</p>
<p>This module was tested in InteropTokyo2007 &lt;http://intertwingly.net/wiki/pie/July2007InteropTokyo&gt;, and interoperated with other implementations.</p> <h2>METHODS</h2> <h3>XML::Atom::Service-&gt;new([ $stream ])</h3>
<p>Creates a new Service Document object, and if $stream is supplied, fills it with the data specified by $stream.</p>
<p>Automatically handles autodiscovery if $stream is a URI (see below).</p>
<p>Returns the new XML::Atom::Service object. On failure, returns &quot;undef&quot;.</p>
<p>$stream can be any one of the following:</p>
<ul> <li>Reference to a scalar <p>This is treated as the XML body of the Service Document.</p> </li> <li>Scalar <p>This is treated as the name of a file containing the Service Document XML.</p> </li> <li>Filehandle <p>This is treated as an open filehandle from which the Service Document XML can be read.</p> </li> <li>URI object <p>This is treated as a URI, and the Service Document XML will be retrieved from the URI.</p> </li>
</ul> <h3>$service-&gt;workspace</h3>
<p>If called in scalar context, returns an XML::Atom::Workspace object corresponding to the first &quot;app:workspace&quot; element found in the Service Document.</p>
<p>If called in list context, returns a list of XML::Atom::Workspace objects corresponding to all of the app:workspace elements found in the Service Document.</p> <h3>$service-&gt;add_workspace($workspace)</h3>
<p>Adds the workspace $workspace, which must be an XML::Atom::Workspace object, to the Service Document as a new app:workspace element. For example:</p>

<pre>    my $workspace = XML::Atom::Workspace-&gt;new;
    $workspace-&gt;title('Foo Bar');
    $service-&gt;add_workspace($workspace);
</pre> <h3>$service-&gt;element_name</h3> <h3>$service-&gt;element_ns</h3> <h2>NAMESPACES</h2>
<p>By default, XML::Atom::Service will create entities using the new Atom namespaces, 'http://www.w3.org/2005/Atom' and 'http://www.w3.org/2007/app'. In order to use old ones, you can set them by setting global variables like:</p>

<pre>  use XML::Atom;
  use XML::Atom::Service;
  $XML::Atom::DefaultVersion = '0.3';   # 'http://purl.org/atom/ns#'
  $XML::Atom::Service::DefaultNamespace = 'http://purl.org/atom/app#';
</pre> <h2>SEE ALSO</h2>
<p>XML::Atom Atompub Catalyst::Controller::Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

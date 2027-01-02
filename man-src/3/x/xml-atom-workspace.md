---
title: "XML::Atom::Workspace(3)"
name: "xml-atom-workspace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-workspace/"
description: "XML::Atom::Workspace – Workspace object"
---

<p>XML::Atom::Workspace – Workspace object</p> <h2>SYNOPSIS</h2>
<pre><code>  my $categories = XML::Atom::Categories-&gt;new;
  $categories-&gt;href('http://example.com/cats/forMain.cats');
  $categories-&gt;add_category($category);
  my $collection = XML::Atom::Collection-&gt;new;
  $collection-&gt;href('http://example.org/reilly/main');
  $collection-&gt;title('My Blog Entries');
  $collection-&gt;categories($categories);
  my $workspace = XML::Atom::Workspace-&gt;new;
  $workspace-&gt;title('Main Site');
  $workspace-&gt;add_collection($collection);
  # Get lists of the collection and categories elements
  my @collection = $workspace-&gt;collections;
  my @categories = $collection[0]-&gt;categories;</code></pre><h2>METHODS</h2> <h3>XML::Atom::Workspace-&gt;new</h3> <h3>$workspace-&gt;title</h3> <h3>$workspace-&gt;collection</h3> <h3>$workspace-&gt;add_collection</h3> <h3>$workspace-&gt;element_name</h3> <h3>$workspace-&gt;element_ns</h3> <h2>SEE ALSO</h2>
<p>XML::Atom XML::Atom::Service</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

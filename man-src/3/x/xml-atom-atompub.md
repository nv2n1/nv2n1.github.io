---
title: "XML::Atom::Atompub(3)"
name: "xml-atom-atompub"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-atom-atompub/"
description: "XML::Atom::Atompub – Extensions of XML::Atom for the Atom Publishing Protocol"
---

<p>XML::Atom::Atompub – Extensions of XML::Atom for the Atom Publishing Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Atom::Entry;
  use XML::Atom::Feed;
  use XML::Atom::Atompub;
  my $entry = XML::Atom::Entry-&gt;new;
  # &lt;app:edited&gt;2007-01-01T00:00:00Z&lt;/app:edited&gt;
  $entry-&gt;edited('2007-01-01T00:00:00Z');
  # &lt;app:control&gt;&lt;app:draft&gt;yes&lt;/app:draft&gt;&lt;/app:control&gt;
  my $control = XML::Atom::Control-&gt;new;
  $control-&gt;draft('yes');
  $entry-&gt;control($control);
  # &lt;content type="image/png" src="http://example.com/foo.png"/&gt;
  my $content = XML::Atom::Content-&gt;new;
  $content-&gt;type('image/png');
  $content-&gt;src('http://example.com/foo.png');
  $entry-&gt;content($content);
  # &lt;link rel="alternate" href="http://example.com/foo.html"/&gt;
  $entry-&gt;alternate_link('http://example.com/foo.html');
  my $feed = XML::Atom::Feed-&gt;new;
  # &lt;link rel="self" href="http://example.com"/&gt;
  $feed-&gt;self_link('http://example.com');</code></pre><h2>METHODS of XML::Atom</h2>
<p>Some elements are introduced by the Atom Publishing Protocol, which are imported into XML::Atom by this module.</p> <h3>$entry-&gt;control([ $control ])</h3>
<p>Returns an XML::Atom::Control object representing the control of the Entry, or &quot;undef&quot; if there is no control.</p>
<p>If $control is supplied, it should be an XML::Atom::Control object representing the control. For example:</p>

<pre>    my $control = XML::Atom::Control-&gt;new;
    $control-&gt;draft('yes');
    $entry-&gt;control($control);
</pre> <h3>$entry-&gt;edited([ $edited ])</h3>
<p>Returns an <i>atom:edited</i> element.</p>
<p>If $edited is given, sets the <i>atom:edited</i> element.</p> <h3>$content-&gt;src([ $src ])</h3>
<p>Returns a value of <i>src</i> attribute in <i>atom:content</i> element.</p>
<p>If $src is given, the <i>src</i> attribute is added.</p> <h3>$atom-&gt;alternate_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>alternate</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>alternate</i> is added.</p> <h3>$atom-&gt;self_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>self</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>self</i> is added.</p> <h3>$atom-&gt;edit_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>edit</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>edit</i> is added.</p> <h3>$atom-&gt;edit_media_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>edit-media</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>edit-media</i> is added.</p> <h3>$atom-&gt;related_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>related</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>related</i> is added.</p> <h3>$atom-&gt;enclosure_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>enclosure</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>enclosure</i> is added.</p> <h3>$atom-&gt;via_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>via</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>via</i> is added.</p> <h3>$atom-&gt;first_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>first</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>first</i> is added.</p> <h3>$atom-&gt;previous_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>previous</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>previous</i> is added.</p> <h3>$atom-&gt;next_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>next</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>next</i> is added.</p> <h3>$atom-&gt;last_link([ $href ])</h3>
<p>Returns a value of <i>href</i> attribute in <i>atom:link</i> element with a link relation of <i>last</i>.</p>
<p>If $href is given, an <i>atom:link</i> element with a link relation of <i>last</i> is added.</p> <h2>SEE ALSO</h2>
<p>XML::Atom XML::Atom::Service</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

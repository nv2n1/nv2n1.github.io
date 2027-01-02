---
title: "Atompub::MediaType(3)"
name: "atompub-mediatype"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atompub-mediatype/"
description: "Atompub::MediaType – a media type object for the Atom Publishing Protocol"
---

<p>Atompub::MediaType – a media type object for the Atom Publishing Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    use Atompub::MediaType qw(media_type);
    my $type = media_type('image/png');
    "$type";                        # 'image/png'
    $type-&gt;type;                    # 'image'
    $type-&gt;subtype;                 # 'png'
    $type-&gt;extension;               # 'png'
    $type-&gt;is_a('image/*');         # true
    $type-&gt;is_a('image/gif');       # false
    my $type = media_type('entry');
    "$type";                        # 'application/atom+xml;type=entry'
    $type-&gt;type;                    # 'application'
    $type-&gt;subtype;                 # 'atom+xml'
    $type-&gt;parameters;              # 'type=entry'
    $type-&gt;subtype_major;           # 'xml'
    $type-&gt;extension;               # 'atom'
    $type-&gt;is_a('application/xml'); # true
    $type-&gt;is_a('feed');            # false</code></pre><h2>METHODS</h2> <h3>Atompub::MediaType-&gt;new([ $type ])</h3>
<p>Returns a media type object representing the time $type.</p>
<p>$type is string representing media type like 'image/png'. Some aliases are defined for Atom, 'entry', 'feed', 'service', and 'categories'.</p> <h3>media_type([ $str ])</h3>
<p>Alias for Atompub::MediaType-&gt;new</p> <h3>$type-&gt;type</h3> <h3>$type-&gt;subtype</h3> <h3>$type-&gt;parameters</h3> <h3>$type-&gt;subtype_major</h3> <h3>$type-&gt;extensions</h3> <h3>$type-&gt;extension</h3> <h3>$type-&gt;is_a</h3> <h3>$type-&gt;is_not_a</h3> <h3>$type-&gt;as_string</h3> <h3>$type-&gt;without_parameters</h3> <h2>SEE ALSO</h2>
<p>Atompub</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

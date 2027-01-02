---
title: "Atompub(3)"
name: "atompub"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atompub/"
description: "Atompub – Atom Publishing Protocol implementation"
---

<p>Atompub – Atom Publishing Protocol implementation</p> <h2>DESCRIPTION</h2>
<p>The Atom Publishing Protocol (Atompub) is a protocol for publishing and editing Web resources described at &lt;http://www.ietf.org/rfc/rfc5023.txt&gt;.</p>
<p>Atompub implements client Atompub::Client and server Atompub::Server for the protocol. XML formats used in the protocol are implemented in XML::Atom and XML::Atom::Service. Catalyst extension Catalyst::Controller::Atompub is also available.</p>
<p>This module was tested in July2007InteropTokyo and November2007Interop, and interoperated with other implementations. See &lt;http://intertwingly.net/wiki/pie/July2007InteropTokyo&gt; and &lt;http://www.intertwingly.net/wiki/pie/November2007Interop&gt; in detail.</p> <h2>METHODS of HTTP::Headers, HTTP::Request, and HTTP::Response</h2>
<p>Some accessors for the HTTP header fields, which are used in the Atom Publishing Protocol, are imported into HTTP::Headers, HTTP::Request, and HTTP::Response. See &lt;http://www.ietf.org/rfc/rfc2616.txt&gt; in detail.</p> <h3>$headers-&gt;accept([ $value ])</h3>
<p>An accessor for the <i>Accept</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Request.</p> <h3>$headers-&gt;if_match([ $value ])</h3>
<p>An accessor for the <i>If-Match</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Request.</p> <h3>$headers-&gt;if_none_match([ $value ])</h3>
<p>An accessor for the <i>If-None-Match</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Request.</p> <h3>$headers-&gt;if_modified_since([ $value ])</h3>
<p>An accessor for the <i>If-Modified-Since</i> header field. $value MUST be UTC epoch value, like 1167609600.</p>
<p>This method is imported into HTTP::Headers and HTTP::Request.</p> <h3>$headers-&gt;if_unmodified_since([ $value ])</h3>
<p>An accessor for the <i>If-Unmodified-Since</i> header field. $value MUST be UTC epoch value, like 1167609600.</p>
<p>This method is imported into HTTP::Headers and HTTP::Request.</p> <h3>$headers-&gt;content_location([ $value ])</h3>
<p>An accessor for the <i>Content-Location</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Response.</p> <h3>$headers-&gt;etag([ $value ])</h3>
<p>An accessor for the <i>ETag</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Response.</p> <h3>$headers-&gt;location([ $value ])</h3>
<p>An accessor for the <i>Location</i> header field.</p>
<p>This method is imported into HTTP::Headers and HTTP::Response.</p> <h3>$headers-&gt;last_modified([ $value ])</h3>
<p>An accessor for the <i>Last-Modified</i> header field.</p>
<p>This method is imported into HTTP::Headers, HTTP::Request, and HTTP::Response.</p> <h3>$headers-&gt;slug([ $value ])</h3>
<p>An accessor for the <i>Slug</i> header field.</p>
<p>This method is imported into HTTP::Headers, HTTP::Request, and HTTP::Response.</p> <h2>AUTHOR</h2>
<p>Takeru INOUE, &lt;takeru.inoue _ gmail.com&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Takeru INOUE &quot;&lt;takeru.inoue _ gmail.com&gt;&quot;.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

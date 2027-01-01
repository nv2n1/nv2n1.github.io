---
title: "RPC::XML::Parser::XMLLibXML(3)"
name: "rpc-xml-parser-xmllibxml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml-parser-xmllibxml/"
description: "RPC::XML::Parser::XMLLibXML – A container class for XML::LibXML"
---

<p>RPC::XML::Parser::XMLLibXML – A container class for XML::LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>    # This class should rarely (if ever) be used directly:
    use RPC::XML::ParserFactory 'XML::LibXML';
    ...
    $P = RPC::XML::ParserFactory-&gt;new();
    $P-&gt;parse($message);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the interface defined in the <b>RPC::XML::Parser</b> factory-class (see RPC::XML::Parser) using the <b>XML::LibXML</b> module to handle the actual manipulation of XML.</p> <h2>SUBROUTINES/METHODS</h2>
<p>This module implements the public-facing methods as described in RPC::XML::Parser:</p>
<dl> 
<dt>new [ ARGS ]</dt> 
<dd>The constructor only recognizes the two parameters specified in the base class (for the <b>RPC::XML::base64</b> file-spooling operations).</dd> 
<dt>parse [ STRING | STREAM ]</dt> 
<dd>The <b>parse()</b> method accepts either a string of XML, a filehandle of some sort, or no argument at all. In the latter case, the return value is a parser instance that acts as a push-parser (a non-blocking parser). For the first two types of input, the return value is either a message object (one of <b>RPC::XML::request</b> or <b>RPC::XML::response</b>) or an error.</dd> 
<dt>parse_more STRING</dt> 
<dd>(Only callable on a push-parser instance) Parses the chunk of XML, which does not have to describe a complete document, and adds it to the current running document. If this method is called on a parser instance that is not a push-parser, an exception is thrown.</dd> 
<dt>parse_done</dt> 
<dd>(Only callable on a push-parser instance) Finishes the parsing process and returns either a message object (one of <b>RPC::XML::request</b> or <b>RPC::XML::response</b>) or an error (if the document was incomplete, not well-formed, or not valid). If this method is called on a parser instance that is not a push-parser, an exception is thrown.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>All methods return some type of reference on success. The <b>new</b> and <b>parse</b> methods return an error string on failure. The <b>parse_more</b> and <b>parse_done</b> methods may throw exceptions, if the underlying <b>XML::LibXML</b> parser encounters a fatal error.</p> <h2>EXTERNAL ENTITIES</h2>
<p>As of version 1.15 of this module (version 0.75 of the <b>RPC::XML</b> suite), external entities whose URI is a &quot;file:/&quot; scheme (local file) are explicitly ignored. This is for security purposes.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::Parser, XML::LibXML</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &lt;rjray@blackperl.com&gt;</p>

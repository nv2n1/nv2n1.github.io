---
title: "RPC::XML::Parser(3)"
name: "rpc-xml-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml-parser/"
description: "RPC::XML::Parser – Interface for parsers created by RPC::XML::ParserFactory"
---

<p>RPC::XML::Parser – Interface for parsers created by RPC::XML::ParserFactory</p> <h2>SYNOPSIS</h2>
<pre><code>This class is not instantiated directly; see RPC::XML::ParserFactory.</code></pre><h2>DESCRIPTION</h2>
<p>The <b>RPC::XML::Parser</b> class encapsulates the interface for the parsing process. It is an empty class that is used in conjuntion with the <b>RPC::XML::ParserFactory</b> class.</p>
<p>All parser implementations that are intended to be returned by calls to <b>RPC::XML::ParserFactory::new()</b> should declare this as their parent class.</p> <h2>SUBROUTINES/METHODS</h2>
<p>This class provides empty implementations for the following methods. A parser implementation must provide definitions for <b>both</b> of these methods. If the versions from this class are triggered they will throw exceptions (&quot;die&quot;).</p>
<p>The descriptions below define the interface that implementations must adhere to.</p>
<dl> 
<dt>new([ARGS])</dt> 
<dd>Create a new instance of the class. Any extra data passed to the constructor is taken as key/value pairs (<b>not</b> a hash reference) and attached to the object. <p>The following parameters are currently recognized:</p> </dd>
</dl> <dl> 
<dt>base64_to_fh</dt> 
<dd>If passed with a true value, this tells the parser that incoming Base64 data is to be spooled to a filehandle opened onto an anonymous temporary file. The file itself is unlinked after opening, though the resulting <b>RPC::XML::base64</b> object can use its &quot;to_file&quot; method to save the data to a specific file at a later point. No checks on size are made; if this option is set, <b>all</b> Base64 data goes to filehandles.</dd> 
<dt>base64_temp_dir</dt> 
<dd>If this argument is passed, the value is taken as the directory under which the temporary files are created. This is so that the application is not locked in to the list of directories that <b>File::Spec</b> defaults to with its &quot;tmpdir&quot; method. If this is not passed, the previously-mentioned method is used to derive the directory in which to create the temporary files. Only relevant if <b>base64_to_fh</b> is set.</dd>
</dl> <p>The &quot;base64*&quot; parameters do not have to be implemented if the user has no plans to use the &quot;to_file&quot; method of the <b>RPC::XML::base64</b> data-class.</p>
<p>As a special-case, to preserve backwards compatibility with pre-0.69 versions of this package, <b>new()</b> has special behavior when specifically called for the package <b>RPC::XML::Parser</b>. When called for this package, the constructor quietly loads <b>RPC::XML::ParserFactory</b> and uses it to construct and return an instance of a parser based on <b>XML::Parser</b>.</p> <dl> 
<dt>parse [ STRING | STREAM ]</dt> 
<dd>Parse the XML document specified in either a string or a stream. The stream may be any file descriptor, derivative of <b>IO::Handle</b>, etc. <p>The value returned must be one of the following:</p> </dd>
</dl> <dl> 
<dt>RPC::XML::request instance</dt> 
<dd>When passed a valid XML-RPC request message, the return value should be an instance of the <b>RPC::XML::request</b> class.</dd> 
<dt>RPC::XML::response instance</dt> 
<dd>Likewise, when passed a valid XML-RPC response, the return value should be an instance of the <b>RPC::XML::response</b> class.</dd> 
<dt>string containing an error message</dt> 
<dd>If the message does not conform to either a request or a response, or does not properly parse, the return value must be a string containing the error message.</dd> 
<dt>A non-blocking (push) parser instance</dt> 
<dd>If no arguments are passed in, the return value must be a parser object that implements push-parsing (non-blocking). It does not have to be of the same class as the original object, but it must support the remaining two methods</dd>
</dl> 
<p>The next two methods are only called on push-parser instances, and as such do not have to be implemented by the actual factory-compatible parser. It is enough if the non-blocking parser instance it returns from the no-argument call to <b>parse()</b> implements these:</p>
<dl> 
<dt>parse_more STRING</dt> 
<dd>Send a chunk of the current XML document to the parser for processing.</dd> 
<dt>parse_done</dt> 
<dd>Signal the end of parsing. The return value from this should be one of the same three possibilities that the direct use of <b>parse()</b> (above) returns:</dd>
</dl> <dl> 
<dt>RPC::XML::request instance</dt> 
 
<dt>RPC::XML::response instance</dt> 
 
<dt>string containing an error message</dt> 

</dl> <p><b>parse_done()</b> may also signal an error by throwing an exception.</p> <h2>DIAGNOSTICS</h2>
<p>Unless otherwises specified, routines return the object reference itself upon a successful operation, and an error string (which is not a blessed reference) upon error.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::ParserFactory, RPC::XML::Parser::XMLParser</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &lt;rjray@blackperl.com&gt;</p>

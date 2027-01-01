---
title: "RPC::XML::ParserFactory(3)"
name: "rpc-xml-parserfactory"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml-parserfactory/"
description: "RPC::XML::ParserFactory – A factory class for RPC::XML::Parser objects"
---

<p>RPC::XML::ParserFactory – A factory class for RPC::XML::Parser objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use RPC::XML::ParserFactory;
    ...
    $P = RPC::XML::ParserFactory-&gt;new();
    $P-&gt;parse($message);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>RPC::XML::ParserFactory</b> class encapsulates the process of creating parser objects that adhere to the interface described in RPC::XML::Parser. Under the hood, the parser object created and returned could be from any of a number of implementation classes.</p> <h2>IMPORT-TIME ARGUMENTS</h2>
<p>You can specify a particular underlying parser class to use, if you do not want <b>RPC::XML::ParserFactory</b> to use the default class. This is done with the &quot;class&quot; keyword:</p>

<pre>    use RPC::XML::ParserFactory (class =&gt; 'XML::Parser');
</pre>
<p>The value may be the name for any of the built-in classes, or it may be the name of a class that inherits from <b>RPC::XML::Parser</b> (and can thus be &quot;manufactured&quot; by the factory). The value is saved and becomes the default class for any calls to <b>new</b> that do not explicitly name a class to use.</p>
<p>Note that if the specified class is not valid, this is not tested until the first call to <b>new</b>, at which point an invalid class will cause an exception (error) to occur. The constructor will return &quot;undef&quot; and the <b></b><b>$RPC::XML::ERROR</b><b></b> variable will contain the error message.</p> <h3>Names of Built-In Parsers</h3>
<p>The following names are valid when specified as the value of the &quot;class&quot; argument described above:</p>
<dl> 
<dt>XML::Parser</dt> 
 
<dt>xml::parser</dt> 
 
<dt>xmlparser</dt> 
<dd>All of these specify the parser implementation based on the <b>XML::Parser</b> module. This is the default parser if the user does not specify any alternative.</dd> 
<dt>XML::LibXML</dt> 
 
<dt>xml::libxml</dt> 
 
<dt>xmllibxml</dt> 
<dd>These specify a parser implementation based on the <b>XML::LibXML</b> module. This is a new parser and not as well-vetted as the previous one, hence it must be explicitly requested.</dd>
</dl> <h2>SUBROUTINES/METHODS</h2>
<p>The methods are:</p>
<dl> 
<dt>new([ARGS])</dt> 
<dd>Create a new instance of the class. Any extra data passed to the constructor is taken as key/value pairs (<b>not</b> a hash reference) and attached to the object. <p>This method passes all arguments on to the <b>new()</b> method of the chosen implementation class, except for the following:</p> </dd>
</dl> <dl> 
<dt>class NAME</dt> 
<dd>If the user chooses, they may specify an explicit class to use for parsers when calling <b>new()</b>. If passed, this overrides any value that was given at use-time (processed by <b>import()</b>).</dd>
</dl>  <h2>DIAGNOSTICS</h2>
<p>The constructor returns &quot;undef&quot; upon failure, with the error message available in the global variable <b></b><b>$RPC::XML::ERROR</b><b></b>.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::Client, RPC::XML::Server, XML::Parser</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &quot;&lt;rjray@blackperl.com&gt;&quot;</p>

---

title: "make_method(1)"
name: "make_method"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_method/"
description: "make_method – Turn Perl code into an XML description for RPC::XML::Server"
---

<p>make_method – Turn Perl code into an XML description for RPC::XML::Server</p> <h2>SYNOPSIS</h2>
<pre><code>    make_method --name=system.identification --helptext='System ID string'
        --signature=string --code=ident.pl --output=ident.xpl
    make_method --base=methods/identification</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple tool to create the XML descriptive files for specifying methods to be published by an <b>RPC::XML::Server</b>-based server.</p>
<p>If a server is written such that the methods it exports (or <i>publishes</i>) are a part of the running code, then there is no need for this tool. However, in cases where the server may be separate and distinct from the code (such as an Apache-based RPC server), specifying the routines and filling in the supporting information can be cumbersome.</p>
<p>One solution that the <b>RPC::XML::Server</b> package offers is the means to load publishable code from an external file. The file is in a simple XML dialect that clearly delinates the externally-visible name, the method signatures, the help text and the code itself. These files may be created manually, or this tool may be used as an aide.</p> <h2>REQUIRED ARGUMENTS</h2>
<p>There are no required arguments, but if there are not sufficient options passed you will be told by an error message.</p> <h2>OPTIONS</h2>
<p>The tool recognizes the following options:</p>
<dl> 
<dt>--help</dt> 
<dd>Prints a short summary of the options.</dd> 
<dt>--name=STRING</dt> 
<dd>Specifies the published name of the method being encoded. This is the name by which it will be visible to clients of the server.</dd> 
<dt>--namespace=STRING</dt> 
<dd>Specifies a namespace that the code of the method will be evaluated in, when the XPL file is loaded by a server instance.</dd> 
<dt>--type=STRING</dt> 
<dd>Specify the type for the resulting file. &quot;Type&quot; here refers to whether the container tag used in the resulting XML will specify a <b>procedure</b> or a <b>method</b>. The default is <b>method</b>. The string is treated case-independant, and only the first character (&quot;m&quot; or &quot;p&quot;) is actually regarded.</dd> 
<dt>--version=STRING</dt> 
<dd>Specify a version stamp for the code routine.</dd> 
<dt>--hidden</dt> 
<dd>If this is passe, the resulting file will include a tag that tells the server daemon to not make the routine visible through any introspection interfaces.</dd> 
<dt>--signature=STRING [ --signature=STRING ... ]</dt> 
<dd>Specify one or more signatures for the method. Signatures should be the type names as laid out in the documentation in RPC::XML, with the elements separated by a colon. You may also separate them with spaces, if you quote the argument. This option may be specified more than once, as some methods may have several signatures.</dd> 
<dt>--helptext=STRING</dt> 
<dd>Specify the help text for the method as a simple string on the command line. Not suited for terribly long help strings.</dd> 
<dt>--helpfile=FILE</dt> 
<dd>Read the help text for the method from the file specified.</dd> 
<dt>--code=FILE</dt> 
<dd>Read the actual code for the routine from the file specified. If this option is not given, the code is read from the standard input file descriptor.</dd> 
<dt>--output=FILE</dt> 
<dd>Write the resulting XML representation to the specified file. If this option is not given, then the output goes to the standard output file descriptor.</dd> 
<dt>--base=NAME</dt> 
<dd>This is a special, &quot;all-in-one&quot; option. If passed, all other options are ignored. <p>The value is used as the base element for reading information from a file named <b>BASE</b>.base. This file will contain specification of the name, version, hidden status, signatures and other method information. Each line of the file should look like one of the following:</p> </dd>
</dl> <dl> 
<dt><b>Name: </b><b><i>STRING</i></b><b></b></dt> 
<dd>Specify the name of the routine being published. If this line does not appear, then the value of the <b>--base</b> argument with all directory elements removed will be used.</dd> 
<dt><b>Version: </b><b><i>STRING</i></b><b></b></dt> 
<dd>Provide a version stamp for the function. If no line matching this pattern is present, no version tag will be written.</dd> 
<dt><b>Hidden: </b><b><i>STRING</i></b><b></b></dt> 
<dd>If present, <i>STRING</i> should be either &quot;yes&quot; or &quot;no&quot; (case not important). If it is &quot;yes&quot;, then the method is marked to be hidden from any introspection API.</dd> 
<dt><b>Signature: </b><b><i>STRING</i></b><b></b></dt> 
<dd>This line may appear more than once, and is treated cumulatively. Other options override previous values if they appear more than once. The portion following the &quot;Signature:&quot; part is taken to be a published signature for the method, with elements separated by whitespace. Each method must have at least one signature, so a lack of any will cause an error.</dd> 
<dt><b>Helpfile: </b><b><i>STRING</i></b><b></b></dt> 
<dd>Specifies the file from which to read the help text. It is not an error if no help text is specified.</dd> 
<dt><b>Codefile: </b><b><i>STRING</i></b><b></b></dt> 
<dd>Specifies the file from which to read the code. Code is assumed to be Perl, and will be tagged as such in the resulting file.</dd> 
<dt><b>Codefile[lang]: </b><b><i>string</i></b><b></b></dt> 
<dd>Specifies the file from which to read code, while also identifying the language that the code is in. This allows for the creation of a <b>XPL</b> file that includes multiple language implementations of the given method or procedure.</dd>
</dl> <p>Any other lines than the above patterns are ignored.</p>
<p>If no code has been read, then the tool will exit with an error message.</p>
<p>The output is written to <b>BASE</b>.xpl, preserving the path information so that the resulting file is right alongside the source files. This allows constructs such as:</p>

<pre>    make_method --base=methods/introspection
</pre> <h2>FILE FORMAT AND DTD</h2>
<p>The file format for these published routines is a very simple XML dialect. This is less due to XML being an ideal format than it is the availability of the parser, given that the <b>RPC::XML::Server</b> class will already have the parser code in core. Writing a completely new format would not have gained anything.</p>
<p>The Document Type Declaration for the format can be summarized by:</p>

<pre>    &lt;!ELEMENT  proceduredef (name, namespace?, version?, hidden?,
                             signature+, help?, code)&gt;
    &lt;!ELEMENT  methoddef  (name, namespace?, version?, hidden?,
                           signature+, help?, code)&gt;
    &lt;!ELEMENT  functiondef (name, namespace?, version?, hidden?,
                            signature+, help?, code)&gt;
    &lt;!ELEMENT  name       (#PCDATA)&gt;
    &lt;!ELEMENT  namespace  (#PCDATA)&gt;
    &lt;!ELEMENT  version    (#PCDATA)&gt;
    &lt;!ELEMENT  hidden     EMPTY&gt;
    &lt;!ELEMENT  signature  (#PCDATA)&gt;
    &lt;!ELEMENT  help       (#PCDATA)&gt;
    &lt;!ELEMENT  code       (#PCDATA)&gt;
    &lt;!ATTLIST  code       language (#PCDATA)&gt;
</pre>
<p>The file &quot;rpc-method.dtd&quot; that comes with the distribution has some commentary in addition to the actual specification.</p>
<p>A file is (for now) limited to one definition. This is started by the one of the opening tags &quot;&lt;methoddef&gt;&quot;, &quot;&lt;functiondef&gt;&quot; or &quot;&lt;proceduredef&gt;&quot;. This is followed by exactly one &quot;&lt;name&gt;&quot; container specifying the method name, an optional version stamp, an optional hide-from-introspection flag, one or more &quot;&lt;signature&gt;&quot; containers specifying signatures, an optional &quot;&lt;help&gt;&quot; container with the help text, then the &quot;&lt;code&gt;&quot; container with the actual program code. All text should use entity encoding for the symbols:</p>

<pre>    &amp; C&lt;&amp;amp;&gt; (ampersand)
    E&lt;lt&gt; C&lt;&amp;lt;&gt;  (less-than)
    E&lt;gt&gt; C&lt;&amp;gt;&gt;  (greater-than)
</pre>
<p>The parsing process within the server class will decode the entities. To make things easier, the tool scans all text elements and encodes the above entities before writing the file.</p> <h3>The Specification of Code</h3>
<p>This is not <i>&quot;Programming 101&quot;</i>, nor is it <i>&quot;Perl for the Somewhat Dim&quot;</i>. The code that is passed in via one of the &quot;*.xpl&quot; files gets passed to &quot;eval&quot; with next to no modification (see below). Thus, badly-written or malicious code can very well wreak havoc on your server. This is not the fault of the server code. The price of the flexibility this system offers is the responsibility on the part of the developer to ensure that the code is tested and safe.</p>
<p>Code itself is treated as verbatim as possible. Some edits may occur on the server-side, as it make the code suitable for creating an anonymous subroutine from. The <b>make_method</b> tool will attempt to use a &quot;CDATA&quot; section to embed the code within the XML document, so that there is no need to encode entities or such. This allows for the resulting <i>*.xpl</i> files to be syntax-testable with &quot;perl -cx&quot;. You can aid this by ensuring that the code does not contain either of the two following character sequences:</p>

<pre>    ]]&gt;
    __DATA__
</pre>
<p>The first is the &quot;CDATA&quot; terminator. If it occurs naturally in the code, it would trigger the end-of-section in the parser. The second is the familiar Perl token, which is inserted so that the remainder of the XML document does not clutter up the Perl parser.</p> <h2>EXAMPLES</h2>
<p>The <b>RPC::XML</b> distribution comes with a number of default methods in a subdirectory called (cryptically enough) &quot;methods&quot;. Each of these is expressed as a set of (&quot;*.base&quot;, &quot;*.code&quot;, &quot;*.help&quot;) files. The Makefile.PL file configures the resulting Makefile such that these are used to create &quot;*.xpl&quot; files using this tool, and then install them.</p> <h2>DIAGNOSTICS</h2>
<p>Most problems come out in the form of error messages followed by an abrupt exit.</p> <h2>EXIT STATUS</h2>
<p>The tool exits with a status of 0 upon success, and 255 otherwise.</p> <h2>CAVEATS</h2>
<p>I don't much like this approach to specifying the methods, but I liked my other ideas even less.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This module and the code within are released under the terms of the Artistic License 2.0 (http://www.opensource.org/licenses/artistic-license-2.0.php). This code may be redistributed under either the Artistic License or the GNU Lesser General Public License (LGPL) version 2.1 (http://www.opensource.org/licenses/lgpl-2.1.php).</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::Server</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &lt;rjray@blackperl.com&gt;</p>

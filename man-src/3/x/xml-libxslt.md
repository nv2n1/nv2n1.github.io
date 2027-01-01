---
title: "XML::LibXSLT(3)"
name: "xml-libxslt"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxslt/"
description: "XML::LibXSLT – Interface to the GNOME libxslt library"
---

<p>XML::LibXSLT – Interface to the GNOME libxslt library</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXSLT;
  use XML::LibXML;
  my $xslt = XML::LibXSLT-&gt;new();
  my $source = XML::LibXML-&gt;load_xml(location =&gt; 'foo.xml');
  my $style_doc = XML::LibXML-&gt;load_xml(location=&gt;'bar.xsl', no_cdata=&gt;1);
  my $stylesheet = $xslt-&gt;parse_stylesheet($style_doc);
  my $results = $stylesheet-&gt;transform($source);
  print $stylesheet-&gt;output_as_bytes($results);</code></pre><h2>DESCRIPTION</h2>
<p>This module is an interface to the GNOME project's libxslt. This is an extremely good XSLT engine, highly compliant and also very fast. I have tests showing this to be more than twice as fast as Sablotron.</p> <h2>OPTIONS</h2>
<p>XML::LibXSLT has some global options. Note that these are probably not thread or even fork safe - so only set them once per process. Each one of these options can be called either as class methods, or as instance methods. However either way you call them, it still sets global options.</p>
<p>Each of the option methods returns its previous value, and can be called without a parameter to retrieve the current value.</p>
<dl> 
<dt>max_depth</dt> 
<dd> <pre>  XML::LibXSLT-&gt;max_depth(1000);
    </pre> <p>This option sets the maximum recursion depth for a stylesheet. See the very end of section 5.4 of the XSLT specification for more details on recursion and detecting it. If your stylesheet or XML file requires seriously deep recursion, this is the way to set it. Default value is 250.</p> </dd> 
<dt>max_vars</dt> 
<dd> <pre>  XML::LibXSLT-&gt;max_vars(100_000);
    </pre> <p>This option sets the maximum number of variables for a stylesheet. If your stylesheet or XML file requires many variables, this is the way to increase their limit. Default value is system-specific and may vary.</p> </dd> 
<dt>debug_callback</dt> 
<dd> <pre>  XML::LibXSLT-&gt;debug_callback($subref);
    </pre> <p>Sets a callback to be used for debug messages. If you don't set this, debug messages will be ignored.</p> </dd> 
<dt>register_function</dt> 
<dd> <pre>  XML::LibXSLT-&gt;register_function($uri, $name, $subref);
  $stylesheet-&gt;register_function($uri, $name, $subref);
    </pre> <p>Registers an XSLT extension function mapped to the given URI. For example:</p>  <pre>  XML::LibXSLT-&gt;register_function(&quot;urn:foo&quot;, &quot;bar&quot;,
    sub { scalar localtime });
    </pre> <p>Will register a &quot;bar&quot; function in the &quot;urn:foo&quot; namespace (which you have to define in your XSLT using &quot;xmlns:...&quot;) that will return the current date and time as a string:</p>  <pre>  &lt;xsl:stylesheet version=&quot;1.0&quot;
    xmlns:xsl=&quot;http://www.w3.org/1999/XSL/Transform&quot;
    xmlns:foo=&quot;urn:foo&quot;&gt;
  &lt;xsl:template match=&quot;/&quot;&gt;
    The time is: &lt;xsl:value-of select=&quot;foo:bar()&quot;/&gt;
  &lt;/xsl:template&gt;
  &lt;/xsl:stylesheet&gt;
    </pre> <p>Parameters can be in whatever format you like. If you pass in a nodelist it will be a XML::LibXML::NodeList object in your perl code, but ordinary values (strings, numbers and booleans) will be ordinary perl scalars. If you wish them to be &quot;XML::LibXML::Literal&quot;, &quot;XML::LibXML::Number&quot; and &quot;XML::LibXML::Number&quot; values respectively then set the variable $XML::LibXSLT::USE_LIBXML_DATA_TYPES to a true value. Return values can be a nodelist or a plain value - the code will just do the right thing. But only a single return value is supported (a list is not converted to a nodelist).</p> </dd> 
<dt>register_element</dt> 
<dd> <pre>        $stylesheet-&gt;register_element($uri, $name, $subref)
    </pre> <p>Registers an XSLT extension element $name mapped to the given URI. For example:</p>  <pre>  $stylesheet-&gt;register_element(&quot;urn:foo&quot;, &quot;hello&quot;, sub {
          my $name = $_[2]-&gt;getAttribute( &quot;name&quot; );
          return XML::LibXML::Text-&gt;new( &quot;Hello, $name!&quot; );
  });
    </pre> <p>Will register a &quot;hello&quot; element in the &quot;urn:foo&quot; namespace that returns a &quot;Hello, X!&quot; text node. You must define this namespace in your XSLT and include its prefix in the &quot;extension-element-prefixes&quot; list:</p>  <pre>  &lt;xsl:stylesheet version=&quot;1.0&quot;
    xmlns:xsl=&quot;http://www.w3.org/1999/XSL/Transform&quot;
    xmlns:foo=&quot;urn:foo&quot;
        extension-element-prefixes=&quot;foo&quot;&gt;
  &lt;xsl:template match=&quot;/&quot;&gt;
    &lt;foo:hello name=&quot;bob&quot;/&gt;
  &lt;/xsl:template&gt;
  &lt;/xsl:stylesheet&gt;
    </pre> <p>The callback is passed the input document node as $_[1] and the stylesheet node as $_[2]. $_[0] is reserved for future use.</p> </dd>
</dl> <h2>API</h2>
<p>The following methods are available on the new XML::LibXSLT object:</p>
<dl> 
<dt>parse_stylesheet($stylesheet_doc)</dt> 
<dd>$stylesheet_doc here is an XML::LibXML::Document object (see XML::LibXML) representing an XSLT file. This method will return a XML::LibXSLT::Stylesheet object, or undef on failure. If the XSLT is invalid, an exception will be thrown, so wrap the call to parse_stylesheet in an eval{} block to trap this. <p>IMPORTANT: $stylesheet_doc should not contain CDATA sections, otherwise libxslt may misbehave. The best way to assure this is to load the stylesheet with no_cdata flag, e.g.</p>  <pre>  my $stylesheet_doc = XML::LibXML-&gt;load_xml(location=&gt;&quot;some.xsl&quot;, no_cdata=&gt;1);
    </pre> </dd> 
<dt>parse_stylesheet_file($filename)</dt> 
<dd>Exactly the same as the above, but parses the given filename directly.</dd>
</dl> <h2>Input Callbacks</h2>
<p>To define XML::LibXSLT or XML::LibXSLT::Stylesheet specific input callbacks, reuse the XML::LibXML input callback API as described in <b>XML::LibXML::InputCallback</b>(3).</p>
<dl> 
<dt>input_callbacks($icb)</dt> 
<dd>Enable the callbacks in $icb only for this XML::LibXSLT object. $icb should be a &quot;XML::LibXML::InputCallback&quot; object. This will call &quot;init_callbacks&quot; and &quot;cleanup_callbacks&quot; automatically during parsing or transformation.</dd>
</dl> <h2>Security Callbacks</h2>
<p>To create security preferences for the transformation see XML::LibXSLT::Security. Once the security preferences have been defined you can apply them to an XML::LibXSLT or XML::LibXSLT::Stylesheet instance using the security_callbacks() method.</p> <h2>XML::LibXSLT::Stylesheet</h2>
<p>The main API is on the stylesheet, though it is fairly minimal.</p>
<p>One of the main advantages of XML::LibXSLT is that you have a generic stylesheet object which you call the <b>transform()</b> method passing in a document to transform. This allows you to have multiple transformations happen with one stylesheet without requiring a reparse.</p>
<dl> 
<dt>transform(doc, %params)</dt> 
<dd> <pre>  my $results = $stylesheet-&gt;transform($doc, foo =&gt; &quot;'bar'&quot;);
  print $stylesheet-&gt;output_as_bytes($results);
    </pre> <p>Transforms the passed in XML::LibXML::Document object, and returns a new XML::LibXML::Document. Extra hash entries are used as parameters. Be sure to keep in mind the caveat with regard to quotes explained in the section on &quot;Parameters&quot; below.</p> </dd> 
<dt>transform_file(filename, %params)</dt> 
<dd> <pre>  my $results = $stylesheet-&gt;transform_file($filename, bar =&gt; &quot;'baz'&quot;);
    </pre> <p>Note the string parameter caveat, detailed in the section on &quot;Parameters&quot; below.</p> </dd> 
<dt>output_as_bytes(result)</dt> 
<dd>Returns a scalar that is the XSLT rendering of the XML::LibXML::Document object using the desired output format (specified in the xsl:output tag in the stylesheet). Note that you can also call $result-&gt;toString, but that will *always* output the document in XML format which may not be what you asked for in the xsl:output tag. The scalar is a byte string encoded in the output encoding specified in the stylesheet.</dd> 
<dt>output_as_chars(result)</dt> 
<dd>Like output_as_bytes(result), but always return the output as (UTF-8 encoded) string of characters.</dd> 
<dt>output_string(result)</dt> 
<dd>DEPRECATED: This method is something between output_as_bytes(result) and output_as_bytes(result): The scalar returned by this function appears to Perl as characters (UTF8 flag is on) if the output encoding specified in the XSLT stylesheet was UTF-8 and as bytes if no output encoding was specified or if the output encoding was other than UTF-8. Since the behavior of this function depends on the particular stylesheet, it is deprecated in favor of output_as_bytes(result) and output_as_chars(result).</dd> 
<dt>output_fh(result, fh)</dt> 
<dd>Outputs the result to the filehandle given in $fh.</dd> 
<dt>output_file(result, filename)</dt> 
<dd>Outputs the result to the file named in $filename.</dd> 
<dt><b>output_encoding()</b></dt> 
<dd>Returns the output encoding of the results. Defaults to &quot;UTF-8&quot;.</dd> 
<dt><b>output_method()</b></dt> 
<dd>Returns the value of the &quot;method&quot; attribute from &quot;xsl:output&quot; (usually &quot;xml&quot;, &quot;html&quot; or &quot;text&quot;). If this attribute is unspecified, the default value is initially &quot;xml&quot;. If the transform method is used to produce an HTML document, as per the XSLT spec &lt;http://www.w3.org/TR/xslt#output&gt;, the default value will change to &quot;html&quot;. To override this behavior completely, supply an &quot;xsl:output&quot; element in the stylesheet source document.</dd> 
<dt><b>media_type()</b></dt> 
<dd>Returns the value of the &quot;media-type&quot; attribute from &quot;xsl:output&quot;. If this attribute is unspecified, the default media type is initially &quot;text/xml&quot;. This default changes to &quot;text/html&quot; under the same conditions as output_method.</dd> 
<dt>input_callbacks($icb)</dt> 
<dd>Enable the callbacks in $icb only for this stylesheet. $icb should be a &quot;XML::LibXML::InputCallback&quot; object. This will call &quot;init_callbacks&quot; and &quot;cleanup_callbacks&quot; automatically during transformation.</dd> 
<dt>transform_into_chars(doc, %params)</dt> 
<dd>Combines transform() and output_as_chars(). <p>(Added in version 2.0000 .)</p> </dd>
</dl> <h2>Parameters</h2>
<p>LibXSLT expects parameters in XPath format. That is, if you wish to pass a string to the XSLT engine, you actually have to pass it as a quoted string:</p>

<pre>  $stylesheet-&gt;transform($doc, param =&gt; &quot;'string'&quot;);
</pre>
<p>Note the quotes within quotes there!</p>
<p>Obviously this isn't much fun, so you can make it easy on yourself:</p>

<pre>  $stylesheet-&gt;transform($doc, XML::LibXSLT::xpath_to_string(
        param =&gt; &quot;string&quot;
        ));
</pre>
<p>The utility function does the right thing with respect to strings in XPath, including when you have quotes already embedded within your string.</p> <h2>XML::LibXSLT::Security</h2>
<p>Provides an interface to the libxslt security framework by allowing callbacks to be defined that can restrict access to various resources (files or URLs) during a transformation.</p>
<p>The libxslt security framework allows callbacks to be defined for certain actions that a stylesheet may attempt during a transformation. It may be desirable to restrict some of these actions (for example, writing a new file using exsl:document). The actions that may be restricted are:</p>
<dl> 
<dt>read_file</dt> 
<dd>Called when the stylesheet attempts to open a local file (ie: when using the <b>document()</b> function).</dd> 
<dt>write_file</dt> 
<dd>Called when an attempt is made to write a local file (ie: when using the exsl:document element).</dd> 
<dt>create_dir</dt> 
<dd>Called when a directory needs to be created in order to write a file. <p>NOTE: By default, create_dir is not allowed. To enable it a callback must be registered.</p> </dd> 
<dt>read_net</dt> 
<dd>Called when the stylesheet attempts to read from the network.</dd> 
<dt>write_net</dt> 
<dd>Called when the stylesheet attempts to write to the network.</dd>
</dl> <h3>Using XML::LibXSLT::Security</h3>
<p>The interface for this module is similar to XML::LibXML::InputCallback. After creating a new instance you may register callbacks for each of the security options listed above. Then you apply the security preferences to the XML::LibXSLT or XML::LibXSLT::Stylesheet object using security_callbacks().</p>

<pre>  my $security = XML::LibXSLT::Security-&gt;new();
  $security-&gt;register_callback( read_file  =&gt; $read_cb );
  $security-&gt;register_callback( write_file =&gt; $write_cb );
  $security-&gt;register_callback( create_dir =&gt; $create_cb );
  $security-&gt;register_callback( read_net   =&gt; $read_net_cb );
  $security-&gt;register_callback( write_net  =&gt; $write_net_cb );
  $xslt-&gt;security_callbacks( $security );
   -OR-
  $stylesheet-&gt;security_callbacks( $security );
</pre>
<p>The registered callback functions are called when access to a resource is requested. If the access should be allowed the callback should return 1, if not it should return 0. The callback functions should accept the following arguments:</p>
<dl> 
<dt>$tctxt</dt> 
<dd>This is the transform context (XML::LibXSLT::TransformContext). You can use this to get the current XML::LibXSLT::Stylesheet object by calling stylesheet().  <pre>  my $stylesheet = $tctxt-&gt;stylesheet();
    </pre> <p>The stylesheet object can then be used to share contextual information between different calls to the security callbacks.</p> </dd> 
<dt>$value</dt> 
<dd>This is the name of the resource (file or URI) that has been requested.</dd>
</dl>
<p>If a particular option (except for &quot;create_dir&quot;) doesn't have a registered callback, then the stylesheet will have full access for that action.</p> <h3>Interface</h3>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new XML::LibXSLT::Security object.</dd> 
<dt>register_callback( $option, $callback )</dt> 
<dd>Registers a callback function for the given security option (listed above).</dd> 
<dt>unregister_callback( $option )</dt> 
<dd>Removes the callback for the given option. This has the effect of allowing all access for the given option (except for &quot;create_dir&quot;).</dd>
</dl> <h2>BENCHMARK</h2>
<p>Included in the distribution is a simple benchmark script, which has two drivers - one for LibXSLT and one for Sablotron. The benchmark requires the testcases files from the XSLTMark distribution which you can find at http://www.datapower.com/XSLTMark/</p>
<p>Put the testcases directory in the directory created by this distribution, and then run:</p>

<pre>  perl benchmark.pl -h
</pre>
<p>to get a list of options.</p>
<p>The benchmark requires XML::XPath at the moment, but I hope to factor that out of the equation fairly soon. It also requires Time::HiRes, which I could be persuaded to factor out, replacing it with Benchmark.pm, but I haven't done so yet.</p>
<p>I would love to get drivers for XML::XSLT and XML::Transformiix, if you would like to contribute them. Also if you get this running on Win32, I'd love to get a driver for MSXSLT via OLE, to see what we can do against those Redmond boys!</p> <h2>LIBRARY VERSIONS</h2>
<p>For debugging purposes, XML::LibXSLT provides version information about the libxslt C library (but do not confuse it with the version number of XML::LibXSLT module itself, i.e. with $XML::LibXSLT::VERSION). XML::LibXSLT issues a warning if the runtime version of the library is less then the compile-time version.</p>
<dl> 
<dt><b>XML::LibXSLT::LIBXSLT_VERSION()</b></dt> 
<dd>Returns version number of libxslt library which was used to compile XML::LibXSLT as an integer. For example, for libxslt-1.1.18, it will return 10118.</dd> 
<dt><b>XML::LibXSLT::LIBXSLT_DOTTED_VERSION()</b></dt> 
<dd>Returns version number of libxslt library which was used to compile XML::LibXSLT as a string, e.g. &quot;1.1.18&quot;.</dd> 
<dt><b>XML::LibXSLT::LIBXSLT_RUNTIME_VERSION()</b></dt> 
<dd>Returns version number of libxslt library to which XML::LibXSLT is linked at runtime (either dynamically or statically). For example, for example, for libxslt.so.1.1.18, it will return 10118.</dd> 
<dt><b>XML::LibXSLT::HAVE_EXLT()</b></dt> 
<dd>Returns 1 if the module was compiled with libexslt, 0 otherwise.</dd>
</dl> <h2>LICENSE</h2>
<p>This is free software, you may use it and distribute it under the same terms as Perl itself.</p>
<p>Copyright 2001-2009, AxKit.com Ltd.</p> <h2>AUTHOR</h2>
<p>Matt Sergeant, matt@sergeant.org</p>
<p>Security callbacks implementation contributed by Shane Corgatelli.</p>
<p>Petr Pajas , pajas@matfyz.org</p> <h2>MAINTAINER</h2>
<p>Shlomi Fish, &lt;https://www.shlomifish.org/me/contact-me/&gt; .</p> <h2>BUGS</h2>
<p>Please report bugs via</p>

<pre>  http://rt.cpan.org/NoAuth/Bugs.html?Dist=XML-LibXSLT
</pre> <h2>SEE ALSO</h2>
<p>XML::LibXML , XML::LibXSLT::Quick .</p>

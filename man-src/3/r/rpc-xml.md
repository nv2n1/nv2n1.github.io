---
title: "RPC::XML(3)"
name: "rpc-xml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml/"
description: "RPC::XML – A set of classes for core data, message and XML handling"
---

<p>RPC::XML – A set of classes for core data, message and XML handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use RPC::XML;
    $req = RPC::XML::request-&gt;new('fetch_prime_factors',
                                  RPC::XML::int-&gt;new(985_120_528));
    ...
    $resp = RPC::XML::ParserFactory-&gt;new()-&gt;parse(STREAM);
    if (ref($resp))
    {
        return $resp-&gt;value-&gt;value;
    }
    else
    {
        die $resp;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>RPC::XML</b> package is an implementation of the <b>XML-RPC</b> standard. The package as a whole provides classes for data, for clients, for servers and for parsers (based on the XML::Parser and XML::LibXML packages from CPAN).</p>
<p>This module provides a set of classes for creating values to pass to the constructors for requests and responses. These are lightweight objects, most of which are implemented as blessed scalar references so as to associate specific type information with the value. Classes are also provided for requests, responses and faults (errors).</p>
<p>This module does not actually provide any transport implementation or server basis. For these, see RPC::XML::Client and RPC::XML::Server, respectively.</p> <h2>SUBROUTINES/METHODS</h2>
<p>At present, two subroutines are available for import. They must be explicitly imported as part of the &quot;use&quot; statement, or with a direct call to &quot;import&quot;:</p>
<dl> 
<dt>time2iso8601([$time])</dt> 
<dd>Convert the integer time value in $time (which defaults to calling the built-in &quot;time&quot; if not present) to a (pseudo) ISO 8601 string in the UTC time zone. This is a convenience function for occassions when the return value needs to be of the <b>dateTime.iso8601</b> type, but the value on hand is the return from the &quot;time&quot; built-in. Note that the format of this string is not strictly compliant with ISO 8601 due to the way the <b>dateTime.iso8601</b> data-type was defined in the specification. See &quot;DATES AND TIMES&quot;, below.</dd> 
<dt>smart_encode(@args)</dt> 
<dd>Converts the passed-in arguments to datatype objects. Any that are already encoded as such are passed through unchanged. The routine is called recursively on hash and array references. Note that this routine can only deduce a certain degree of detail about the values passed. Boolean values will be wrongly encoded as integers. Pretty much anything not specifically recognizable will get encoded as a string object. Thus, for types such as &quot;fault&quot;, the ISO time value, base-64 data, etc., the program must still explicitly encode it. However, this routine will hopefully simplify things a little bit for a majority of the usage cases. <p>If an argument is a blessed reference (an object), <b>smart_encode</b> will generally treat it as a non-blessed reference of the underlying type. That is, objects based on hash references will be encoded as if they are unblessed hash references (becoming <b>RPC::XML::struct</b> objects), objects based on array references are encoded as array references (<b>RPC::XML::array</b>), etc. Only hash references, array references and scalar references are treated in this fashion; any other blessed references cannot be down-graded and will cause an exception to be thrown.</p> <p>The exception to this are objects of the <b>DateTime</b> class: this package does not utilize <b>DateTime</b> directly, but if you pass in a reference to an existing object of that class, it is properly converted to an object of the <b>RPC::XML::datetime_iso8601</b> class.</p> </dd>
</dl>
<p>In addition to these, the following &quot;helper&quot; functions are also available. They may be imported explicitly, or all may be imported via the tag &quot;:types&quot;:</p>

<pre>    RPC_BOOLEAN RPC_INT RPC_I4 RPC_I8 RPC_DOUBLE
    RPC_DATETIME_ISO8601 RPC_BASE64 RPC_STRING RPC_NIL
</pre>
<p>Each creates a data object of the appropriate type from a single value (or, in the case of <b>RPC_NIL</b>, from no value). They are merely short- hand for calling the constructors of the data classes directly.</p>
<p>All of the above (helpers and the first two functions) may be imported via the tag &quot;:all&quot;.</p> <h2>CLASSES</h2>
<p>The classes provided by this module are broken into two groups: <i>data</i> classes and <i>message</i> classes.</p> <h3>Data Classes</h3>
<p>The following data classes are provided by this library. Each of these provide at least the set of methods below. Note that these classes are designed to create throw-away objects. There is currently no mechanism for changing the value stored within one of these object after the constructor returns. It is assumed that a new object would be created, instead.</p>
<p>The common methods to all data classes are:</p>
<dl> 
<dt>new($value)</dt> 
<dd>Constructor. The value passed in is the value to be encapsulated in the new object.</dd> 
<dt>value</dt> 
<dd>Returns the value kept in the object. Processes recursively for &quot;array&quot; and &quot;struct&quot; objects.</dd> 
<dt>as_string</dt> 
<dd>Returns the value as a XML-RPC fragment, with the proper tags, etc.</dd> 
<dt>serialize($filehandle)</dt> 
<dd>Send the stringified rendition of the data to the given file handle. This allows messages with arbitrarily-large base-64 data within them to be sent without having to hold the entire message within process memory.</dd> 
<dt>length</dt> 
<dd>Returns the length, in bytes, of the object when serialized into XML. This is used by the client and server classes to calculate message length.</dd> 
<dt>type</dt> 
<dd>Returns the type of data being stored in an object. The type matches the XML-RPC specification, so the normalized form &quot;datetime_iso8601&quot; comes back as &quot;dateTime.iso8601&quot;.</dd> 
<dt>is_fault</dt> 
<dd>All types except the fault class return false for this. This is to allow consistent testing of return values for fault status, without checking for a hash reference with specific keys defined.</dd>
</dl>
<p>The classes themselves are:</p>
<dl> 
<dt>RPC::XML::int</dt> 
<dd>Creates an integer value. Constructor expects the integer value as an argument.</dd> 
<dt>RPC::XML::i4</dt> 
<dd>This is like the &quot;int&quot; class. Note that services written in strictly-typed languages such as C, C++ or Java may consider the &quot;i4&quot; and &quot;int&quot; types as distinct and different.</dd> 
<dt>RPC::XML::i8</dt> 
<dd>This represents an 8-byte integer, and is not officially supported by the XML-RPC specification. This has been added to accommodate services already in use that have chosen to add this extension.</dd> 
<dt>RPC::XML::double</dt> 
<dd>Creates a floating-point value.</dd> 
<dt>RPC::XML::string</dt> 
<dd>Creates an arbitrary string. No special encoding is done to the string (aside from XML document encoding, covered later) with the exception of the &quot;&lt;&quot;, &quot;&gt;&quot; and &quot;&amp;&quot; characters, which are XML-escaped during object creation, and then reverted when the &quot;value&quot; method is called.</dd> 
<dt>RPC::XML::boolean</dt> 
<dd>Creates a boolean value. The value returned will always be either of <b>1</b> or <b>0</b>, for true or false, respectively. When calling the constructor, the program may specify any of: 0, &quot;no&quot;, &quot;false&quot;, 1, &quot;yes&quot;, &quot;true&quot;.</dd> 
<dt>RPC::XML::datetime_iso8601</dt> 
<dd>Creates an instance of the XML-RPC &quot;dateTime.iso8601&quot; type. The specification for ISO 8601 may be found elsewhere. No processing is done to the data. Note that the XML-RPC specification actually got the format of an ISO 8601 date slightly wrong. Because this is what is in the published spec, this package produces dates that match the XML-RPC spec, not the the ISO 8601 spec. However, it will <i>read</i> date-strings in proper ISO 8601 format. See &quot;DATES AND TIMES&quot;, below.</dd> 
<dt>RPC::XML::nil</dt> 
<dd>Creates a &quot;nil&quot; value. The value returned will always be <b>undef</b>. No value should be passed when calling the constructor. <p>Note that nil is an extension to <b>XML-RPC</b>, which is not supported by all implementations. <b></b><b>$RPC::XML::ALLOW_NIL</b><b></b> must be set to a non-false value before objects of this type can be constructed. See &quot;GLOBAL VARIABLES&quot;. However, even if <b></b><b>$RPC::XML::ALLOW_NIL</b><b></b> is set to a false value, the parsers will recognize the &quot;&lt;nil /&gt;&quot; tag and construct an object.</p> <p>In practice, this type is only useful to denote the equivalent of a &quot;void&quot; return value from a function. The type itself is not interchangeable with any of the other data-types.</p> </dd> 
<dt>RPC::XML::base64</dt> 
<dd>Creates an object that encapsulates a chunk of data that will be treated as base-64 for transport purposes. The value may be passed in as either a string or as a scalar reference. Additionally, a second (optional) parameter may be passed, that if true identifies the data as already base-64 encoded. If so, the data is decoded before storage. The &quot;value&quot; method returns decoded data, and the &quot;as_string&quot; method encodes it before stringification. <p>Alternately, the constructor may be given an open filehandle argument instead of direct data. When this is the case, the data is never read into memory in its entirety, unless the &quot;value&quot; or &quot;as_string&quot; methods are called. This allows the manipulation of arbitrarily-large Base-64-encoded data chunks. In these cases, the flag (optional second argument) is still relevant, but the data is not pre-decoded if it currently exists in an encoded form. It is only decoded as needed. Note that the filehandle passed must be open for reading, at least. It will not be written to, but it will be read from. The position within the file will be preserved between operations.</p> <p>Because of this, this class supports a special method called &quot;to_file&quot;, that takes one argument. The argument may be either an open, writable filehandle or a string. If it is a string, &quot;to_file&quot; will attempt to open it as a file and write the <i>decoded</i> data to it. If the argument is a an open filehandle, the data will be written to it without any pre- or post-adjustment of the handle position (nor will it be closed upon completion). This differs from the &quot;serialize&quot; method in that it always writes the decoded data (where the other always writes encoded data), and in that the XML opening and closing tags are not written. The return value of &quot;to_file&quot; is the size of the data written in bytes.</p> </dd> 
<dt>RPC::XML::array</dt> 
<dd>Creates an array object. The constructor takes zero or more data-type instances as arguments, which are inserted into the array in the order specified. &quot;value&quot; returns an array reference of native Perl types. If a non-null value is passed as an argument to &quot;value()&quot;, then the array reference will contain datatype objects (a shallow rather than deep copy).</dd> 
<dt>RPC::XML::struct</dt> 
<dd>Creates a struct object, the analogy of a hash table in Perl. The keys are ordinary strings, and the values must all be data-type objects. The &quot;value&quot; method returns a hash table reference, with native Perl types in the values. Key order is not preserved. Key strings are now encoded for special XML characters, so the use of such (&quot;&lt;&quot;, &quot;&gt;&quot;, etc.) should be transparent to the user. If a non-null value is passed as an argument to &quot;value()&quot;, then the hash reference will contain the datatype objects rather than native Perl data (a shallow vs. deep copy, as with the array type above). <p>When creating <b>RPC::XML::struct</b> objects, there are two ways to pass the content in for the new object: Either an existing hash reference may be passed, or a series of key/value pairs may be passed. If a reference is passed, the existing data is copied (the reference is not re-blessed), with the values encoded into new objects as needed.</p> </dd> 
<dt>RPC::XML::fault</dt> 
<dd>A fault object is a special case of the struct object that checks to ensure that there are two keys, &quot;faultCode&quot; and &quot;faultString&quot;. <p>As a matter of convenience, since the contents of a <b>RPC::XML::fault</b> structure are specifically defined, the constructor may be called with exactly two arguments, the first of which will be taken as the code, and the second as the string. They will be converted to RPC::XML types automatically and stored by the pre-defined key names.</p> <p>Also as a matter of convenience, the fault class provides the following accessor methods for directly retrieving the integer code and error string from a fault object:</p> </dd>
</dl> <dl> 
<dt>code</dt> 
 
<dt>string</dt> 

</dl> <p>Both names should be self-explanatory. The values returned are Perl values, not <b>RPC::XML</b> class instances.</p> <h3>Message Classes</h3>
<p>The message classes are used both for constructing messages for outgoing communication as well as representing the parsed contents of a received message. Both implement the following methods:</p>
<dl> 
<dt>new</dt> 
<dd>This is the constructor method for the two message classes. The response class may have only a single value (as a response is currently limited to a single return value), and requests may have as many arguments as appropriate. In both cases, the arguments are passed to the exported &quot;smart_encode&quot; routine described earlier.</dd> 
<dt>as_string</dt> 
<dd>Returns the message object expressed as an XML document. The document will be lacking in linebreaks and indention, as it is not targeted for human reading.</dd> 
<dt>serialize($filehandle)</dt> 
<dd>Serialize the message to the given file-handle. This avoids creating the entire XML message within memory, which may be relevant if there is especially-large Base-64 data within the message.</dd> 
<dt>length</dt> 
<dd>Returns the total size of the message in bytes, used by the client and server classes to set the Content-Length header.</dd>
</dl>
<p>The two message-object classes are:</p>
<dl> 
<dt>RPC::XML::request</dt> 
<dd>This creates a request object. A request object expects the first argument to be the name of the remote routine being called, and all remaining arguments are the arguments to that routine. Request objects have the following methods (besides &quot;new&quot; and &quot;as_string&quot;):</dd>
</dl> <dl> 
<dt>name</dt> 
<dd>The name of the remote routine that the request will call.</dd> 
<dt>args</dt> 
<dd>Returns a list reference with the arguments that will be passed. No arguments will result in a reference to an empty list.</dd>
</dl> 
<dl> 
<dt>RPC::XML::response</dt> 
<dd>The response object is much like the request object in most ways. It may take only one argument, as that is all the specification allows for in a response. Responses have the following methods (in addition to &quot;new&quot; and &quot;as_string&quot;):</dd>
</dl> <dl> 
<dt>value</dt> 
<dd>The value the response is returning. It will be a RPC::XML data-type.</dd> 
<dt>is_fault</dt> 
<dd>A boolean test whether or not the response is signalling a fault. This is the same as taking the &quot;value&quot; method return value and testing it, but is provided for clarity and simplicity.</dd>
</dl>  <h2>DATES AND TIMES</h2>
<p>The XML-RPC specification refers to the date/time values as ISO 8601, but unfortunately got the syntax slightly wrong in the examples. However, since this is the published specification it is necessary to produce time-stamps that conform to this format. The specification implies that the only format for date/time values is:</p>

<pre>    YYYYMMDDThh:mm:ss
</pre>
<p>(Here, the &quot;T&quot; is literal, the rest represent elements of the date and time.) However, the ISO 8601 specification does not allow this particular format, and in generally is <i>considerably</i> more flexible than this. Yet there are implementations of the XML-RPC standard in other languages that rely on a strict interpretation of this format.</p>
<p>To accommodate this, the <b>RPC::XML</b> package only produces <b>dateTime.iso8601</b> values in the format given in the spec, with the possible addition of timezone information if the string used to create a <b>RPC::XML::datetime_iso8601</b> instance included a timezone offset. The string passed in to the constructor for that class must match:</p>

<pre>    \d\d\d\d-?\d\d-?\d\dT?\d\d:\d\d:\d\d([.,]\d+)?(Z|[-+]\d\d:\d\d)?
</pre>
<p>This pattern is also used by <b>smart_encode</b> to distinguish a date/time string from a regular string. Note that the &quot;T&quot; is optional here, as it is in the ISO 8601 spec. The timezone is optional, and if it is not given then UTC is assumed. The XML-RPC specification says not to assume anything about the timezone in the absence of one, but the format of ISO 8601 declares that that absence of an explicit timezone dictates UTC.</p>
<p>If you have DateTime::Format::ISO8601 installed, then <b>RPC::XML::datetime_iso8601</b> will fall back on it to try and parse any input strings that do not match the above pattern. If the string cannot be parsed by the <b>DateTime::Format::ISO8601</b> module, then the constructor returns <b>undef</b> and <b></b><b>$RPC::XML::ERROR</b><b></b> is set.</p> <h2>DIAGNOSTICS</h2>
<p>All constructors (in all data classes) return &quot;undef&quot; upon failure, with the error message available in the package-global variable <b></b><b>$RPC::XML::ERROR</b><b></b>.</p> <h2>GLOBAL VARIABLES</h2>
<p>The following global variables may be changed to control certain behavior of the library. All variables listed below may be imported into the application namespace when you &quot;use&quot; <b>RPC::XML</b>:</p>
<dl> 
<dt>$ENCODING</dt> 
<dd>This variable controls the character-set encoding reported in outgoing XML messages. It defaults to &quot;us-ascii&quot;, but may be set to any value recognized by XML parsers.</dd> 
<dt>$FORCE_STRING_ENCODING</dt> 
<dd>By default, &quot;smart_encode&quot; uses heuristics to determine what encoding is required for a data type. For example, 123 would be encoded as &quot;int&quot;, where 3.14 would be encoded as &quot;double&quot;. In some situations it may be handy to turn off all these heuristics, and force encoding of &quot;string&quot; on all data types encountered during encoding. Setting this flag to &quot;true&quot; will do just that. <p>Defaults to &quot;false&quot;.</p> </dd> 
<dt>$ALLOW_NIL</dt> 
<dd>By default, the XML-RPC &quot;nil&quot; extension is not supported. Set this to a non-false value to allow use of nil values. Data objects that are &quot;nil&quot; are represented as <b>undef</b> by Perl. See &quot;The nil Datatype&quot;.</dd>
</dl> <h2>CAVEATS</h2>
<p>This began as a reference implementation in which clarity of process and readability of the code took precedence over general efficiency. It is now being maintained as production code, but may still have parts that could be written more efficiently.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML::Client, RPC::XML::Server</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &lt;rjray@blackperl.com&gt;</p>

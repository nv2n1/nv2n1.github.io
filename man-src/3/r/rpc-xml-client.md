---
title: "RPC::XML::Client(3)"
name: "rpc-xml-client"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc-xml-client/"
description: "RPC::XML::Client – An XML-RPC client class"
---

<p>RPC::XML::Client – An XML-RPC client class</p> <h2>SYNOPSIS</h2>
<pre><code>    require RPC::XML;
    require RPC::XML::Client;
    $cli = RPC::XML::Client-&gt;new('http://www.localhost.net/RPCSERV');
    $resp = $cli-&gt;send_request('system.listMethods');
    print ref $resp ? join(', ', @{$resp-&gt;value}) : "Error: $resp";</code></pre><h2>DESCRIPTION</h2>
<p>This is an XML-RPC client built upon the <b>RPC::XML</b> data classes, and using <b>LWP::UserAgent</b> and <b>HTTP::Request</b> for the communication layer. This client supports the full XML-RPC specification.</p> <h2>SUBROUTINES/METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt>new (URI [, ARGS])</dt> 
<dd>Creates a new client object that will route its requests to the URL provided. The constructor creates a <b>HTTP::Request</b> object and a <b>LWP::UserAgent</b> object, which are stored on the client object. When requests are made, these objects are ready to go, with the headers set appropriately. The return value of this method is a reference to the new object. The &quot;URI&quot; argument may be a string or an object from the <b>URI</b> class from CPAN. <p>Any additional arguments are treated as key-value pairs. Most are attached to the object itself without change. The following are recognized by &quot;new&quot; and treated specially:</p> </dd>
</dl> <dl> 
<dt>parser</dt> 
<dd>If this parameter is passed, the value following it is expected to be an array reference. The contents of that array are passed to the <b>new</b> method of the <b>RPC::XML::ParserFactory</b>-generated object that the client object caches for its use. See the <b>RPC::XML::ParserFactory</b> manual page for a list of recognized parameters to the constructor.</dd> 
<dt>useragent</dt> 
<dd>This is similar to the &quot;parser&quot; argument above, and also expects an array reference to follow it. The contents are passed to the constructor of the <b>LWP::UserAgent</b> class when creating that component of the client object. See the manual page for <b>LWP::UserAgent</b> for supported values.</dd> 
<dt>error_handler</dt> 
<dd>If passed, the value must be a code reference that will be invoked when a request results in a transport-level error. The closure will receive a single argument, the text of the error message from the failed communication attempt. It is expected to return a single value (assuming it returns at all).</dd> 
<dt>fault_handler</dt> 
<dd>If passed, the value must be a code reference. This one is invoked when a request results in a fault response from the server. The closure will receive a single argument, a <b>RPC::XML::fault</b> instance that can be used to retrieve the code and text-string of the fault. It is expected to return a single value (if it returns at all).</dd> 
<dt>combined_handler</dt> 
<dd>If this parameter is specified, it too must have a code reference as a value. It is installed as the handler for both faults and errors. Should either of the other parameters be passed in addition to this one, they will take precedence over this (more-specific wins out over less). As a combined handler, the closure will get a string (non-reference) in cases of errors, and an instance of <b>RPC::XML::fault</b> in cases of faults. This allows the developer to install a simple default handler, while later providing a more specific one by means of the methods listed below.</dd> 
<dt>message_file_thresh</dt> 
<dd>If this key is passed, the value associated with it is assumed to be a numerical limit to the size of in-memory messages. Any out-bound request that would be larger than this when stringified is instead written to an anonynous temporary file, and spooled from there instead. This is useful for cases in which the request includes <b>RPC::XML::base64</b> objects that are themselves spooled from file-handles. This test is independent of compression, so even if compression of a request would drop it below this threshold, it will be spooled anyway. The file itself is created via File::Temp with UNLINK=&gt;1, so once it is freed the disk space is immediately freed.</dd> 
<dt>message_temp_dir</dt> 
<dd>If a message is to be spooled to a temporary file, this key can define a specific directory in which to open those files. If this is not given, then the &quot;tmpdir&quot; method from the <b>File::Spec</b> package is used, instead.</dd> 
<dt>request_as_string</dt> 
<dd>For aiding in debugging, you can pass this key with a non-false value to enable a step in each request cycle that saves a stringified version of the request XML as a private key on the client object. The request will be saved to the key &quot;_xmlrpc_request_as_string&quot;, and will endure until the next request is made by the client object.</dd>
</dl> <p>See the section on the effects of callbacks on return values, below.</p> <dl> 
<dt>uri ([URI])</dt> 
<dd>Returns the <b>URI</b> that the invoking object is set to communicate with for requests. If a string or &quot;URI&quot; class object is passed as an argument, then the URI is set to the new value. In either case, the pre-existing value is returned.</dd> 
<dt>useragent</dt> 
<dd>Returns the <b>LWP::UserAgent</b> object instance stored on the client object. It is not possible to assign a new such object, though direct access to it should allow for any header modifications or other needed operations.</dd> 
<dt>request</dt> 
<dd>Returns the <b>HTTP::Request</b> object. As with the above, it is not allowed to assign a new object, but access to this value should allow for any needed operations.</dd> 
<dt>simple_request (ARGS)</dt> 
<dd>This is a somewhat friendlier wrapper around the next routine (&quot;send_request&quot;) that returns Perl-level data rather than an object reference. The arguments may be the same as one would pass to the <b>RPC::XML::request</b> constructor, or there may be a single request object as an argument. The return value will be a native Perl value. If the return value is &quot;undef&quot;, an error has occurred and &quot;simple_request&quot; has placed the error message in the global variable &quot;<b>$RPC::XML::ERROR</b>&quot;.</dd> 
<dt>send_request (ARGS)</dt> 
<dd>Sends a request to the server and attempts to parse the returned data. The argument may be an object of the <b>RPC::XML::request</b> class, or it may be the arguments to the constructor for the request class. The return value will be either an error string or a data-type object. If the error encountered was a run-time error within the RPC request itself, then the call will return a &quot;RPC::XML::fault&quot; value rather than an error string. <p>If the return value from &quot;send_request&quot; is not a reference, then it can only mean an error on the client-side (a local problem with the arguments and/or syntax, or a transport problem). All data-type classes now support a method called &quot;is_fault&quot; that may be easily used to determine if the &quot;successful&quot; return value is actually a &quot;RPC::XML::fault&quot; without the need to use &quot;UNIVERSAL::ISA&quot;.</p> </dd> 
<dt>error_handler ([CODEREF])</dt> 
 
<dt>fault_handler ([CODEREF])</dt> 
 
<dt>combined_handler ([CODEREF])</dt> 
<dd>These accessor methods get (and possibly set, if CODEREF is passed) the specified callback/handler. The return value is always the current handler, even when setting a new one (allowing for later restoration, if desired).</dd> 
<dt>credentials (REALM, USERNAME, PASSWORD)</dt> 
<dd>This sets the username and password for a given authentication realm at the location associated with the current request URL. Needed if the RPC location is protected by Basic Authentication. Note that changing the target URL of the client object to a different (protected) location would require calling this with new credentials for the new realm (even if the value of $realm is identical at both locations).</dd> 
<dt>timeout ([INTEGER])</dt> 
<dd>Get or set the current time-out value on the underlying <b>LWP::UserAgent</b> object that this object uses for sending requests. This is just a proxy through to the method of the same name in the <b>LWP::UserAgent</b> class. The return value is the current time-out value (prior to change, if a new value is given).</dd> 
<dt>message_file_thresh</dt> 
 
<dt>message_temp_dir</dt> 
<dd>These methods may be used to retrieve or alter the values of the given keys as defined earlier for the &quot;new&quot; method.</dd>
</dl> <h3>Support for Content Compression</h3>
<p>The <b>RPC::XML::Server</b> class supports compression of requests and responses via the <b>Compress::Zlib</b> module available from CPAN. Accordingly, this class also supports compression. The methods used for communicating compression support should be compatible with the server and client classes from the <b>XMLRPC::Lite</b> class that is a part of the <b>SOAP::Lite</b> package (also available from CPAN).</p>
<p>Compression support is enabled (or not) behind the scenes; if the Perl installation has <b>Compress::Zlib</b>, then <b>RPC::XML::Client</b> can deal with compressed responses. However, since outgoing messages are sent before a client generally has the chance to see if a server supports compression, these are not compressed by default.</p>
<dl> 
<dt>compress_requests(BOOL)</dt> 
<dd>If a client is communicating with a server that is known to support compressed messages, this method can be used to tell the client object to compress any outgoing messages that are longer than the threshold setting in bytes.</dd> 
<dt>compress_thresh([MIN_LIMIT])</dt> 
<dd>With no arguments, returns the current compression threshold; messages smaller than this number of bytes will not be compressed, regardless of the above method setting. If a number is passed, this is set to the new lower-limit. The default value is 4096 (4k).</dd>
</dl> <h3>Callbacks and Return Values</h3>
<p>If a callback is installed for errors or faults, it will be called before either of &quot;send_request&quot; or &quot;simple_request&quot; return. If the callback calls <b>die</b> or otherwise interrupts execution, then there is no need to worry about the effect on return values. Otherwise, the return value of the callback becomes the return value of the original method (&quot;send_request&quot; or &quot;simple_request&quot;). Thus, all callbacks are expected, if they return at all, to return exactly one value. It is recommended that any callback return values conform to the expected return values. That is, an error callback would return a string, a fault callback would return the fault object.</p> <h2>DIAGNOSTICS</h2>
<p>All methods return some type of reference on success, or an error string on failure. Non-reference return values should always be interpreted as errors, except in the case of &quot;simple_request&quot;.</p> <h2>CAVEATS</h2>
<p>This began as a reference implementation in which clarity of process and readability of the code took precedence over general efficiency. It is now being maintained as production code, but may still have parts that could be written more efficiently.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-rpc-xml at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=RPC-XML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=RPC-XML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/RPC-XML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/RPC-XML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/RPC-XML&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/RPC-XML&gt;</p> </li> <li>Source code on GitHub <p>&lt;http://github.com/rjray/rpc-xml&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 2011 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>CREDITS</h2>
<p>The <b>XML-RPC</b> standard is Copyright (c) 1998-2001, UserLand Software, Inc. See &lt;http://www.xmlrpc.com&gt; for more information about the <b>XML-RPC</b> specification.</p> <h2>SEE ALSO</h2>
<p>RPC::XML, RPC::XML::Server</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &quot;&lt;rjray@blackperl.com&gt;&quot;</p>

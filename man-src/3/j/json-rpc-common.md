---
title: "JSON::RPC::Common(3)"
name: "json-rpc-common"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-rpc-common/"
description: "JSON::RPC::Common – Transport agnostic JSON RPC helper objects"
---

<p>JSON::RPC::Common – Transport agnostic JSON RPC helper objects</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>        # this is a simplistic example
        # you probably want to use L&lt;JSON::RPC::Common::Marshal::Text&gt; instead for
        # something like this.
        use JSON::RPC::Common::Procedure::Call;
        # deserialize whatever json text you have into json data:
        my $req = from_json($request_body);
        # inflate it and get a call object:
        my $call = JSON::RPC::Common::Procedure::Call-&gt;inflate($req);
        warn $call-&gt;version;
        # this will create a result object of the correct class/version/etc
        # "value" is the return result, regardless of version
        my $res = $call-&gt;return_result("value");
        # finally, convert back to json text:
        print to_json($res-&gt;deflate);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides abstractions for JSON-RPC 1.0, 1.1 (both variations) and 2.0 (formerly 1.2) Procedure Call and Procedure Return objects (formerly known as request and result), along with error objects. It also provides marshalling objects to convert the model objects into JSON text and HTTP requests/responses.</p>
<p>This module does not concern itself with the transport layer at all, so the JSON-RPC 1.1 and the alternative specification, which are very different on that level are implemented with the same class.</p> <h2>RANT</h2>
<p>While JSON-RPC 1.0 and JSON-RPC 2.0 are beautifully simple, the JSON-RPC 1.1 working draft, is most definitely not. It is a convoluted protocol, and also demands a lot more complexity from the responders on the server side (server side introspection (&quot;system.describe&quot;), strange things relating to positional vs. named params...).</p>
<p>Unfortunately it appears that JSON-RPC 1.1 is the most popular variant.</p>
<p>Since the client essentially chooses the version of the RPC to be used, for public APIs I reccomend that all versions be supported, but be aware that a 1.1-WD server &quot;MUST&quot; implement service description in order to be in compliance.</p>
<p>Anyway, enough bitching. I suggest making your servers 1.0+2.0, and your clients 2.0.</p> <h2>CLASSES</h2>
<p>There are various classes provided by JSON::RPC::Common.</p>
<p>They are designed for high reusability. All the classes are transport and representation agnostic except for JSON::RPC::Common::Marshal::Text and JSON::RPC::Common::Marshal::HTTP which are completely optional.</p> <h3>JSON::RPC::Common::Procedure::Call</h3>
<p>This class and its subclasses implement Procedure Calls (requests) for JSON-RPC 1.0, 1.1WD, 1.1-alt and 2.0.</p> <h3>JSON::RPC::Common::Procedure::Return</h3>
<p>This class and its subclasses implement Procedure Returns (results) for JSON-RPC 1.0, 1.1WD, 1.1-alt and 2.0.</p> <h3>JSON::RPC::Common::Procedure::Return::Error</h3>
<p>This class and its subclasses implement Procedure Return error objects for JSON-RPC 1.0, 1.1WD, 1.1-alt and 2.0.</p> <h3>JSON::RPC::Common::Marshal::Text</h3>
<p>A filter object that uses JSON to serialize procedure calls and returns to JSON text, including JSON-RPC standard error handling for deserialization failure.</p> <h3>JSON::RPC::Common::Marshal::HTTP</h3>
<p>A subclass of JSON::RPC::Common::Marshal::Text with additional methods for marshaling between HTTP::Requests and JSON::RPC::Common::Procedure::Call and HTTP::Response and JSON::RPC::Common::Procedure::Return.</p>
<p>Also knows how to handle JSON-RPC 1.1 &quot;GET&quot; encoded requests (for all versions), providing RESTish call semantics.</p> <h2>TODO</h2>
<ul> <li>JSON::RPC::Common::Handler, a generic dispatch table based handler, useful for when you don't want to just blindly call methods on certain objects using &quot;call&quot; in JSON::RPC::Common::Procedure::Call.</li> <li>JSON::RPC::Common::Errors, a class that will provide dictionaries of error codes for JSON-RPC 1.1 and 1.1-alt/2.0.</li> <li>An object model for JSON-RPC 1.1 service description. <p>SMD is required by most JSON-RPC 1.1 over HTTP clients.</p> <p>Since this is generally static, for now you can write one manually, see &lt;http://groups.google.com/group/json-rpc/web/simple-method-description-for-json-rpc-example&gt; for an example</p> </li> <li>Moose class to SMD translator</li> <li>MooseX::Storage enabled objects can serialize themselves into JSON, and should DWIM when used. JSON-RPC 1.0 class hints could be used here too.</li> <li>Convert to Squirrel for smaller deps and faster load time. Need to find a solution for roles and type constraints. Neither is relied on heavily.</li>
</ul> <h2>SEE ALSO</h2> <h3>On the Intertubes</h3>
<dl> 
<dt>JSON-RPC 1.0 specification</dt> 
<dd>&lt;http://json-rpc.org/wiki/specification&gt;</dd> 
<dt>JSON-RPC 1.1 working draft</dt> 
<dd>&lt;http://json-rpc.org/wd/JSON-RPC-1-1-WD-20060807.html&gt;</dd> 
<dt>JSON-RPC 1.1 alternative specification proposal</dt> 
<dd>&lt;http://groups.google.com/group/json-rpc/web/json-rpc-1-1-alt&gt;</dd> 
<dt>JSON-RPC 2.0 specification proposal</dt> 
<dd>&lt;http://groups.google.com/group/json-rpc/web/json-rpc-1-2-proposal&gt;</dd> 
<dt>Simplified encoding of JSON-RPC over HTTP</dt> 
<dd>&lt;http://groups.google.com/group/json-rpc/web/json-rpc-over-http&gt;</dd>
</dl> <h3>On the CPAN</h3>
<p>JSON, JSON::RPC, RPC::JSON, HTTP::Engine, CGI::JSONRPC</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman and others.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Net::OpenID::Extension(3)"
name: "net-openid-extension"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openid-extension/"
description: "Net::OpenID::Extension – Base class for OpenID extensions"
---

<p>Net::OpenID::Extension – Base class for OpenID extensions</p> <h2>VERSION</h2>
<p>version 1.20</p> <h2>METHODS</h2> <h3>CLASS-&gt;namespace_uris</h3>
<p>Return a hashref mapping namespace URIs to the aliases you will use to refer to them in the other methods. For example:</p>

<pre>    return {
        'http://example.com/some-extension' =&gt; 'someext',
    };
</pre> <h3>CLASS-&gt;new_request(@parameters)</h3>
<p>When your extension is added to the Net::OpenID::ClaimedIdentity object in consumer-land, this method will be called to create a request object. Any additional arguments passed when adding the extension will be passed through verbatim in @parameters.</p>
<p>The object you return here should at minimum provide the interface defined in Net::OpenID::ExtensionMessage.</p>
<p>You can return &quot;undef&quot; here if you have nothing useful to return.</p> <h3>CLASS-&gt;received_request(\%args)</h3>
<p>In server-land, when a caller asks for the request object for your extension this method will be called to create a request object. %args maps the aliases you returned from the &quot;namespace_uris&quot; method to a hashref of the key-value pairs provided in that namespace.</p>
<p>The object you return here should at minimum provide the interface defined in Net::OpenID::ExtensionMessage, and should behave identically to the corresponding object returned from &quot;new_request&quot;.</p>
<p>You can return &quot;undef&quot; here if you have nothing useful to return.</p> <h3>CLASS-&gt;new_response(@parameters)</h3>
<p>When your extension is added to the response in server-land, this method will be called to create a response object. Any additional arguments passed when adding the extension will be passed through verbatim in @parameters.</p>
<p>You can return &quot;undef&quot; here if you have nothing useful to return.</p> <h3>CLASS-&gt;received_response(\%args)</h3>
<p>In consumer-land, when a caller asks for the request object for your extension in Net::OpenID::VerifiedIdentity this method will be called to create a response object. %args maps the aliases you returned from the &quot;namespace_uris&quot; method to a hashref of the key-value pairs provided in that namespace.</p>
<p>You can return &quot;undef&quot; here if you have nothing useful to return.</p>

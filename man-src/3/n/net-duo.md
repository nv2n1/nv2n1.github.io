---
title: "Net::Duo(3)"
name: "net-duo"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo/"
description: "Net::Duo – API for Duo multifactor authentication service"
---

<p>Net::Duo – API for Duo multifactor authentication service</p> <h2>SYNOPSIS</h2>
<pre><code>    my $duo = Net::Duo-&gt;new({ key_file =&gt; '/path/to/keys.json' });
    my $reply = $duo-&gt;call_json('GET', '/auth/v2/check');</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>Net::Duo provides an object-oriented Perl interface for generic calls to one of the the Duo Security REST APIs. This module is intended primarily for use as a base class for more specialized Perl modules implementing the specific Duo APIs, but it can also be used directly to make generic API calls.</p>
<p>On failure, all methods throw a Net::Duo::Exception object. This can be interpolated into a string for a simple error message, or inspected with method calls for more details. This is also true of all methods in all objects in the Net::Duo namespace.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Net::Duo object. This should be used for all subsequent API calls. ARGS should be a hash reference with one or more of the following keys:</dd>
</dl> <dl> 
<dt>api_hostname</dt> 
<dd>The API hostname returned by Duo when the API integration was created. <p>This key is required if &quot;key_file&quot; is not set.</p> </dd> 
<dt>integration_key</dt> 
<dd>The integration key returned by Duo when the API integration was created. This is effectively the public &quot;username&quot; for this integration. <p>This key is required if &quot;key_file&quot; is not set.</p> </dd> 
<dt>key_file</dt> 
<dd>The path to a file in JSON format that contains the key and hostname data for a Duo integration. This file should contain one JSON object with keys &quot;integration_key&quot;, &quot;secret_key&quot;, and &quot;api_hostname&quot;. These are the three data values that are returned when one creates a new Duo API integration. <p>Be aware that the &quot;secret_key&quot; value in this file is security-sensitive information equivalent to a password. Anyone in possession of that key has complete control of all data and actions to which the integration has access.</p> <p>Either this key or all of &quot;integration_key&quot;, &quot;secret_key&quot;, and &quot;api_hostname&quot; must be provided. If both this key and some of those keys are provided, their values will override the values retrieved from the &quot;key_file&quot; file.</p> </dd> 
<dt>secret_key</dt> 
<dd>The secret key returned by Duo when the API integration was created. This is security-sensitive information equivalent to a password. Anyone in possession of that key has complete control of all data and actions to which the integration has access. Do not hard-code this into programs; instead, read it from a file with appropriate permissions or retrieve it via some other secure mechanism. <p>This key is required if &quot;key_file&quot; is not set.</p> </dd> 
<dt>user_agent</dt> 
<dd>The user agent to use for all requests. This should be a Perl object that supports the same API as LWP::UserAgent. <p>Normally, the caller will not provide this key, in which case Net::Duo will create an LWP::UserAgent object internally to use to make Duo API calls. This argument is provided primarily so that the user agent can be overridden for unit testing.</p> </dd>
</dl>  <h2>INSTANCE METHODS</h2>
<dl> 
<dt>call(METHOD, PATH[, ARGS])</dt> 
<dd>Make a generic Duo API call, with no assumptions about the response. <p>This is a low-level escape hatch to make any Duo API call that this module does not know about, regardless of what format in which it returns its results. The caller will have to provide all of the details (HTTP method, URL path, and all arguments as a reference to a hash of key/value pairs). The URL path must start with a slash.</p> <p>The return value is the resulting HTTP::Response object from the web API call. No error checking will be performed. The caller is responsible for examining the HTTP::Response object for any problems, including internal or HTTP errors.</p> <p>Most Duo API calls return structured JSON and follow a standard pattern for indicating errors. For those calls, use <b>call_json()</b> instead of this method. <b>call()</b> is needed only for the small handful of API calls that do not return JSON in that format, such as the Auth API &quot;/logo&quot; endpoint.</p> </dd> 
<dt>call_json(METHOD, PATH[, ARGS])</dt> 
<dd>Make a generic Duo API call that returns a JSON response. <p>This is the escape hatch to use to make any Duo API call that this module does not know about. The caller will have to provide all of the details (HTTP method, URL path, and all arguments as a reference to a hash of key/value pairs). The URL path must start with a slash.</p> <p>The return value will be only the value of the response key from the returned JSON. This method still handles checking the &quot;stat&quot; value from Duo and throwing a Net::Duo::Exception object on call failure.</p> <p>This method cannot be used with the small handful of API calls that do not return JSON, such as the Auth API &quot;/logo&quot; endpoint.</p> </dd> 
<dt>call_json_paged(METHOD, PATH[, ARGS])</dt> 
<dd>The same as <b>call_json()</b>, except for endpoints that require pagination. This will make repeated calls to <b>call_json()</b> with increasing offsets until it has retrieved all of the objects, and then return them all as a single response. It always uses a &quot;limit&quot; setting of 500.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copyright 2019 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Duo Auth API &lt;https://www.duo.com/docs/authapi&gt;</p>
<p>Duo Admin API &lt;https://www.duo.com/docs/adminapi&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>

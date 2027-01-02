---
title: "Net::Duo::Auth(3)"
name: "net-duo-auth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-auth/"
description: "Net::Duo::Auth – Perl interface for the Duo Auth API"
---

<p>Net::Duo::Auth – Perl interface for the Duo Auth API</p> <h2>SYNOPSIS</h2>
<pre><code>    my $duo = Net::Duo::Auth-&gt;new({ key_file =&gt; '/path/to/keys.json' });
    my $timestamp = $duo-&gt;check;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>Net::Duo::Auth is an implementation of the Duo Auth REST API for Perl. Method calls correspond to endpoints in the REST API. Its goal is to provide a native, natural interface for all Duo operations in the API from inside Perl, while abstracting away as many details of the API as can be reasonably handled automatically.</p>
<p>Currently, only a tiny number of available methods are implemented.</p>
<p>For calls that return complex data structures, the return from the call will generally be an object in the Net::Duo::Auth namespace. These objects all have methods matching the name of the field in the Duo API documentation that returns that field value. Where it makes sense, there will also be a method with the same name but with &quot;set_&quot; prepended that changes that value. No changes are made to the Duo record itself until the <b>commit()</b> method is called on the object, which will make the underlying Duo API call to update the data.</p>
<p>On failure, all methods throw a Net::Duo::Exception object. This can be interpolated into a string for a simple error message, or inspected with method calls for more details. This is also true of all methods in all objects in the Net::Duo namespace.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Net::Duo::Auth object, which is used for all subsequent calls. This constructor is inherited from Net::Duo. See Net::Duo for documentation of the possible arguments.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>auth(ARGS)</dt> 
<dd>Perform a Duo synchronous authentication. <p>The user will be authenticated given the factor and additional information provided in ARGS. The call will not return until the user has authenticated or the call has failed for some reason. To do long-polling instead, see <b>auth_async()</b>.</p> <p>ARGS should be a reference to a hash. The following keys may always be present:</p> </dd>
</dl> <dl> 
<dt>user_id</dt> 
<dd>The Duo ID of the user to authenticate. Either this or &quot;username&quot;, but only one or the other, must be specified.</dd> 
<dt>username</dt> 
<dd>The username of the user to authenticate. Either this or &quot;username&quot;, but only one or the other, must be specified.</dd> 
<dt>factor</dt> 
<dd>The authentication factor to use, chosen from &quot;push&quot;, &quot;passcode&quot;, or &quot;phone&quot;, or &quot;auto&quot; to use whichever of &quot;push&quot; or &quot;phone&quot; appears best for this user's devices according to Duo. Required.</dd> 
<dt>ipaddr</dt> 
<dd>The IP address of the user, used for logging and to support sending an &quot;allow&quot; response without further verification if the user is coming from a trusted network as configured in the integration.</dd>
</dl> <p>Additional keys may be present depending on &quot;factor&quot;. For a &quot;factor&quot; value of &quot;push&quot;:</p>
<dl> 
<dt>device</dt> 
<dd>The ID of the device to which to send the push notification, or &quot;auto&quot; to send to the first push-capable device. Optional, defaulting to &quot;auto&quot;.</dd> 
<dt>type</dt> 
<dd>This string is displayed in the Duo Mobile app before the word &quot;request&quot;. The default is &quot;Login&quot;, so the phrase &quot;Login request&quot; appears in the push notification text and on the request details screen. You may want to specify &quot;Transaction&quot;, &quot;Transfer&quot;, etc. Optional.</dd> 
<dt>display_username</dt> 
<dd>String to display in Duo Mobile in place of the user's Duo username. Optional.</dd> 
<dt>pushinfo</dt> 
<dd>A reference to a list of additional key/value pairs to display to the user as part of the authentication request. For example:  <pre>    { pushinfo =&gt; [from =&gt; 'login portal', domain =&gt; 'example.com'] }
    </pre> <p>This is a list rather than a hash so that it preserves the order of arguments, but there should always be an even number of members in the list.</p> </dd>
</dl> <p>For a &quot;factor&quot; value of &quot;passcode&quot;:</p>
<dl> 
<dt>passcode</dt> 
<dd>The passcode to validate. Required.</dd>
</dl> <p>For a &quot;factor&quot; value of &quot;phone&quot;:</p>
<dl> 
<dt>phone</dt> 
<dd>The ID of the device to call, or &quot;auto&quot; to call the first available device. Optional and defaults to &quot;auto&quot;.</dd>
</dl> <p>In a scalar context, this method returns true if the user was successfully authenticated and false if authentication failed for any reason. In a list context, the same status argument is returned as the first member of the list, and the second member of the list will be a reference to a hash of additional data. Possible keys are:</p>
<dl> 
<dt>status</dt> 
<dd>String detailing the progress or outcome of the authentication attempt.</dd> 
<dt>status_msg</dt> 
<dd>A string describing the result of the authentication attempt. If the authentication attempt was denied, it may identify a reason. This string is intended for display to the user.</dd> 
<dt>trusted_device_token</dt> 
<dd>If the trusted devices option is enabled for this account, returns a token for a trusted device that can later be passed to the Duo &quot;preauth&quot; endpoint.</dd>
</dl> <p>If you are looking for the Duo &quot;sms&quot; factor type, use the <b>send_sms_passcodes()</b> method instead.</p> <dl> 
<dt>auth_async(ARGS)</dt> 
<dd>Perform a Duo asynchronous authentication. <p>An authentication attempt will be started for a user according to the information provided in ARGS. The return value from this call will be a Net::Duo::Admin::Async object, which provides a <b>status()</b> method, to get the status of the authentication, and an <b>id()</b> method, to recover the underlying transaction ID. This approach allows the application to get the authentication status at each stage, instead of receiving no information until the authentication has succeeded or failed.</p> <p>ARGS should be a reference to a hash with the same parameters as were specified for the &quot;<b>auth()</b>&quot; method.</p> </dd> 
<dt><b>check()</b></dt> 
<dd>Calls the Duo &quot;check&quot; endpoint. This can be used as a simple check that all of the integration arguments are correct and the client can authenticate to the Duo authentication API. On success, it returns the current time on the Duo server in seconds since UNIX epoch.</dd> 
<dt>send_sms_passcodes(USERNAME[, DEVICE])</dt> 
<dd>Send a new batch of passcodes to the specified user via SMS. By default, the passcodes will be sent to the first SMS-capable device (the Duo &quot;auto&quot; behavior). The optional second argument specifies a device ID to which to send the passcodes. Any failure will result in an exception.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Duo Auth API &lt;https://www.duo.com/docs/authapi&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>

---
title: "Net::Duo::Admin(3)"
name: "net-duo-admin"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-duo-admin/"
description: "Net::Duo::Admin – Perl interface for the Duo Admin API"
---

<p>Net::Duo::Admin – Perl interface for the Duo Admin API</p> <h2>SYNOPSIS</h2>
<pre><code>    my $duo = Net::Duo::Admin-&gt;new({ key_file =&gt; '/path/to/keys.json' });
    my @users = $duo-&gt;users;</code></pre><h2>REQUIREMENTS</h2>
<p>Perl 5.14 or later and the modules HTTP::Request and HTTP::Response (part of HTTP::Message), JSON, LWP (also known as libwww-perl), Perl6::Slurp, Sub::Install, and URI::Escape (part of URI), all of which are available from CPAN.</p> <h2>DESCRIPTION</h2>
<p>Net::Duo::Admin is an implementation of the Duo Admin REST API for Perl. Method calls correspond to endpoints in the REST API. Its goal is to provide a native, natural interface for all Duo operations in the API from inside Perl, while abstracting away as many details of the API as can be reasonably handled automatically.</p>
<p>Currently, only a tiny number of available methods are implemented.</p>
<p>For calls that return complex data structures, the return from the call will generally be an object in the Net::Duo::Admin namespace. These objects all have methods matching the name of the field in the Duo API documentation that returns that field value. Where it makes sense, there will also be a method with the same name but with &quot;set_&quot; prepended that changes that value. No changes are made to the Duo record itself until the <b>commit()</b> method is called on the object, which will make the underlying Duo API call to update the data.</p>
<p>Some objects have associated lists of other objects. For example, a user has a list of phones and a list of tokens. Wherever this pattern occurs, new objects can be added to that list with a method starting with &quot;add_&quot; and removed with a method starting with &quot;remove_&quot;. These changes are pushed to Duo immediately and do not wait for the next <b>commit()</b>.</p>
<p>On failure, all methods throw a Net::Duo::Exception object. This can be interpolated into a string for a simple error message, or inspected with method calls for more details. This is also true of all methods in all objects in the Net::Duo namespace.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Net::Duo::Admin object, which is used for all subsequent calls. This constructor is inherited from Net::Duo. See Net::Duo for documentation of the possible arguments.</dd>
</dl> <h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>integrations()</b></dt> 
<dd>Retrieves all the integrations currently present in this Duo account and returns them as a list of Net::Duo::Admin::Integration objects. Be aware that this list may be quite long if the Duo account supports many integrations, and the entire list is read into memory.</dd> 
<dt>logs_administrator([MINTIME])</dt> 
<dd>Returns a list of administrative actions. Each member of this list will be a reference to a hash with the following keys:</dd>
</dl> <dl> 
<dt>timestamp</dt> 
<dd>The time of the event in seconds since UNIX epoch.</dd> 
<dt>username</dt> 
<dd>The username of the administrator, or &quot;API&quot; if the action was performed via the Admin API.</dd> 
<dt>action</dt> 
<dd>The administrator action. See the Duo Admin API documentation for a full list of valid values.</dd> 
<dt>object</dt> 
<dd>An identifier for the object that was acted on. What fields are used as an identifier will vary by type of object.</dd> 
<dt>description</dt> 
<dd>The details of what was changed.</dd>
</dl> <p>At most 1,000 log entries will be returned. If MINTIME is provided, only records with a time stamp after MINTIME will be returned. All records can therefore be retrieved by calling this method repeatedly, first with no MINTIME and then with MINTIME matching the timestamp of the last returned record from the previous call.</p> <dl> 
<dt>logs_authentication([MINTIME])</dt> 
<dd>Returns a list of authentication attempts. Each member of the list will be a reference to a hash with the following keys:</dd>
</dl> <dl> 
<dt>timestamp</dt> 
<dd>The time of the event in seconds since UNIX epoch.</dd> 
<dt>username</dt> 
<dd>The authenticating user's username.</dd> 
<dt>factor</dt> 
<dd>The authentication factor, chosen from &quot;phone call&quot;, &quot;passcode&quot;, &quot;bypass code&quot;, &quot;sms passcode&quot;, &quot;sms refresh&quot;, or &quot;duo push&quot;.</dd> 
<dt>result</dt> 
<dd>The result of the authentication, chosen from &quot;success&quot;, &quot;failure&quot;, &quot;error&quot;, or &quot;fraud&quot;.</dd> 
<dt>ip</dt> 
<dd>The IP address from which the authentication attempt originated.</dd> 
<dt>integration</dt> 
<dd>The name of the integration from which the authentication attempt originated.</dd>
</dl> <p>At most 1,000 authentication log entries will be returned. If MINTIME is provided, only records with a time stamp after MINTIME will be returned. All records can therefore be retrieved by calling this method repeatedly, first with no MINTIME and then with MINTIME matching the timestamp of the last returned record from the previous call.</p> <dl> 
<dt>logs_telephony([MINTIME])</dt> 
<dd>Returns a list of telephony events. Each member of this list will be a reference to a hash with the following keys:</dd>
</dl> <dl> 
<dt>timestamp</dt> 
<dd>The time of the event in seconds since UNIX epoch.</dd> 
<dt>context</dt> 
<dd>How this telephony event was initiated. This will be one of &quot;administrator login&quot;, &quot;authentication&quot;, &quot;enrollment&quot;, or &quot;verify&quot;.</dd> 
<dt>type</dt> 
<dd>The event type. One of &quot;sms&quot; or &quot;phone&quot;.</dd> 
<dt>phone</dt> 
<dd>The phone number that initiated this event.</dd> 
<dt>credits</dt> 
<dd>How many telephony credits this event cost.</dd>
</dl> <p>At most 1,000 log entries will be returned. If MINTIME is provided, only records with a time stamp after MINTIME will be returned. All records can therefore be retrieved by calling this method repeatedly, first with no MINTIME and then with MINTIME matching the timestamp of the last returned record from the previous call.</p> <dl> 
<dt>user(USERNAME)</dt> 
<dd>Retrieves a single user by username and returns it as a Net::Duo::Admin::User object if found. If no user with that username exists, returns undef, and does not throw an exception.</dd> 
<dt><b>users()</b></dt> 
<dd>Retrieves all the users currently present in this Duo account and returns them as a list of Net::Duo::Admin::User objects. Be aware that this list may be quite long and consume a lot of resources for accounts with many users.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copyright 2019 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>Duo Auth API &lt;https://www.duo.com/docs/authapi&gt;</p>
<p>This module is part of the Net::Duo distribution. The current version of Net::Duo is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/net-duo/&gt;.</p>

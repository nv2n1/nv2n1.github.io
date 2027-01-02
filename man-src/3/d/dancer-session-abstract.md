---
title: "Dancer::Session::Abstract(3)"
name: "dancer-session-abstract"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-session-abstract/"
description: "Dancer::Session::Abstract – abstract class for session engine"
---

<p>Dancer::Session::Abstract – abstract class for session engine</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>This virtual class describes how to build a session engine for Dancer. This is done in order to allow multiple session storage backends with a common interface.</p>
<p>Any session engine must inherit from Dancer::Session::Abstract and implement the following abstract methods.</p> <h3>Configuration</h3>
<p>These settings control how a session acts.</p>
<p><i>session_name</i></p>
<p>The default session name is &quot;dancer_session&quot;. This can be set in your config file:</p>

<pre>    setting session_name: &quot;mydancer_session&quot;
</pre>
<p><i>session_domain</i></p>
<p>Allows you to set the domain property on the cookie, which will override the default. This is useful for setting the session cookie's domain to something like &quot;.domain.com&quot; so that the same cookie will be applicable and usable across subdomains of a base domain.</p>
<p><i>session_secure</i></p>
<p>The user's session id is stored in a cookie. If true, this cookie will be made &quot;secure&quot; meaning it will only be served over https.</p>
<p><i>session_expires</i></p>
<p>When the session should expire. The format is either the number of seconds in the future, or the human readable offset from &quot;expires&quot; in Dancer::Cookie.</p>
<p>By default, there is no expiration.</p>
<p><i>session_is_http_only</i></p>
<p>This setting defaults to 1 and instructs the session cookie to be created with the &quot;HttpOnly&quot; option active, meaning that JavaScript will not be able to access to its value.</p> <h3>Abstract Methods</h3>
<dl> 
<dt><b>retrieve($id)</b></dt> 
<dd>Look for a session with the given id, return the session object if found, undef if not.</dd> 
<dt><b>create()</b></dt> 
<dd>Create a new session, return the session object.</dd> 
<dt><b>flush()</b></dt> 
<dd>Write the session object to the storage engine.</dd> 
<dt><b>destroy()</b></dt> 
<dd>Remove the current session object from the storage engine.</dd> 
<dt><b>session_name</b> (optional)</dt> 
<dd>Returns a string with the name of cookie used for storing the session ID. <p>You should probably not override this; the user can control the cookie name using the &quot;session_name&quot; setting.</p> </dd> 
<dt><b>get_value($key)</b></dt> 
<dd>Retrieves the value associated with the key.</dd> 
<dt><b>set_value($key, </b><b>$value</b><b>)</b></dt> 
<dd>Stores the value associated with the key.</dd>
</dl> <h3>Inherited Methods</h3>
<p>The following methods are not supposed to be overloaded, they are generic and should be OK for each session engine.</p>
<dl> 
<dt><b>build_id</b></dt> 
<dd>Build a new uniq id.</dd> 
<dt><b>read_session_id</b></dt> 
<dd>Reads the session ID from the cookie, ensuring it's syntactically valid.</dd> 
<dt><b>write_session_id</b></dt> 
<dd>Write the current session id to the &quot;dancer.session&quot; cookie.</dd> 
<dt><b>is_lazy</b></dt> 
<dd>Default is false. If true, session data will not be flushed after every modification and the session engine (or application) will need to ensure that a flush is called before the end of the request.</dd>
</dl> <h2>SPEC</h2>
<dl> 
<dt><b>role</b></dt> 
<dd>A Dancer::Session object represents a session engine and should provide anything needed to manipulate a session, whatever its storing engine is.</dd> 
<dt><b>id</b></dt> 
<dd>The session id will be written to a cookie, by default named &quot;dancer.session&quot;, it is assumed that a client must accept cookies to be able to use a session-aware Dancer webapp. (The cookie name can be change using the &quot;session_name&quot; config setting.)</dd> 
<dt><b>storage engine</b></dt> 
<dd>When the session engine is enabled, a <i>before</i> filter takes care to initialize the appropriate session engine (according to the setting &quot;session&quot;). <p>Then, the filter looks for a cookie named &quot;dancer.session&quot; (or whatever you've set the &quot;session_name&quot; setting to, if you've used it) in order to <i>retrieve</i> the current session object. If not found, a new session object is <i>created</i> and its id written to the cookie.</p> <p>Whenever a session call is made within a route handler, the singleton representing the current session object is modified.</p> <p>A <i>flush</i> is made to the session object after every modification unless the session engine overrides the &quot;is_lazy&quot; method to return true.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

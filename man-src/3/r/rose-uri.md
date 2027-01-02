---
title: "Rose::URI(3)"
name: "rose-uri"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-uri/"
description: "Rose::URI – A URI class that allows easy and efficient manipulation of URI components."
---

<p>Rose::URI – A URI class that allows easy and efficient manipulation of URI components.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Rose::URI;
    $uri = Rose::URI-&gt;new('http://un:pw@foo.com/bar/baz?a=1&amp;b=two+3');
    $scheme = $uri-&gt;scheme;
    $user   = $uri-&gt;username;
    $pass   = $uri-&gt;password;
    $host   = $uri-&gt;host;
    $path   = $uri-&gt;path;
    ...
    $b = $uri-&gt;query_param('b');  # $b = "two 3"
    $a = $uri-&gt;query_param('a');  # $a = 1
    $uri-&gt;query_param_delete('b');
    $uri-&gt;query_param('c' =&gt; 'blah blah');
    ...
    print $uri;</code></pre><h2>DESCRIPTION</h2>
<p>Rose::URI is an alternative to URI. The important differences are as follows.</p>
<p>Rose::URI provides a rich set of query string manipulation methods. Query parameters can be added, removed, and checked for their existence. URI allows the entire query to be set or returned as a whole via the query_form or query methods, and the URI::QueryParam module provides a few more methods for query string manipulation.</p>
<p>Rose::URI supports query parameters with multiple values (e.g. &quot;a=1&amp;a=2&quot;). URI has limited support for this through query_form's list return value. Better methods are available in URI::QueryParam.</p>
<p>Rose::URI uses Apache's C-based URI parsing and HTML escaping functions when running in a mod_perl 1.x web server environment.</p>
<p>Rose::URI stores each URI &quot;in pieces&quot; (scheme, host, path, etc.) and then assembles those pieces when the entire URI is needed as a string. This technique is based on the assumption that the URI will be manipulated many more times than it is stringified. If this is not the case in your usage scenario, then URI may be a better alternative.</p>
<p>Now some similarities: both classes use the overload module to allow &quot;magic&quot; stringification. Both URI and Rose::URI objects can be printed and compared as if they were strings.</p>
<p>Rose::URI actually uses the URI class to do the heavy lifting of parsing URIs when not running in a mod_perl 1.x environment.</p>
<p>Finally, a caveat: Rose::URI supports only &quot;http&quot;-like URIs. This includes ftp, http, https, and other similar looking URIs. URI supports many more esoteric URI types (gopher, mailto, etc.) If you need to support these formats, use URI instead.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new [ URI | PARAMS ]</b></dt> 
<dd>Constructs a URI object based on URI or PARAMS, where URI is a string and PARAMS are described below. Returns a new Rose::URI object. <p>The query string portion of the URI argument may use either &quot;&amp;&quot; or &quot;;&quot; as the parameter separator. Examples:</p>  <pre>    $uri = Rose::URI-&gt;new('/foo?a=1&amp;b=2');
    $uri = Rose::URI-&gt;new('/foo?a=1;b=2'); # same thing
    </pre> <p>The query_param_separator parameter determines what is used when the query string (or the whole URI) is output as a string later.</p> <p>Rose::URI uses URI or Apache::URI (when running under mod_perl 1.x) to do its URI string parsing.</p> <p>Valid PARAMS are:</p>  <pre>    fragment
    host
    password
    path
    port
    query
    scheme
    username
    query_param_separator
    </pre> <p>Which correspond to the following URI pieces:</p>  <pre>    &lt;scheme&gt;://&lt;username:password&gt;@&lt;path&gt;?&lt;query&gt;#&lt;fragment&gt;
    </pre> <p>All the above parameters accept strings. See below for more information about the query parameter. The query_param_separator parameter determines the separator used when constructing the query string. It is &quot;&amp;&quot; by default (e.g. &quot;a=1&amp;b=2&quot;)</p> </dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_omit_empty_query_params [BOOL]</b></dt> 
<dd>Get or set a boolean value that determines whether or not query parameters with &quot;empty&quot; (that is, undef or zero-length) values will be omitted from the query string by default. The default value is false.</dd> 
<dt><b>default_query_param_separator [CHARACTER]</b></dt> 
<dd>Get or set the character used to separate query parameters in the stringified version of Rose::URI objects. Defaults to &quot;&amp;&quot;.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>abs [BASE]</b></dt> 
<dd>This method exists solely for compatibility with URI. <p>Returns an absolute Rose::URI object. If the current URI is already absolute, then a reference to it is simply returned. If the current URI is relative, then a new absolute URI is constructed by combining the URI and the BASE, and returned.</p> </dd> 
<dt><b>as_string</b></dt> 
<dd>Returns the URI as a string. The string is &quot;URI escaped&quot; (reserved URI characters are replaced with %xx sequences), but not &quot;HTML escaped&quot; (ampersands are not escaped, for example).</dd> 
<dt><b>clone</b></dt> 
<dd>Returns a copy of the Rose::URI object.</dd> 
<dt><b>fragment [FRAGMENT]</b></dt> 
<dd>Get or set the fragment portion of the URI.</dd> 
<dt><b>omit_empty_query_params [BOOL]</b></dt> 
<dd>Get or set a boolean value that determines whether or not query parameters with &quot;empty&quot; (that is, undef or zero-length) values will be omitted from the query string. The default value is determined by the default_query_param_separator class method.</dd> 
<dt><b>password [PASSWORD]</b></dt> 
<dd>Get or set the password portion of the URI.</dd> 
<dt><b>path [PATH]</b></dt> 
<dd>Get or set the path portion of the URI.</dd> 
<dt><b>port [PORT]</b></dt> 
<dd>Get or set the port number portion of the URI.</dd> 
<dt><b>query [QUERY]</b></dt> 
<dd>Get or sets the URI's query. QUERY may be an appropriately escaped query string (e.g. &quot;a=1&amp;b=2&amp;c=a+long+string&quot;), a reference to a hash, or a list of name/value pairs. <p>Query strings may use either &quot;&amp;&quot; or &quot;;&quot; as their query separator. If a &quot;&amp;&quot; character exists anywhere in the query string, it is assumed to be the separator.</p> <p>If none of the characters &quot;&amp;&quot;, &quot;;&quot;, or &quot;=&quot; appears in the query string, then the entire query string is taken as a single parameter name with an undefined value.</p> <p>Hashes and lists should specify multiple parameter values using array references.</p> <p>Here are some examples representing the query string &quot;a=1&amp;a=2&amp;b=3&quot;</p>  <pre>    $uri-&gt;query(&quot;a=1&amp;a=2&amp;b=3&quot;);             # string
    $uri-&gt;query(&quot;a=1;a=2;b=3&quot;);             # same thing
    $uri-&gt;query({ a =&gt; [ 1, 2 ], b =&gt; 3 }); # hash ref
    $uri-&gt;query(a =&gt; [ 1, 2 ], b =&gt; 3);     # list
    </pre> <p>Returns the current (or new) query as a URI-escaped (but not HTML-escaped) query string.</p> </dd> 
<dt><b>query_form QUERY</b></dt> 
<dd>Implementation of URI's method of the same name. This exists for backwards compatibility purposes only and should not be used (or necessary). See the URI documentation for more details.</dd> 
<dt><b>query_hash</b></dt> 
<dd>Returns the current query as a hash (in list context) or reference to a hash (in scalar context), with multiple parameter values represented by array references (see the query method for details). <p>The return value is a shallow copy of the actual query hash. It should be treated as read-only unless you really know what you are doing.</p> <p>Example:</p>  <pre>    $uri = Rose::URI-&gt;new('/foo?a=1&amp;b=2&amp;a=2');
    $h = $uri-&gt;query_hash; # $h = { a =&gt; [ 1, 2 ], b =&gt; 2 }
    </pre> </dd> 
<dt><b>query_param NAME [, VALUE]</b></dt> 
<dd>Get or set a query parameter. If only NAME is passed, it returns the value of the query parameter named NAME. Parameters with multiple values are returned as array references. If both NAME and VALUE are passed, it sets the parameter named NAME to VALUE, where VALUE can be a simple scalar value or a reference to an array of simple scalar values. <p>Examples:</p>  <pre>    $uri = Rose::URI-&gt;new('/foo?a=1');
    $a = $uri-&gt;query_param('a'); # $a = 1
    $uri-&gt;query_param('a' =&gt; 3); # query string is now &quot;a=3&quot;
    $uri-&gt;query_param('b' =&gt; [ 4, 5 ]); # now &quot;a=3&amp;b=4&amp;b=5&quot;
    $b = $uri-&gt;query_param('b'); # $b = [ 4, 5 ];
    </pre> </dd> 
<dt><b>query_params NAME [, VALUE]</b></dt> 
<dd>Same as the query_param method, except the return value is always either an array (in list context) or reference to an array (in scalar context), even if there is only one value. <p>Examples:</p>  <pre>    $uri = Rose::URI-&gt;new('/foo?a=1&amp;b=1&amp;b=2');
    $a = $uri-&gt;query_params('a'); # $a = [ 1 ]
    @a = $uri-&gt;query_params('a'); # @a = ( 1 )
    $b = $uri-&gt;query_params('a'); # $b = [ 1, 2 ]
    @b = $uri-&gt;query_params('a'); # @b = ( 1, 2 )
    </pre> </dd> 
<dt><b>query_param_add NAME, VALUE</b></dt> 
<dd>Adds a new value to a query parameter. Example:  <pre>    $uri = Rose::URI-&gt;new('/foo?a=1&amp;b=1');
    $a = $uri-&gt;query_param_add('b' =&gt; 2); # now &quot;a=2&amp;b=1&amp;b=2&quot;
    </pre> <p>Returns an array (in list context) or reference to an array (in scalar context) of the new parameter value(s).</p> </dd> 
<dt><b>query_param_delete NAME</b></dt> 
<dd>Deletes all instances of the parameter named NAME from the query.</dd> 
<dt><b>query_param_exists NAME</b></dt> 
<dd>Returns a boolean value indicating whether or not a parameter named NAME exists in the query string.</dd> 
<dt><b>query_param_separator [CHARACTER]</b></dt> 
<dd>Get or set the character used to separate query parameters in the stringified version of the URI. Defaults to the return value of the default_query_param_separator class method (&quot;&amp;&quot; by default).</dd> 
<dt><b>rel BASE</b></dt> 
<dd>This method exists solely for compatibility with URI. <p>Returns a relative URI reference if it is possible to make one that denotes the same resource relative to BASE. If not, then the current URI is simply returned.</p> </dd> 
<dt><b>scheme [SCHEME]</b></dt> 
<dd>Get or set the scheme portion of the URI.</dd> 
<dt><b>userinfo</b></dt> 
<dd>Returns the username and password attributes joined by a &quot;:&quot; (colon). The username and password are not escaped in any way. If there is no password, only the username is returned (without the colon). If neither exist, an empty string is returned.</dd> 
<dt><b>userinfo_escaped</b></dt> 
<dd>Returns the username and password attributes joined by a &quot;:&quot; (colon). The username and password are URI-escaped, but not HTML-escaped. If there is no password, only the username is returned (without the colon). If neither exist, an empty string is returned.</dd> 
<dt><b>username [USERNAME]</b></dt> 
<dd>Get or set the username portion of the URI.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

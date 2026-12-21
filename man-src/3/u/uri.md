---
title: "URI(3)"
name: "uri"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri/"
description: "URI – Uniform Resource Identifiers (absolute and relative)"
---

<p>URI – Uniform Resource Identifiers (absolute and relative)</p> <h2>SYNOPSIS</h2>
<pre><code> use URI ();
 $u1 = URI-&gt;new("http://www.example.com");
 $u2 = URI-&gt;new("foo", "http");
 $u3 = $u2-&gt;abs($u1);
 $u4 = $u3-&gt;clone;
 $u5 = URI-&gt;new("HTTP://WWW.example.com:80")-&gt;canonical;
 $str = $u-&gt;as_string;
 $str = "$u";
 $scheme = $u-&gt;scheme;
 $opaque = $u-&gt;opaque;
 $path   = $u-&gt;path;
 $frag   = $u-&gt;fragment;
 $u-&gt;scheme("ftp");
 $u-&gt;host("ftp.example.com");
 $u-&gt;path("cpan/");</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the &quot;URI&quot; class. Objects of this class represent &quot;Uniform Resource Identifier references&quot; as specified in RFC 2396 (and updated by RFC 2732).</p>
<p>A Uniform Resource Identifier is a compact string of characters that identifies an abstract or physical resource. A Uniform Resource Identifier can be further classified as either a Uniform Resource Locator (URL) or a Uniform Resource Name (URN). The distinction between URL and URN does not matter to the &quot;URI&quot; class interface. A &quot;URI-reference&quot; is a URI that may have additional information attached in the form of a fragment identifier.</p>
<p>An absolute URI reference consists of three parts: a <i>scheme</i>, a <i>scheme-specific part</i> and a <i>fragment</i> identifier. A subset of URI references share a common syntax for hierarchical namespaces. For these, the scheme-specific part is further broken down into <i>authority</i>, <i>path</i> and <i>query</i> components. These URIs can also take the form of relative URI references, where the scheme (and usually also the authority) component is missing, but implied by the context of the URI reference. The three forms of URI reference syntax are summarized as follows:</p>

<pre>  &lt;scheme&gt;:&lt;scheme-specific-part&gt;#&lt;fragment&gt;
  &lt;scheme&gt;://&lt;authority&gt;&lt;path&gt;?&lt;query&gt;#&lt;fragment&gt;
  &lt;path&gt;?&lt;query&gt;#&lt;fragment&gt;
</pre>
<p>The components into which a URI reference can be divided depend on the <i>scheme</i>. The &quot;URI&quot; class provides methods to get and set the individual components. The methods available for a specific &quot;URI&quot; object depend on the scheme.</p> <h2>CONSTRUCTORS</h2>
<p>The following methods construct new &quot;URI&quot; objects:</p>
<dl> 
<dt>$uri = URI-&gt;new( $str )</dt> 
 
<dt>$uri = URI-&gt;new( $str, $scheme )</dt> 
<dd>Constructs a new URI object. The string representation of a URI is given as argument, together with an optional scheme specification. Common URI wrappers like &quot;&quot; and &lt;&gt;, as well as leading and trailing white space, are automatically removed from the $str argument before it is processed further. <p>The constructor determines the scheme, maps this to an appropriate URI subclass, constructs a new object of that class and returns it.</p> <p>If the scheme isn't one of those that URI recognizes, you still get a URI object back that you can access the generic methods on. The &quot;$uri-&gt;has_recognized_scheme&quot; method can be used to test for this.</p> <p>The $scheme argument is only used when $str is a relative URI. It can be either a simple string that denotes the scheme, a string containing an absolute URI reference, or an absolute &quot;URI&quot; object. If no $scheme is specified for a relative URI $str, then $str is simply treated as a generic URI (no scheme-specific methods available).</p> <p>The set of characters available for building URI references is restricted (see URI::Escape). Characters outside this set are automatically escaped by the URI constructor.</p> </dd> 
<dt>$uri = URI-&gt;new_abs( $str, $base_uri )</dt> 
<dd>Constructs a new absolute URI object. The $str argument can denote a relative or absolute URI. If relative, then it is absolutized using $base_uri as base. The $base_uri must be an absolute URI.</dd> 
<dt>$uri = URI::file-&gt;new( $filename )</dt> 
 
<dt>$uri = URI::file-&gt;new( $filename, $os )</dt> 
<dd>Constructs a new <i>file</i> URI from a file name. See URI::file.</dd> 
<dt>$uri = URI::file-&gt;new_abs( $filename )</dt> 
 
<dt>$uri = URI::file-&gt;new_abs( $filename, $os )</dt> 
<dd>Constructs a new absolute <i>file</i> URI from a file name. See URI::file.</dd> 
<dt>$uri = URI::file-&gt;cwd</dt> 
<dd>Returns the current working directory as a <i>file</i> URI. See URI::file.</dd> 
<dt>$uri-&gt;clone</dt> 
<dd>Returns a copy of the $uri.</dd>
</dl> <h2>COMMON METHODS</h2>
<p>The methods described in this section are available for all &quot;URI&quot; objects.</p>
<p>Methods that give access to components of a URI always return the old value of the component. The value returned is &quot;undef&quot; if the component was not present. There is generally a difference between a component that is empty (represented as &quot;&quot;) and a component that is missing (represented as &quot;undef&quot;). If an accessor method is given an argument, it updates the corresponding component in addition to returning the old value of the component. Passing an undefined argument removes the component (if possible). The description of each accessor method indicates whether the component is passed as an escaped (percent-encoded) or an unescaped string. A component that can be further divided into sub-parts are usually passed escaped, as unescaping might change its semantics.</p>
<p>The common methods available for all URI are:</p>
<dl> 
<dt>$uri-&gt;scheme</dt> 
 
<dt>$uri-&gt;scheme( $new_scheme )</dt> 
<dd>Sets and returns the scheme part of the $uri. If the $uri is relative, then $uri-&gt;scheme returns &quot;undef&quot;. If called with an argument, it updates the scheme of $uri, possibly changing the class of $uri, and returns the old scheme value. The method croaks if the new scheme name is illegal; a scheme name must begin with a letter and must consist of only US-ASCII letters, numbers, and a few special marks: &quot;.&quot;, &quot;+&quot;, &quot;-&quot;. This restriction effectively means that the scheme must be passed unescaped. Passing an undefined argument to the scheme method makes the URI relative (if possible). <p>Letter case does not matter for scheme names. The string returned by $uri-&gt;scheme is always lowercase. If you want the scheme just as it was written in the URI in its original case, you can use the $uri-&gt;_scheme method instead.</p> </dd> 
<dt>$uri-&gt;has_recognized_scheme</dt> 
<dd>Returns TRUE if the URI scheme is one that URI recognizes. <p>It will also be TRUE for relative URLs where a recognized scheme was provided to the constructor, even if &quot;$uri-&gt;scheme&quot; returns &quot;undef&quot; for these.</p> </dd> 
<dt>$uri-&gt;opaque</dt> 
 
<dt>$uri-&gt;opaque( $new_opaque )</dt> 
<dd>Sets and returns the scheme-specific part of the $uri (everything between the scheme and the fragment) as an escaped string.</dd> 
<dt>$uri-&gt;path</dt> 
 
<dt>$uri-&gt;path( $new_path )</dt> 
<dd>Sets and returns the same value as $uri-&gt;opaque unless the URI supports the generic syntax for hierarchical namespaces. In that case the generic method is overridden to set and return the part of the URI between the <i>host name</i> and the <i>fragment</i>.</dd> 
<dt>$uri-&gt;fragment</dt> 
 
<dt>$uri-&gt;fragment( $new_frag )</dt> 
<dd>Returns the fragment identifier of a URI reference as an escaped string.</dd> 
<dt>$uri-&gt;as_string</dt> 
<dd>Returns a URI object to a plain ASCII string. URI objects are also converted to plain strings automatically by overloading. This means that $uri objects can be used as plain strings in most Perl constructs.</dd> 
<dt>$uri-&gt;as_iri</dt> 
<dd>Returns a Unicode string representing the URI. Escaped UTF-8 sequences representing non-ASCII characters are turned into their corresponding Unicode code point.</dd> 
<dt>$uri-&gt;canonical</dt> 
<dd>Returns a normalized version of the URI. The rules for normalization are scheme-dependent. They usually involve lowercasing the scheme and Internet host name components, removing the explicit port specification if it matches the default port, uppercasing all escape sequences, and unescaping octets that can be better represented as plain characters. <p>For efficiency reasons, if the $uri is already in normalized form, then a reference to it is returned instead of a copy.</p> </dd> 
<dt>$uri-&gt;eq( $other_uri )</dt> 
 
<dt>URI::eq( $first_uri, $other_uri )</dt> 
<dd>Tests whether two URI references are equal. URI references that normalize to the same string are considered equal. The method can also be used as a plain function which can also test two string arguments. <p>If you need to test whether two &quot;URI&quot; object references denote the same object, use the '==' operator.</p> </dd> 
<dt>$uri-&gt;abs( $base_uri )</dt> 
<dd>Returns an absolute URI reference. If $uri is already absolute, then a reference to it is simply returned. If the $uri is relative, then a new absolute URI is constructed by combining the $uri and the $base_uri, and returned.</dd> 
<dt>$uri-&gt;rel( $base_uri )</dt> 
<dd>Returns a relative URI reference if it is possible to make one that denotes the same resource relative to $base_uri. If not, then $uri is simply returned.</dd> 
<dt>$uri-&gt;secure</dt> 
<dd>Returns a TRUE value if the URI is considered to point to a resource on a secure channel, such as an SSL or TLS encrypted one.</dd>
</dl> <h2>GENERIC METHODS</h2>
<p>The following methods are available to schemes that use the common/generic syntax for hierarchical namespaces. The descriptions of schemes below indicate which these are. Unrecognized schemes are assumed to support the generic syntax, and therefore the following methods:</p>
<dl> 
<dt>$uri-&gt;authority</dt> 
 
<dt>$uri-&gt;authority( $new_authority )</dt> 
<dd>Sets and returns the escaped authority component of the $uri.</dd> 
<dt>$uri-&gt;path</dt> 
 
<dt>$uri-&gt;path( $new_path )</dt> 
<dd>Sets and returns the escaped path component of the $uri (the part between the host name and the query or fragment). The path can never be undefined, but it can be the empty string.</dd> 
<dt>$uri-&gt;path_query</dt> 
 
<dt>$uri-&gt;path_query( $new_path_query )</dt> 
<dd>Sets and returns the escaped path and query components as a single entity. The path and the query are separated by a &quot;?&quot; character, but the query can itself contain &quot;?&quot;.</dd> 
<dt>$uri-&gt;path_segments</dt> 
 
<dt>$uri-&gt;path_segments( $segment, ... )</dt> 
<dd>Sets and returns the path. In a scalar context, it returns the same value as $uri-&gt;path. In a list context, it returns the unescaped path segments that make up the path. Path segments that have parameters are returned as an anonymous array. The first element is the unescaped path segment proper; subsequent elements are escaped parameter strings. Such an anonymous array uses overloading so it can be treated as a string too, but this string does not include the parameters. <p>Note that absolute paths have the empty string as their first <i>path_segment</i>, i.e. the <i>path</i> &quot;/foo/bar&quot; have 3 <i>path_segments</i>; &quot;&quot;, &quot;foo&quot; and &quot;bar&quot;.</p> </dd> 
<dt>$uri-&gt;query</dt> 
 
<dt>$uri-&gt;query( $new_query )</dt> 
<dd>Sets and returns the escaped query component of the $uri.</dd> 
<dt>$uri-&gt;query_form</dt> 
 
<dt>$uri-&gt;query_form( $key1 =&gt; $val1, $key2 =&gt; $val2, ... )</dt> 
 
<dt>$uri-&gt;query_form( $key1 =&gt; $val1, $key2 =&gt; $val2, ..., $delim )</dt> 
 
<dt>$uri-&gt;query_form( \@key_value_pairs )</dt> 
 
<dt>$uri-&gt;query_form( \@key_value_pairs, $delim )</dt> 
 
<dt>$uri-&gt;query_form( \%hash )</dt> 
 
<dt>$uri-&gt;query_form( \%hash, $delim )</dt> 
<dd>Sets and returns query components that use the <i>application/x-www-form-urlencoded</i> format. Key/value pairs are separated by &quot;&amp;&quot;, and the key is separated from the value by a &quot;=&quot; character. <p>The form can be set either by passing separate key/value pairs, or via an array or hash reference. Passing an empty array or an empty hash removes the query component, whereas passing no arguments at all leaves the component unchanged. The order of keys is undefined if a hash reference is passed. The old value is always returned as a list of separate key/value pairs. Assigning this list to a hash is unwise as the keys returned might repeat.</p> <p>The values passed when setting the form can be plain strings or references to arrays of strings. Passing an array of values has the same effect as passing the key repeatedly with one value at a time. All the following statements have the same effect:</p>  <pre>    $uri-&gt;query_form(foo =&gt; 1, foo =&gt; 2);
    $uri-&gt;query_form(foo =&gt; [1, 2]);
    $uri-&gt;query_form([ foo =&gt; 1, foo =&gt; 2 ]);
    $uri-&gt;query_form([ foo =&gt; [1, 2] ]);
    $uri-&gt;query_form({ foo =&gt; [1, 2] });
    </pre> <p>The $delim parameter can be passed as &quot;;&quot; to force the key/value pairs to be delimited by &quot;;&quot; instead of &quot;&amp;&quot; in the query string. This practice is often recommended for URLs embedded in HTML or XML documents as this avoids the trouble of escaping the &quot;&amp;&quot; character. You might also set the $URI::DEFAULT_QUERY_FORM_DELIMITER variable to &quot;;&quot; for the same global effect.</p> </dd> 
<dt>@keys = $u-&gt;query_param</dt> 
 
<dt>@values = $u-&gt;query_param( $key )</dt> 
 
<dt>$first_value = $u-&gt;query_param( $key )</dt> 
 
<dt>$u-&gt;query_param( $key, $value,... )</dt> 
<dd>If $u-&gt;query_param is called with no arguments, it returns all the distinct parameter keys of the URI. In a scalar context it returns the number of distinct keys. <p>When a $key argument is given, the method returns the parameter values with the given key. In a scalar context, only the first parameter value is returned.</p> <p>If additional arguments are given, they are used to update successive parameters with the given key. If any of the values provided are array references, then the array is dereferenced to get the actual values.</p> <p>Please note that you can supply multiple values to this method, but you cannot supply multiple keys.</p> <p>Do this:</p>  <pre>    $uri-&gt;query_param( widget_id =&gt; 1, 5, 9 );
    </pre> <p>Do NOT do this:</p>  <pre>    $uri-&gt;query_param( widget_id =&gt; 1, frobnicator_id =&gt; 99 );
    </pre> </dd> 
<dt>$u-&gt;query_param_append($key, $value,...)</dt> 
<dd>Adds new parameters with the given key without touching any old parameters with the same key. It can be explained as a more efficient version of:  <pre>   $u-&gt;query_param($key,
                   $u-&gt;query_param($key),
                   $value,...);
    </pre> <p>One difference is that this expression would return the old values of $key, whereas the <b>query_param_append()</b> method does not.</p> </dd> 
<dt>@values = $u-&gt;query_param_delete($key)</dt> 
 
<dt>$first_value = $u-&gt;query_param_delete($key)</dt> 
<dd>Deletes all key/value pairs with the given key. The old values are returned. In a scalar context, only the first value is returned. <p>Using the <b>query_param_delete()</b> method is slightly more efficient than the equivalent:</p>  <pre>   $u-&gt;query_param($key, []);
    </pre> </dd> 
<dt>$hashref = $u-&gt;query_form_hash</dt> 
 
<dt>$u-&gt;query_form_hash( \%new_form )</dt> 
<dd>Returns a reference to a hash that represents the query form's key/value pairs. If a key occurs multiple times, then the hash value becomes an array reference. <p>Note that sequence information is lost. This means that:</p>  <pre>   $u-&gt;query_form_hash($u-&gt;query_form_hash);
    </pre> <p>is not necessarily a no-op, as it may reorder the key/value pairs. The values returned by the <b>query_param()</b> method should stay the same though.</p> </dd> 
<dt>$uri-&gt;query_keywords</dt> 
 
<dt>$uri-&gt;query_keywords( $keywords, ... )</dt> 
 
<dt>$uri-&gt;query_keywords( \@keywords )</dt> 
<dd>Sets and returns query components that use the keywords separated by &quot;+&quot; format. <p>The keywords can be set either by passing separate keywords directly or by passing a reference to an array of keywords. Passing an empty array removes the query component, whereas passing no arguments at all leaves the component unchanged. The old value is always returned as a list of separate words.</p> </dd>
</dl> <h2>SERVER METHODS</h2>
<p>For schemes where the <i>authority</i> component denotes an Internet host, the following methods are available in addition to the generic methods.</p>
<dl> 
<dt>$uri-&gt;userinfo</dt> 
 
<dt>$uri-&gt;userinfo( $new_userinfo )</dt> 
<dd>Sets and returns the escaped userinfo part of the authority component. <p>For some schemes this is a user name and a password separated by a colon. This practice is not recommended. Embedding passwords in clear text (such as URI) has proven to be a security risk in almost every case where it has been used.</p> </dd> 
<dt>$uri-&gt;host</dt> 
 
<dt>$uri-&gt;host( $new_host )</dt> 
<dd>Sets and returns the unescaped hostname. <p>If the $new_host string ends with a colon and a number, then this number also sets the port.</p> <p>For IPv6 addresses the brackets around the raw address is removed in the return value from $uri-&gt;host. When setting the host attribute to an IPv6 address you can use a raw address or one enclosed in brackets. The address needs to be enclosed in brackets if you want to pass in a new port value as well.</p>  <pre>  my $uri = URI-&gt;new(&quot;http://www.\xC3\xBCri-sample/foo/bar.html&quot;);
  print $u-&gt;host; # www.xn--ri-sample-fra0f
    </pre> </dd> 
<dt>$uri-&gt;ihost</dt> 
<dd>Returns the host in Unicode form. Any IDNA A-labels (encoded unicode chars with <i>xn--</i> prefix) are turned into U-labels (unicode chars).  <pre>  my $uri = URI-&gt;new(&quot;http://www.\xC3\xBCri-sample/foo/bar.html&quot;);
  print $u-&gt;ihost; # www.\xC3\xBCri-sample
    </pre> </dd> 
<dt>$uri-&gt;port</dt> 
 
<dt>$uri-&gt;port( $new_port )</dt> 
<dd>Sets and returns the port. The port is a simple integer that should be greater than 0. <p>If a port is not specified explicitly in the URI, then the URI scheme's default port is returned. If you don't want the default port substituted, then you can use the $uri-&gt;_port method instead.</p> </dd> 
<dt>$uri-&gt;host_port</dt> 
 
<dt>$uri-&gt;host_port( $new_host_port )</dt> 
<dd>Sets and returns the host and port as a single unit. The returned value includes a port, even if it matches the default port. The host part and the port part are separated by a colon: &quot;:&quot;. <p>For IPv6 addresses the bracketing is preserved; thus URI-&gt;new(&quot;http://[::1]/&quot;)-&gt;host_port returns &quot;[::1]:80&quot;. Contrast this with $uri-&gt;host which will remove the brackets.</p> </dd> 
<dt>$uri-&gt;default_port</dt> 
<dd>Returns the default port of the URI scheme to which $uri belongs. For <i>http</i> this is the number 80, for <i>ftp</i> this is the number 21, etc. The default port for a scheme can not be changed.</dd>
</dl> <h2>SCHEME-SPECIFIC SUPPORT</h2>
<p>Scheme-specific support is provided for the following URI schemes. For &quot;URI&quot; objects that do not belong to one of these, you can only use the common and generic methods.</p>
<dl> 
<dt><b>data</b>:</dt> 
<dd>The <i>data</i> URI scheme is specified in RFC 2397. It allows inclusion of small data items as &quot;immediate&quot; data, as if it had been included externally. <p>&quot;URI&quot; objects belonging to the data scheme support the common methods and two new methods to access their scheme-specific components: $uri-&gt;media_type and $uri-&gt;data. See URI::data for details.</p> </dd> 
<dt><b>file</b>:</dt> 
<dd>An old specification of the <i>file</i> URI scheme is found in RFC 1738. A new RFC 2396 based specification in not available yet, but file URI references are in common use. <p>&quot;URI&quot; objects belonging to the file scheme support the common and generic methods. In addition, they provide two methods for mapping file URIs back to local file names; $uri-&gt;file and $uri-&gt;dir. See URI::file for details.</p> </dd> 
<dt><b>ftp</b>:</dt> 
<dd>An old specification of the <i>ftp</i> URI scheme is found in RFC 1738. A new RFC 2396 based specification in not available yet, but ftp URI references are in common use. <p>&quot;URI&quot; objects belonging to the ftp scheme support the common, generic and server methods. In addition, they provide two methods for accessing the userinfo sub-components: $uri-&gt;user and $uri-&gt;password.</p> <p>It also supports accessing to the encryption mode ($uri-&gt;encrypt_mode), which has its own defaults for <i>ftps</i> and <i>ftpes</i> URI schemes.</p> </dd> 
<dt><b>gopher</b>:</dt> 
<dd>The <i>gopher</i> URI scheme is specified in &quot;draft-murali-url-gopher-1996-12-04&quot; and will hopefully be available as a RFC 2396 based specification. <p>&quot;URI&quot; objects belonging to the gopher scheme support the common, generic and server methods. In addition, they support some methods for accessing gopher-specific path components: $uri-&gt;gopher_type, $uri-&gt;selector, $uri-&gt;search, $uri-&gt;string.</p> </dd> 
<dt><b>http</b>:</dt> 
<dd>The <i>http</i> URI scheme is specified in RFC 2616. The scheme is used to reference resources hosted by HTTP servers. <p>&quot;URI&quot; objects belonging to the http scheme support the common, generic and server methods.</p> </dd> 
<dt><b>https</b>:</dt> 
<dd>The <i>https</i> URI scheme is a Netscape invention which is commonly implemented. The scheme is used to reference HTTP servers through SSL connections. Its syntax is the same as http, but the default port is different.</dd> 
<dt><b>geo</b>:</dt> 
<dd>The <i>geo</i> URI scheme is specified in RFC 5870 &lt;http://tools.ietf.org/html/rfc5870&gt;. The scheme is used to reference physical location in a two- or three-dimensional coordinate reference system in a compact, simple, human-readable, and protocol-independent way. <p>&quot;URI&quot; objects belonging to the geo scheme support the common methods.</p> </dd> 
<dt><b>icap</b>:</dt> 
<dd>The <i>icap</i> URI scheme is specified in RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt;. The scheme is used to reference resources hosted by ICAP servers. <p>&quot;URI&quot; objects belonging to the icap scheme support the common, generic and server methods.</p> </dd> 
<dt><b>icaps</b>:</dt> 
<dd>The <i>icaps</i> URI scheme is specified in RFC 3507 &lt;http://tools.ietf.org/html/rfc3507&gt; as well. The scheme is used to reference ICAP servers through SSL connections. Its syntax is the same as icap, including the same default port.</dd> 
<dt><b>irc</b>:</dt> 
<dd>The <i>irc</i> URI scheme is specified in draft-butcher-irc-url-04 &lt;https://datatracker.ietf.org/doc/html/draft-butcher-irc-url-04&gt;. The scheme is used to reference IRC servers and their resources. <p>&quot;URI&quot; objects belonging to the irc or ircs scheme support login methods, and the following IRC-specific ones: $uri-&gt;entity, $uri-&gt;flags, $uri-&gt;options.</p> </dd> 
<dt><b>ldap</b>:</dt> 
<dd>The <i>ldap</i> URI scheme is specified in RFC 2255. LDAP is the Lightweight Directory Access Protocol. An ldap URI describes an LDAP search operation to perform to retrieve information from an LDAP directory. <p>&quot;URI&quot; objects belonging to the ldap scheme support the common, generic and server methods as well as ldap-specific methods: $uri-&gt;dn, $uri-&gt;attributes, $uri-&gt;scope, $uri-&gt;filter, $uri-&gt;extensions. See URI::ldap for details.</p> </dd> 
<dt><b>ldapi</b>:</dt> 
<dd>Like the <i>ldap</i> URI scheme, but uses a UNIX domain socket. The server methods are not supported, and the local socket path is available as $uri-&gt;un_path. The <i>ldapi</i> scheme is used by the OpenLDAP package. There is no real specification for it, but it is mentioned in various OpenLDAP manual pages.</dd> 
<dt><b>ldaps</b>:</dt> 
<dd>Like the <i>ldap</i> URI scheme, but uses an SSL connection. This scheme is deprecated, as the preferred way is to use the <i>start_tls</i> mechanism.</dd> 
<dt><b>mailto</b>:</dt> 
<dd>The <i>mailto</i> URI scheme is specified in RFC 2368. The scheme was originally used to designate the Internet mailing address of an individual or service. It has (in RFC 2368) been extended to allow setting of other mail header fields and the message body. <p>&quot;URI&quot; objects belonging to the mailto scheme support the common methods and the generic query methods. In addition, they support the following mailto-specific methods: $uri-&gt;to, $uri-&gt;headers.</p> <p>Note that the &quot;foo@example.com&quot; part of a mailto is <i>not</i> the &quot;userinfo&quot; and &quot;host&quot; but instead the &quot;path&quot;. This allows a mailto URI to contain multiple comma separated email addresses.</p> </dd> 
<dt><b>mms</b>:</dt> 
<dd>The <i>mms</i> URL specification can be found at &lt;http://sdp.ppona.com/&gt;. &quot;URI&quot; objects belonging to the mms scheme support the common, generic, and server methods, with the exception of userinfo and query-related sub-components.</dd> 
<dt><b>news</b>:</dt> 
<dd>The <i>news</i>, <i>nntp</i> and <i>snews</i> URI schemes are specified in &lt;draft-gilman-news-url-01&gt; and will hopefully be available as an RFC 2396 based specification soon. (Update: as of April 2010, they are in RFC 5538 &lt;https://tools.ietf.org/html/rfc5538&gt;. <p>&quot;URI&quot; objects belonging to the news scheme support the common, generic and server methods. In addition, they provide some methods to access the path: $uri-&gt;group and $uri-&gt;message.</p> </dd> 
<dt><b>nntp</b>:</dt> 
<dd>See <i>news</i> scheme.</dd> 
<dt><b>nntps</b>:</dt> 
<dd>See <i>news</i> scheme and RFC 5538 &lt;https://tools.ietf.org/html/rfc5538&gt;.</dd> 
<dt><b>otpauth</b>:</dt> 
<dd>The <i>otpauth</i> URI scheme is specified in &lt;https://github.com/google/google-authenticator/wiki/Key-Uri-Format&gt;. The scheme is used to encode secret keys for use in TOTP or HOTP schemes. <p>&quot;URI&quot; objects belonging to the otpauth scheme support the common methods.</p> </dd> 
<dt><b>pop</b>:</dt> 
<dd>The <i>pop</i> URI scheme is specified in RFC 2384. The scheme is used to reference a POP3 mailbox. <p>&quot;URI&quot; objects belonging to the pop scheme support the common, generic and server methods, as well as two email authorization methods: &quot;user&quot; and &quot;auth&quot;.</p> </dd> 
<dt><b>rlogin</b>:</dt> 
<dd>An old specification of the <i>rlogin</i> URI scheme is found in RFC 1738. &quot;URI&quot; objects belonging to the rlogin scheme support the common, generic and server methods.</dd> 
<dt><b>rtsp</b>:</dt> 
<dd>The <i>rtsp</i> URL specification can be found in section 3.2 of RFC 2326. &quot;URI&quot; objects belonging to the rtsp scheme support the common, generic, and server methods, with the exception of userinfo and query-related sub-components.</dd> 
<dt><b>rtspu</b>:</dt> 
<dd>The <i>rtspu</i> URI scheme is used to talk to RTSP servers over UDP instead of TCP. The syntax is the same as rtsp.</dd> 
<dt><b>rsync</b>:</dt> 
<dd>Information about rsync is available from &lt;http://rsync.samba.org/&gt;. &quot;URI&quot; objects belonging to the rsync scheme support the common, generic and server methods. In addition, they provide methods to access the userinfo sub-components: $uri-&gt;user and $uri-&gt;password.</dd> 
<dt><b>sip</b>:</dt> 
<dd>The <i>sip</i> URI specification is described in sections 19.1 and 25 of RFC 3261. &quot;URI&quot; objects belonging to the sip scheme support the common, generic, and server methods with the exception of path related sub-components. In addition, they provide two methods to get and set <i>sip</i> parameters: $uri-&gt;params_form and $uri-&gt;params.</dd> 
<dt><b>sips</b>:</dt> 
<dd>See <i>sip</i> scheme. Its syntax is the same as sip, but the default port is different.</dd> 
<dt><b>smb</b>:</dt> 
<dd>&quot;URI&quot; objects belonging to the smb scheme support the common, generic and server methods. In addition, they provide methods to access the userinfo sub-components ($uri-&gt;user and $uri-&gt;password) as well as $uri-&gt;authdomain and $uri-&gt;sharename methods.</dd> 
<dt><b>smtp</b>:</dt> 
<dd>The <i>smtp</i> URI scheme is specified in draft-earhart-url-smtp-00 &lt;https://datatracker.ietf.org/doc/html/draft-earhart-url-smtp-00&gt;. The scheme is used to reference a SMTP server. <p>&quot;URI&quot; objects belonging to the smtp scheme support the common, generic and server methods, as well as two email authorization methods: &quot;user&quot; and &quot;auth&quot;.</p> </dd> 
<dt><b>snews</b>:</dt> 
<dd>See <i>news</i> scheme. Its syntax is the same as news, but the default port is different.</dd> 
<dt><b>telnet</b>:</dt> 
<dd>An old specification of the <i>telnet</i> URI scheme is found in RFC 1738. &quot;URI&quot; objects belonging to the telnet scheme support the common, generic and server methods.</dd> 
<dt><b>tn3270</b>:</dt> 
<dd>These URIs are used like <i>telnet</i> URIs but for connections to IBM mainframes. &quot;URI&quot; objects belonging to the tn3270 scheme support the common, generic and server methods.</dd> 
<dt><b>ssh</b>:</dt> 
<dd>Information about ssh is available at &lt;http://www.openssh.com/&gt;. &quot;URI&quot; objects belonging to the ssh scheme support the common, generic and server methods. In addition, they provide methods to access the userinfo sub-components: $uri-&gt;user and $uri-&gt;password.</dd> 
<dt><b>sftp</b>:</dt> 
<dd>&quot;URI&quot; objects belonging to the sftp scheme support the common, generic and server methods. In addition, they provide methods to access the userinfo sub-components: $uri-&gt;user and $uri-&gt;password.</dd> 
<dt><b>urn</b>:</dt> 
<dd>The syntax of Uniform Resource Names is specified in RFC 2141. &quot;URI&quot; objects belonging to the urn scheme provide the common methods, and also the methods $uri-&gt;nid and $uri-&gt;nss, which return the Namespace Identifier and the Namespace-Specific String respectively. <p>The Namespace Identifier basically works like the Scheme identifier of URIs, and further divides the URN namespace. Namespace Identifier assignments are maintained at &lt;http://www.iana.org/assignments/urn-namespaces&gt;.</p> <p>Letter case is not significant for the Namespace Identifier. It is always returned in lower case by the $uri-&gt;nid method. The $uri-&gt;_nid method can be used if you want it in its original case.</p> </dd> 
<dt><b>urn</b>:<b>isbn</b>:</dt> 
<dd>The &quot;urn:isbn:&quot; namespace contains International Standard Book Numbers (ISBNs) and is described in RFC 3187. A &quot;URI&quot; object belonging to this namespace has the following extra methods (if the Business::ISBN module is available): $uri-&gt;isbn, $uri-&gt;isbn_publisher_code, $uri-&gt;isbn_group_code (formerly isbn_country_code, which is still supported by issues a deprecation warning), $uri-&gt;isbn_as_ean.</dd> 
<dt><b>urn</b>:<b>oid</b>:</dt> 
<dd>The &quot;urn:oid:&quot; namespace contains Object Identifiers (OIDs) and is described in RFC 3061. An object identifier consists of sequences of digits separated by dots. A &quot;URI&quot; object belonging to this namespace has an additional method called $uri-&gt;oid that can be used to get/set the oid value. In a list context, oid numbers are returned as separate elements.</dd> 
<dt><b>ws</b>:</dt> 
<dd>The &lt;ws&gt; URI scheme is specified in RFC 6455 &lt;http://tools.ietf.org/html/rfc6455&gt;. The &quot;WebSocket&quot; Protocol enables two-way communication between a client running untrusted code in a controlled environment to a remote host that has opted-in to communications from that code.</dd> 
<dt><b>wss</b>:</dt> 
<dd>The <i>wss</i> URI scheme is specified in RFC 6455 &lt;http://tools.ietf.org/html/rfc6455&gt; as well. The scheme is used to reference &quot;WebSocket&quot; servers through SSL connections.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The following configuration variables influence how the class and its methods behave:</p>
<dl> 
<dt>$URI::ABS_ALLOW_RELATIVE_SCHEME</dt> 
<dd>Some older parsers used to allow the scheme name to be present in the relative URL if it was the same as the base URL scheme. RFC 2396 says that this should be avoided, but you can enable this old behaviour by setting the $URI::ABS_ALLOW_RELATIVE_SCHEME variable to a TRUE value. The difference is demonstrated by the following examples:  <pre>  URI-&gt;new(&quot;http:foo&quot;)-&gt;abs(&quot;http://host/a/b&quot;)
      ==&gt;  &quot;http:foo&quot;
  local $URI::ABS_ALLOW_RELATIVE_SCHEME = 1;
  URI-&gt;new(&quot;http:foo&quot;)-&gt;abs(&quot;http://host/a/b&quot;)
      ==&gt;  &quot;http:/host/a/foo&quot;
    </pre> </dd> 
<dt>$URI::ABS_REMOTE_LEADING_DOTS</dt> 
<dd>You can also have the <b>abs()</b> method ignore excess &quot;..&quot; segments in the relative URI by setting $URI::ABS_REMOTE_LEADING_DOTS to a TRUE value. The difference is demonstrated by the following examples:  <pre>  URI-&gt;new(&quot;../../../foo&quot;)-&gt;abs(&quot;http://host/a/b&quot;)
      ==&gt; &quot;http://host/../../foo&quot;
  local $URI::ABS_REMOTE_LEADING_DOTS = 1;
  URI-&gt;new(&quot;../../../foo&quot;)-&gt;abs(&quot;http://host/a/b&quot;)
      ==&gt; &quot;http://host/foo&quot;
    </pre> </dd> 
<dt>$URI::DEFAULT_QUERY_FORM_DELIMITER</dt> 
<dd>This value can be set to &quot;;&quot; to have the query form &quot;key=value&quot; pairs delimited by &quot;;&quot; instead of &quot;&amp;&quot; which is the default.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>URI_HAS_RESERVED_SQUARE_BRACKETS</dt> 
<dd>Before version 5.11, URI treated square brackets as reserved characters throughout the whole URI string. However, these brackets are reserved only within the authority/host part of the URI and nowhere else (RFC 3986). <p>Starting with version 5.11, URI takes this distinction into account. Setting the environment variable &quot;URI_HAS_RESERVED_SQUARE_BRACKETS&quot; (programmatically or via the shell), restores the old behavior.</p>  <pre>  #-- restore 5.10 behavior programmatically
  BEGIN {
    $ENV{URI_HAS_RESERVED_SQUARE_BRACKETS} = 1;
  }
  use URI ();
    </pre> <p><i>Note</i>: This environment variable is just used during initialization and has to be set <br/> <i>before</i> module URI is used/required. Changing it at run time has no effect.</p> <p>Its value can be checked programmatically by accessing the constant &quot;URI::HAS_RESERVED_SQUARE_BRACKETS&quot;.</p> </dd>
</dl> <h2>BUGS</h2>
<p>There are some things that are not quite right:</p>
<ul> <li>Using regexp variables like $1 directly as arguments to the URI accessor methods does not work too well with current perl implementations. I would argue that this is actually a bug in perl. The workaround is to quote them. Example:  <pre>   /(...)/ || die;
   $u-&gt;query(&quot;$1&quot;);
    </pre> </li> <li>The escaping (percent encoding) of chars in the 128 .. 255 range passed to the URI constructor or when setting URI parts using the accessor methods depend on the state of the internal UTF8 flag (see utf8::is_utf8) of the string passed. If the UTF8 flag is set the UTF-8 encoded version of the character is percent encoded. If the UTF8 flag isn't set the Latin-1 version (byte) of the character is percent encoded. This basically exposes the internal encoding of Perl strings.</li>
</ul> <h2>PARSING URIs WITH REGEXP</h2>
<p>As an alternative to this module, the following (official) regular expression can be used to decode a URI:</p>

<pre>  my($scheme, $authority, $path, $query, $fragment) =
  $uri =~ m|(?:([^:/?#]+):)?(?://([^/?#]*))?([^?#]*)(?:\?([^#]*))?(?:#(.*))?|;
</pre>
<p>The &quot;URI::Split&quot; module provides the function <b>uri_split()</b> as a readable alternative.</p> <h2>SEE ALSO</h2>
<p>URI::file, URI::WithBase, URI::Escape, URI::Split, URI::Heuristic</p>
<p>RFC 2396: &quot;Uniform Resource Identifiers (URI): Generic Syntax&quot;, Berners-Lee, Fielding, Masinter, August 1998.</p>
<p>&lt;http://www.iana.org/assignments/uri-schemes&gt;</p>
<p>&lt;http://www.iana.org/assignments/urn-namespaces&gt;</p>
<p>&lt;http://www.w3.org/Addressing/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1995-2009 Gisle Aas.</p>
<p>Copyright 1995 Martijn Koster.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS / ACKNOWLEDGMENTS</h2>
<p>This module is based on the &quot;URI::URL&quot; module, which in turn was (distantly) based on the &quot;wwwurl.pl&quot; code in the libwww-perl for perl4 developed by Roy Fielding, as part of the Arcadia project at the University of California, Irvine, with contributions from Brooks Cutter.</p>
<p>&quot;URI::URL&quot; was developed by Gisle Aas, Tim Bunce, Roy Fielding and Martijn Koster with input from other people on the libwww-perl mailing list.</p>
<p>&quot;URI&quot; and related subclasses was developed by Gisle Aas.</p>

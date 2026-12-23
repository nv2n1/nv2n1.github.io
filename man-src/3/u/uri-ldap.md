---
title: "URI::ldap(3)"
name: "uri-ldap"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-ldap/"
description: "URI::ldap – LDAP Uniform Resource Locators"
---

<p>URI::ldap – LDAP Uniform Resource Locators</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI;
  $uri = URI-&gt;new("ldap:$uri_string");
  $dn     = $uri-&gt;dn;
  $filter = $uri-&gt;filter;
  @attr   = $uri-&gt;attributes;
  $scope  = $uri-&gt;scope;
  %extn   = $uri-&gt;extensions;
  
  $uri = URI-&gt;new("ldap:");  # start empty
  $uri-&gt;host("ldap.itd.umich.edu");
  $uri-&gt;dn("o=University of Michigan,c=US");
  $uri-&gt;attributes(qw(postalAddress));
  $uri-&gt;scope('sub');
  $uri-&gt;filter('(cn=Babs Jensen)');
  print $uri-&gt;as_string,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;URI::ldap&quot; provides an interface to parse an LDAP URI into its constituent parts and also to build a URI as described in RFC 2255.</p> <h2>METHODS</h2>
<p>&quot;URI::ldap&quot; supports all the generic and server methods defined by URI, plus the following.</p>
<p>Each of the following methods can be used to set or get the value in the URI. The values are passed in unescaped form. None of these return undefined values, but elements without a default can be empty. If arguments are given, then a new value is set for the given part of the URI.</p>
<dl> 
<dt>$uri-&gt;dn( [$new_dn] )</dt> 
<dd>Sets or gets the <i>Distinguished Name</i> part of the URI. The DN identifies the base object of the LDAP search.</dd> 
<dt>$uri-&gt;attributes( [@new_attrs] )</dt> 
<dd>Sets or gets the list of attribute names which are returned by the search.</dd> 
<dt>$uri-&gt;scope( [$new_scope] )</dt> 
<dd>Sets or gets the scope to be used by the search. The value can be one of &quot;base&quot;, &quot;one&quot; or &quot;sub&quot;. If none is given in the URI then the return value defaults to &quot;base&quot;.</dd> 
<dt>$uri-&gt;_scope( [$new_scope] )</dt> 
<dd>Same as <b>scope()</b>, but does not default to anything.</dd> 
<dt>$uri-&gt;filter( [$new_filter] )</dt> 
<dd>Sets or gets the filter to be used by the search. If none is given in the URI then the return value defaults to &quot;(objectClass=*)&quot;.</dd> 
<dt>$uri-&gt;_filter( [$new_filter] )</dt> 
<dd>Same as <b>filter()</b>, but does not default to anything.</dd> 
<dt>$uri-&gt;extensions( [$etype =&gt; $evalue,...] )</dt> 
<dd>Sets or gets the extensions used for the search. The list passed should be in the form etype1 =&gt; evalue1, etype2 =&gt; evalue2,... This is also the form of list that is returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://tools.ietf.org/html/rfc2255&gt;</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p>
<p>Slightly modified by Gisle Aas to fit into the URI distribution.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Net::LDAP::Filter(3)"
name: "net-ldap-filter"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-filter/"
description: "Net::LDAP::Filter – representation of LDAP filters"
---

<p>Net::LDAP::Filter – representation of LDAP filters</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::LDAP::Filter;
  $filter = Net::LDAP::Filter-&gt;new( $filter_str );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Net::LDAP::Filter</b> object lets you directly manipulate LDAP filters without worrying about the string representation and all the associated escaping mechanisms.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ FILTER ] )</dt> 
<dd>Create a new object. If FILTER is given, parse it.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>parse ( FILTER )</dt> 
<dd>Parse FILTER, updating the object to represent it.</dd> 
<dt>as_string</dt> 
<dd>Return the filter in text form.</dd> 
<dt>print ( [ FH ] )</dt> 
<dd>Print the text representation of the filter to FH, or the currently selected output handle if FH is not given.</dd> 
<dt>negate ( )</dt> 
<dd>Logically negate/invert the filter object so that it matches the opposite set of entries as the original. <p>Instead of simply negating the text form by surrounding it with the <b>not</b> operator, the negation is done by recursively applying <i>De Morgan's law</i>.</p> <p>Here is an example:</p>  <pre> (|(&amp;(cn=A)(cn=B))(|(!(cn=C))(cn=D)))
    </pre> <p>gets negated to</p>  <pre> (&amp;(|(!(cn=A))(!(cn=B)))(&amp;(cn=C)(!(cn=D))))
    </pre> </dd>
</dl> <h2>FILTER SYNTAX</h2>
<p>Below is the syntax for a filter given in RFC 4515 http://www.ietf.org/rfc/rfc4515.txt</p>

<pre> filter       = &quot;(&quot; filtercomp &quot;)&quot;
 filtercomp   = and / or / not / item
 and          = &quot;&amp;&quot; filterlist
 or           = &quot;|&quot; filterlist
 not          = &quot;!&quot; filter
 filterlist   = 1*filter
 item         = simple / present / substring / extensible
 simple       = attr filtertype value
 filtertype   = equal / approx / greater / less
 equal        = &quot;=&quot;
 approx       = &quot;~=&quot;
 greater      = &quot;&gt;=&quot;
 less         = &quot;&lt;=&quot;
 extensible   = attr [&quot;:dn&quot;] [&quot;:&quot; matchingrule] &quot;:=&quot; value
                / [&quot;:dn&quot;] &quot;:&quot; matchingrule &quot;:=&quot; value
 present      = attr &quot;=*&quot;
 substring    = attr &quot;=&quot; [initial] any [final]
 initial      = value
 any          = &quot;*&quot; *(value &quot;*&quot;)
 final        = value
 attr         = AttributeDescription from Section 4.1.4 of RFC 4511
 matchingrule = MatchingRuleId from Section 4.1.8 of RFC 4511
 value        = AttributeValue from Section 4.1.5 of RFC 4511
 Special Character encodings
 ---------------------------
    *               \2a, \*
    (               \28, \(
    )               \29, \)
    \               \5c, \\
    NUL             \00
</pre> <h2>SEE ALSO</h2>
<p>Net::LDAP, Other online documentation</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This document is based on a document originally written by Russell Fulton &lt;r.fulton@auckland.ac.nz&gt;.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

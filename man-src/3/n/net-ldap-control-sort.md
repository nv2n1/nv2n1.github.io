---
title: "Net::LDAP::Control::Sort(3)"
name: "net-ldap-control-sort"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-sort/"
description: "Net::LDAP::Control::Sort – Server Side Sort (SSS) control object"
---

<p>Net::LDAP::Control::Sort – Server Side Sort (SSS) control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP::Control::Sort;
 use Net::LDAP::Constant qw(LDAP_CONTROL_SORTRESULT);
 $sort = Net::LDAP::Control::Sort-&gt;new(
   order =&gt; "cn -phone"
 );
 $mesg = $ldap-&gt;search( @args, control =&gt; [ $sort ]);
 ($resp) = $mesg-&gt;control( LDAP_CONTROL_SORTRESULT );
 print "Results are sorted\n"  if $resp and !$resp-&gt;result;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::Sort&quot; is a sub-class of Net::LDAP::Control. It provides a class for manipulating the LDAP Server Side Sort (SSS) request control 1.2.840.113556.1.4.473 as defined in RFC-2891</p>
<p>If the server supports sorting, then the response from a search operation will include a sort result control. This control is handled by Net::LDAP::Control::SortResult.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<dl> 
<dt>order</dt> 
<dd>A string which defines how entries may be sorted. It consists of multiple directives, separated by whitespace. Each directive describes how to sort entries using a single attribute. If two entries have identical attributes, then the next directive in the list is used. <p>Each directive specifies a sorting order as follows</p>  <pre>  -attributeType:orderingRule
    </pre> <p>The leading &quot;-&quot; is optional, and if present indicates that the sorting order should be reversed. &quot;attributeType&quot; is the attribute name to sort by. &quot;orderingRule&quot; is optional and indicates the rule to use for the sort and should be valid for the given &quot;attributeType&quot;.</p> <p>Any one attributeType should only appear once in the sorting list.</p> <p><b>Examples</b></p>  <pre>  &quot;cn&quot;         sort by cn using the default ordering rule for the cn attribute
  &quot;-cn&quot;        sort by cn using the reverse of the default ordering rule
  &quot;age cn&quot;     sort by age first, then by cn using the default ordering rules
  &quot;cn:1.2.3.4&quot; sort by cn using the ordering rule defined as 1.2.3.4
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control::SortResult, Net::LDAP::Control, http://www.ietf.org/rfc/rfc2891.txt</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

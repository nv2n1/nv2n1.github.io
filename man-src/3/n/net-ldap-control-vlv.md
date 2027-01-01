---
title: "Net::LDAP::Control::VLV(3)"
name: "net-ldap-control-vlv"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-vlv/"
description: "Net::LDAP::Control::VLV – LDAPv3 Virtual List View control object"
---

<p>Net::LDAP::Control::VLV – LDAPv3 Virtual List View control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::VLV;
 use Net::LDAP::Constant qw( LDAP_CONTROL_VLVRESPONSE );
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 # Get the first 20 entries
 $vlv  = Net::LDAP::Control::VLV-&gt;new(
           before  =&gt; 0,        # No entries from before target entry
           after   =&gt; 19,       # 19 entries after target entry
           content =&gt; 0,        # List size unknown
           offset  =&gt; 1,        # Target entry is the first
         );
 $sort = Net::LDAP::Control::Sort-&gt;new( order =&gt; 'cn' );
 @args = ( base     =&gt; "o=Ace Industry, c=us",
           scope    =&gt; "subtree",
           filter   =&gt; "(objectClass=inetOrgPerson)",
           callback =&gt; \&amp;process_entry, # Call this sub for each entry
           control  =&gt; [ $vlv, $sort ],
 );
 $mesg = $ldap-&gt;search( @args );
 # Get VLV response control
 ($resp)  = $mesg-&gt;control( LDAP_CONTROL_VLVRESPONSE )  or die;
 $vlv-&gt;response( $resp );
 # Set the control to get the last 20 entries
 $vlv-&gt;end;
 $mesg = $ldap-&gt;search( @args );
 # Get VLV response control
 ($resp)  = $mesg-&gt;control( LDAP_CONTROL_VLVRESPONSE )  or die;
 $vlv-&gt;response( $resp );
 # Now get the previous page
 $vlv-&gt;scroll_page( -1 );
 $mesg = $ldap-&gt;search( @args );
 # Get VLV response control
 ($resp)  = $mesg-&gt;control( LDAP_CONTROL_VLVRESPONSE )  or die;
 $vlv-&gt;response( $resp );
 # Now page with first entry starting with "B" in the middle
 $vlv-&gt;before(9);       # Change page to show 9 before
 $vlv-&gt;after(10);       # Change page to show 10 after
 $vlv-&gt;assert("B");     # assert "B"
 $mesg = $ldap-&gt;search( @args );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::VLV&quot; provides an interface for the creation and manipulation of objects that represent the Virtual List View as described by draft-ietf-ldapext-ldapv3-vlv-09.txt.</p>
<p>When using a Virtual List View control in a search, it must be accompanied by a sort control. See Net::LDAP::Control::Sort</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>after</dt> 
<dd>Set the number of entries the server should return from the list after the target entry.</dd> 
<dt>assert</dt> 
<dd>Set the assertion value user to locate the target entry. This value should be a legal value to compare with the first attribute in the sort control that is passed with the VLV control. The target entry is the first entry in the list which is greater than or equal the assert value.</dd> 
<dt>before</dt> 
<dd>Set the number of entries the server should return from the list before the target entry.</dd> 
<dt>content</dt> 
<dd>Set the number of entries in the list. On the first search this value should be set to zero. On subsequent searches it should be set to the length of the list, as returned by the server in the VLVResponse control.</dd> 
<dt>context</dt> 
<dd>Set the context identifier. On the first search this value should be set to zero. On subsequent searches it should be set to the context value returned by the server in the VLVResponse control.</dd> 
<dt>offset</dt> 
<dd>Set the offset of the target entry.</dd>
</dl> <h3>METHODS</h3>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p>
<p>The &quot;offset&quot; and &quot;assert&quot; attributes are mutually exclusive. Setting one or the other will cause previous values set by the other to be forgotten. The &quot;content&quot; attribute is also associated with the &quot;offset&quot; attribute, so setting &quot;assert&quot; will cause any &quot;content&quot; value to be forgotten.</p>
<dl> 
<dt>end</dt> 
<dd>Set the target entry to the end of the list. This method will change the &quot;before&quot; and &quot;after&quot; attributes so that the target entry is the last in the page.</dd> 
<dt>response VLV_RESPONSE</dt> 
<dd>Set the attributes in the control as per VLV_RESPONSE. VLV_RESPONSE should be a control of type Net::LDAP::Control::VLVResponse returned from the server. &quot;response&quot; will populate the &quot;context&quot;, &quot;offset&quot; and &quot;content&quot; attributes of the control with the values from VLV_RESPONSE. Because this sets the &quot;offset&quot; attribute, any previous setting of the &quot;assert&quot; attribute will be forgotten.</dd> 
<dt>scroll NUM</dt> 
<dd>Move the target entry by NUM entries. A positive NUM will move the target entry towards the end of the list and a negative NUM will move the target entry towards the start of the list. Returns the index of the new target entry, or &quot;undef&quot; if the current target is identified by an assertion. <p>&quot;scroll&quot; may change the &quot;before&quot; and &quot;after&quot; attributes if the scroll value would cause the page to go off either end of the list. But the page size will be maintained.</p> </dd> 
<dt>scroll_page NUM</dt> 
<dd>Scroll by NUM pages. This method simple calculates the current page size and calls &quot;scroll&quot; with &quot;NUM * $page_size&quot;</dd> 
<dt>start</dt> 
<dd>Set the target entry to the start of the list. This method will change the &quot;before&quot; and &quot;after&quot; attributes to the target entry is the first entry in the page.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, Net::LDAP::Control::Sort, Net::LDAP::Control::VLVResponse</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

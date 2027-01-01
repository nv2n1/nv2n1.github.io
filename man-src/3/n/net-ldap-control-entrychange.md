---
title: "Net::LDAP::Control::EntryChange(3)"
name: "net-ldap-control-entrychange"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control-entrychange/"
description: "Net::LDAP::Control::EntryChange – LDAPv3 Entry Change Notification control object"
---

<p>Net::LDAP::Control::EntryChange – LDAPv3 Entry Change Notification control object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Control::PersistentSearch;
 use Net::LDAP::Constant qw(LDAP_CONTROL_ENTRYCHANGE);
 $ldap = Net::LDAP-&gt;new( "ldap.mydomain.eg" );
 $persist = Net::LDAP::Control::PersistentSearch-&gt;new( changeTypes =&gt; 15,
                                                       changesOnly =&gt; 1,
                                                       returnECs =&gt; 1 );
 $srch = $ldap-&gt;search( base     =&gt; "cn=People,dc=mydomain,dc=eg",
                        filter   =&gt; "(objectClass=person)",
                        callback =&gt; \&amp;process_entry, # call for each entry
                        control  =&gt; [ $persist ] );
 die "error: ",$srch-&gt;code(),": ",$srch-&gt;error()  if ($srch-&gt;code());
 sub process_entry {
   my $message = shift;
   my $entry = shift;
   my ($control) = $message-&gt;control(LDAP_CONTROL_ENTRYCHANGE);
   print $control-&gt;changeType()."\t".$entry-&gt;dn()."\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control::EntryChange&quot; provides an interface for the creation and manipulation of objects that represent the &quot;EntryChangeNotification&quot; control as described by draft-smith-psearch-ldap-03.txt.</p> <h2>CONSTRUCTOR ARGUMENTS</h2>
<p>In addition to the constructor arguments described in Net::LDAP::Control the following are provided.</p>
<dl> 
<dt>changeType</dt> 
<dd>An integer value telling the type of LDAP operation that the entry has undergone. It is one of the following values (which represent the LDAP operations indicated next to them):</dd>
</dl> <dl> 
<dt>1 = add</dt> 
 
<dt>2 = delete</dt> 
 
<dt>4 = modify</dt> 
 
<dt>8 = modDN</dt> 

</dl> 
<dl> 
<dt>previousDN</dt> 
<dd>When changeType is 8 (for modDN) this parameter tells the entry's DN before the modDN operation. In all other cases this value is not defined.</dd> 
<dt>changeNumber</dt> 
<dd>This is the change number according to &lt;draft-good-ldap-changelog-03.txt&gt; assigned by a server for the change. If a server supports an LDAP Change Log it should include this field.</dd>
</dl>
<p>Usually you do not need to create a &quot;Net::LDAP::Control::EntryChange&quot; control yourself because it is provided by the server in response to an option with the &quot;Net::LDAP::Control::PersistentSearch&quot; control.</p> <h2>METHODS</h2>
<p>As with Net::LDAP::Control each constructor argument described above is also available as a method on the object which will return the current value for the attribute if called without an argument, and set a new value for the attribute if called with an argument.</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Control, Net::LDAP::Control::PersistentSearch</p> <h2>AUTHOR</h2>
<p>Peter Marschall &lt;peter@adpm.de&gt;, based on Net::LDAP::Control::Page from Graham Barr &lt;gbarr@pobox.com&gt; and the preparatory work of Don Miller &lt;donm@uidaho.edu&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Peter Marschall. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

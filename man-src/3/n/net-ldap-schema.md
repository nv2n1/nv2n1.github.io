---
title: "Net::LDAP::Schema(3)"
name: "net-ldap-schema"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-schema/"
description: "Net::LDAP::Schema – Load and manipulate an LDAP v3 Schema"
---

<p>Net::LDAP::Schema – Load and manipulate an LDAP v3 Schema</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 use Net::LDAP::Schema;
 #
 # Read schema from server
 #
 $ldap = Net::LDAP-&gt;new ( $server );
 $ldap-&gt;bind ( );
 $schema = $ldap-&gt;schema ( );
 #
 # Load from LDIF
 #
 $schema = Net::LDAP::Schema-&gt;new;
 $schema-&gt;parse ( "schema.ldif" ) or die $schema-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Schema&quot; provides a means to load an LDAP schema and query it for information regarding supported objectclasses, attributes and syntaxes.</p> <h2>METHODS</h2>
<p>Where a method is stated as taking the 'name or OID' of a schema item (which may be an object class, attribute or syntax) then a case-insensitive name or raw OID (object identifier, in dotted numeric string form, e.g. 2.5.4.0) may be supplied.</p>
<p>Each returned item of schema (e.g. an attribute definition) is returned in a HASH. The keys in the returned HASH are lowercase versions of the keys read from the server. Here's a partial list (not all HASHes define all keys) although note that RFC 4512 permits other keys as well:</p>

<pre> name
 desc
 obsolete
 sup
 equality
 ordering
 substr
 syntax
 single-value
 collective
 no-user-modification
 usage
 abstract
 structural
 auxiliary
 must
 may
 applies
 aux
 not
 oc
 form
</pre>
<dl> 
<dt>all_attributes ( )</dt> 
 
<dt>all_ditcontentrules ( )</dt> 
 
<dt>all_ditstructurerules ( )</dt> 
 
<dt>all_matchingrules ( )</dt> 
 
<dt>all_matchingruleuses ( )</dt> 
 
<dt>all_nameforms ( )</dt> 
 
<dt>all_objectclasses ( )</dt> 
 
<dt>all_syntaxes ( )</dt> 
<dd>Returns a list of all the requested types in the schema.</dd> 
<dt>attribute ( NAME )</dt> 
 
<dt>ditcontentrule ( NAME )</dt> 
 
<dt>ditstructurerule ( NAME )</dt> 
 
<dt>matchingrule ( NAME )</dt> 
 
<dt>matchingruleuse ( NAME )</dt> 
 
<dt>nameform ( NAME )</dt> 
 
<dt>objectclass ( NAME )</dt> 
 
<dt>syntax ( NAME )</dt> 
<dd>Returns a reference to a hash, or &quot;undef&quot; if the schema item does not exist. &quot;NAME&quot; can be a name or an OID.  <pre> $attr_href = $schema-&gt;attribute( &quot;attrname&quot; );
    </pre> </dd> 
<dt>dump ( )</dt> 
<dd>Dump the raw schema information to standard out.</dd> 
<dt>dump ( FILENAME )</dt> 
<dd>Dump the raw schema information to a file.  <pre> $result = $schema-&gt;dump ( &quot;./schema.dump&quot; );
    </pre> <p>If no schema data is returned from directory server, the method will return undefined. Otherwise a value of 1 is always returned.</p> </dd> 
<dt>error ( )</dt> 
<dd>Returns the last error encountered when parsing the schema.</dd> 
<dt>may ( OBJECTCLASS )</dt> 
<dd>Given an argument which is the name or OID of a known object class, returns a list of HASHes describing the attributes which are optional in the class.  <pre>  @may = $schema-&gt;may ( $oc );
  # First optional attr has the name '$may[0]-&gt;{name}'
    </pre> </dd> 
<dt>must ( OBJECTCLASS )</dt> 
<dd>Given an argument which is the name or OID of a known object class, returns a list of HASHes describing the attributes which are mandatory in the class.  <pre>  @must = $schema-&gt;must ( $oc );
    </pre> </dd> 
<dt>parse ( MESG )</dt> 
 
<dt>parse ( ENTRY )</dt> 
 
<dt>parse ( FILENAME )</dt> 
<dd>Takes a single argument which can be any of, a message object returned from an LDAP search, a &quot;Net::LDAP::Entry&quot; object or the name of a file containing an LDIF form of the schema. <p>If the argument is a message result from a search, &quot;Net::LDAP::Schema&quot; will parse the schema from the first entry returned.</p> <p>Returns true on success and &quot;undef&quot; on error.</p> </dd> 
<dt>superclass ( NAME )</dt> 
<dd>Given an argument which is the name or OID of a known objectclass, returns the list of names of the immediate superclasses.</dd> 
<dt>attribute_syntax ( NAME )</dt> 
<dd>Given an attribute name, return the actual syntax taking into account attribute supertypes.</dd> 
<dt>matchingrule_for_attribute ( NAME, RULE )</dt> 
<dd>Given an attribute name and a matching rule (&quot;equality&quot;, &quot;substr&quot;, etc), return the actual rule taking into account attribute supertypes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::RFC</p> <h2>AUTHORS</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt; John Berthels &lt;jjb@nexor.co.uk&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

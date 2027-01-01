---
title: "Net::LDAP::Intermediate(3)"
name: "net-ldap-intermediate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-intermediate/"
description: "Net::LDAP::Intermediate – LDAPv3 intermediate response object base class"
---

<p>Net::LDAP::Intermediate – LDAPv3 intermediate response object base class</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP::Intermediate;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Intermediate&quot; is a base-class for LDAPv3 intermediate response objects.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is a list of name/value pairs, valid arguments are:</dd>
</dl> <dl> 
<dt>responseName</dt> 
<dd>A dotted-decimal representation of an OBJECT IDENTIFIER which uniquely identifies the intermediate response. This prevents conflicts between intermediate response names.</dd> 
<dt>responseValue</dt> 
<dd>Optional information associated with the intermediate response. It's format is specific to the particular intermediate response.</dd>
</dl> 
<dl> 
<dt>from_asn ( ASN )</dt> 
<dd>ASN is a HASH reference, normally extracted from a PDU. It will contain a &quot;responseName&quot; element and optionally &quot;responseValue&quot; element. On return ASN will be blessed into a package. If &quot;responseName&quot; is a registered OID, then ASN will be blessed into the registered package, if not then ASN will be blessed into Net::LDAP::Intermediate. <p>This constructor is used internally by Net::LDAP and assumes that HASH passed contains a valid intermediate response. It should be used with <b>caution</b>.</p> </dd>
</dl> <h2>METHODS</h2>
<p>In addition to the methods listed below, each of the named parameters to &quot;new&quot; is also available as a method. &quot;responseName&quot; will return the OID of the intermediate response object. &quot;responseValue&quot; is set/get methods and will return the current value for each attribute if called without arguments, but may also be called with arguments to set new values.</p>
<dl> 
<dt>error ()</dt> 
<dd>If there has been an error returns a description of the error, otherwise it will return &quot;undef&quot;</dd> 
<dt>init ()</dt> 
<dd>&quot;init&quot; will be called as the last step in both constructors. What it does will depend on the sub-class. It must always return the object.</dd> 
<dt>register ( OID )</dt> 
<dd>&quot;register&quot; is provided for sub-class implementors. It should be called as a class method on a sub-class of Net::LDAP::Intermediate with the OID that the class will handle. Net::LDAP::Intermediate will remember this class and OID pair and use it in the following situations.</dd>
</dl> <ul> <li>&quot;new&quot; is called as a class method on the Net::LDAP::Intermediate package and OID is passed as the responseName. The returned object will be blessed into the package that registered the OID.</li> <li>&quot;new&quot; is called as a class method on a registered package and the &quot;responseName&quot; is not specified. The &quot;responseName&quot; will be set to the OID registered by that package.</li> <li>&quot;from_asn&quot; is called to construct an object from ASN. The returned object will be blessed into the package which was registered to handle the OID in the ASN.</li>
</ul> 
<dl> 
<dt>( to_asn )</dt> 
<dd>Returns a structure suitable for passing to Convert::ASN1 for encoding. This method will be called by Net::LDAP when the intermediate response is used. <p>The base class implementation of this method will call the &quot;responseValue&quot; method without arguments to allow a sub-class to encode it's value. Sub-classes should not need to override this method.</p> </dd> 
<dt>valid ()</dt> 
<dd>Returns true if the object is valid and can be encoded. The default implementation for this method is to return TRUE if there is no error, but sub-classes may override that.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP Net::LDAP::Extension Net::LDAP::Search Net::LDAP::Intermediate::SyncInfo</p> <h2>AUTHOR</h2>
<p>Mathieu Parent &lt;math.parent@gmail.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008 Mathieu Parent. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

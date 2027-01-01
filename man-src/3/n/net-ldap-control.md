---
title: "Net::LDAP::Control(3)"
name: "net-ldap-control"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-control/"
description: "Net::LDAP::Control – LDAPv3 control object base class"
---

<p>Net::LDAP::Control – LDAPv3 control object base class</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP::Control;
 use Net::LDAP::Constant qw( LDAP_CONTROL_MANAGEDSAIT );
 my $req_ctrl1 = Net::LDAP::Control-&gt;new( type =&gt; LDAP_CONTROL_MANAGEDSAIT );
 my $req_ctrl2 = Net::LDAP::Control-&gt;new(
   type     =&gt; "1.2.3.4",
   value    =&gt; "help",
   critical =&gt; 0
 );
 $mesg = $ldap-&gt;search( @args, control =&gt; [ $req_ctrl1, $req_ctrl2 ]);
 my @res_ctrls = $mesg-&gt;control();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::LDAP::Control&quot; is the base-class for LDAPv3 control objects.</p>
<p>Controls provide a mechanism that allows one to extend the semantics and arguments of LDAP operations. Controls may be attached to LDAP operations, and only affect the semantics of the operation they are attached to.</p>
<p>Controls sent by clients are termed <i>request controls</i>, and are set using the &quot;control&quot; option of the respective LDAP operations. Controls sent by servers are called <i>response controls</i>, they can be found using the &quot;control()&quot; method of the response message objects.</p>
<p>Servers announce the controls they support in the attribute &quot;supportedControls&quot; in their RootDSE.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new ( ARGS )</dt> 
<dd>ARGS is a list of name/value pairs, valid arguments are:</dd>
</dl> <dl> 
<dt>critical</dt> 
<dd>A Boolean value, if TRUE and the control is unrecognized by the server or is inappropriate for the requested operation then the server will return an error and the operation will not be performed. <p>If FALSE and the control is unrecognized by the server or is inappropriate for the requested operation then the server will ignore the control and perform the requested operation as if the control was not given.</p> <p>If absent, FALSE is assumed.</p> </dd> 
<dt>type</dt> 
<dd>A dotted-decimal representation of an OBJECT IDENTIFIER which uniquely identifies the control. This prevents conflicts between control names. <p>This may be omitted if the constructor is being called on a sub-class of Net::LDAP::Control which has registered to be associated with an OID. If the constructor is being called on the Net::LDAP::Control package, then this argument must be given. If the given OID has been registered by a package, then the returned object will be of the type registered to handle that OID.</p> </dd> 
<dt>value</dt> 
<dd>Optional information associated with the control. Its format is specific to the particular control.</dd>
</dl> 
<dl> 
<dt>from_asn ( ASN )</dt> 
<dd>ASN is a HASH reference, normally extracted from a PDU. It will contain a &quot;type&quot; element and optionally &quot;critical&quot; and &quot;value&quot; elements. On return ASN will be blessed into a package. If &quot;type&quot; is a registered OID, then ASN will be blessed into the registered package, if not then ASN will be blessed into Net::LDAP::Control. <p>This constructor is used internally by Net::LDAP and assumes that HASH passed contains a valid control. It should be used with <b>caution</b>.</p> </dd>
</dl> <h2>METHODS</h2>
<p>In addition to the methods listed below, each of the named parameters to &quot;new&quot; is also available as a method. &quot;type&quot; will return the OID of the control object. &quot;value&quot; and &quot;critical&quot; are set/get methods and will return the current value for each attribute if called without arguments, but may also be called with arguments to set new values.</p>
<dl> 
<dt>error ()</dt> 
<dd>If there has been an error returns a description of the error, otherwise it will return &quot;undef&quot;</dd> 
<dt>init ()</dt> 
<dd>&quot;init&quot; will be called as the last step in both constructors. What it does will depend on the sub-class. It must always return the object.</dd> 
<dt>register ( OID )</dt> 
<dd>&quot;register&quot; is provided for sub-class implementors. It should be called as a class method on a sub-class of Net::LDAP::Control with the OID that the class will handle. Net::LDAP::Control will remember this class and OID pair and use it in the following situations.</dd>
</dl> <ul> <li>&quot;new&quot; is called as a class method on the Net::LDAP::Control package and OID is passed as the type. The returned object will be blessed into the package that registered the OID.</li> <li>&quot;new&quot; is called as a class method on a registered package and the &quot;type&quot; is not specified. The &quot;type&quot; will be set to the OID registered by that package.</li> <li>&quot;from_asn&quot; is called to construct an object from ASN. The returned object will be blessed into the package which was registered to handle the OID in the ASN.</li>
</ul> 
<dl> 
<dt>( to_asn )</dt> 
<dd>Returns a structure suitable for passing to Convert::ASN1 for encoding. This method will be called by Net::LDAP when the control is used. <p>The base class implementation of this method will call the &quot;value&quot; method without arguments to allow a sub-class to encode it's value. Sub-classes should not need to override this method.</p> </dd> 
<dt>valid ()</dt> 
<dd>Returns true if the object is valid and can be encoded. The default implementation for this method is to return TRUE if there is no error, but sub-classes may override that.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::RootDSE, Net::LDAP::Control::Assertion, Net::LDAP::Control::DontUseCopy, Net::LDAP::Control::EntryChange, Net::LDAP::Control::ManageDsaIT, Net::LDAP::Control::MatchedValues, Net::LDAP::Control::Paged, Net::LDAP::Control::PasswordPolicy, Net::LDAP::Control::PersistentSearch, Net::LDAP::Control::PostRead, Net::LDAP::Control::PreRead, Net::LDAP::Control::ProxyAuth, Net::LDAP::Control::Relax, Net::LDAP::Control::Sort, Net::LDAP::Control::SortResult, Net::LDAP::Control::SyncDone, Net::LDAP::Control::SyncRequest, Net::LDAP::Control::SyncState, Net::LDAP::Control::TreeDelete, Net::LDAP::Control::VLV, Net::LDAP::Control::VLVResponse</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

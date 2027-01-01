---
title: "GnuPG::Revoker(3)"
name: "gnupg-revoker"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-revoker/"
description: "GnuPG::Revoker – GnuPG Key Revoker Objects"
---

<p>GnuPG::Revoker – GnuPG Key Revoker Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::PrimaryKey object in $key
  my $revokerfpr = $key-&gt;revokers-&gt;[0]-&gt;fingerprint();</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Revoker objects are generally not instantiated on their own, but rather as part of GnuPG::Key objects. They represent a statement that another key is designated to revoke certifications made by the key in question.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members.</dd> 
<dt><b>is_sensitive()</b></dt> 
<dd>Returns 0 if the revoker information can be freely distributed. If this is non-zero, the information should be treated as &quot;sensitive&quot;. <p>Please see http://tools.ietf.org/html/rfc4880#section-5.2.3.15 for more explanation.</p> </dd> 
<dt>compare( <i>$other</i><i></i>, <i></i><i>$deep</i><i></i> )</dt> 
<dd>Returns non-zero only when this designated revoker is identical to the other GnuPG::Revoker. If $deep is present and non-zero, the revokers' signatures will also be compared.</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>fingerprint</dt> 
<dd>A GnuPG::Fingerprint object indicating the fingerprint of the specified revoking key. (Note that this is *not* the fingerprint of the key whose signatures can be revoked by this revoker).</dd> 
<dt>algo_num</dt> 
<dd>The numeric identifier of the algorithm of the revoker's key.</dd> 
<dt>signatures</dt> 
<dd>A list of GnuPG::Signature objects which cryptographically bind the designated revoker to the primary key. If the material was instantiated using the *<b>_with_sigs()</b> functions from GnuPG::Interface, then a valid revoker designation should have a valid signature associated with it from the relevant key doing the designation (not from the revoker's key). <p>Note that designated revoker certifications are themselves irrevocable, so there is no analogous list of revocations in a GnuPG::Revoker object.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Interface, GnuPG::Fingerprint, GnuPG::Key, GnuPG::Signature, &lt;http://tools.ietf.org/html/rfc4880#section-5.2.3.15&gt;</p>

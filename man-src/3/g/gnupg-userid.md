---
title: "GnuPG::UserId(3)"
name: "gnupg-userid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-userid/"
description: "GnuPG::UserId – GnuPG User ID Objects"
---

<p>GnuPG::UserId – GnuPG User ID Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::PublicKey object in $publickey
  my $user_id = $publickey-&gt;user_ids_ref-&gt;[0]-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::UserId objects are generally not instantiated on their own, but rather as part of GnuPG::PublicKey or GnuPG::SecretKey objects.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members;</dd> 
<dt>compare( <i>$other</i><i></i>, <i></i><i>$deep</i><i></i> )</dt> 
<dd>Returns non-zero only when this User ID is identical to the other GnuPG::UserID. If $deep is present and non-zero, the User ID's signatures and revocations will also be compared.</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>as_string</dt> 
<dd>A string of the user id.</dd> 
<dt>validity</dt> 
<dd>A scalar holding the value GnuPG reports for the trust of authenticity (a.k.a.) validity of a key. See GnuPG's DETAILS file for details.</dd> 
<dt>signatures</dt> 
<dd>A list of GnuPG::Signature objects embodying the signatures on this user id.</dd> 
<dt>revocations</dt> 
<dd>A list of revocations associated with this User ID, stored as GnuPG::Signature objects (since revocations are a type of certification as well).</dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Signature,</p>

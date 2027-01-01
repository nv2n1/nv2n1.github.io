---
title: "GnuPG::SubKey(3)"
name: "gnupg-subkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-subkey/"
description: "GnuPG::SubKey – GnuPG Sub Key objects"
---

<p>GnuPG::SubKey – GnuPG Sub Key objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::PublicKey object in $key
  my @subkeys = $key-&gt;subkeys();
  # now GnuPG::SubKey objects are in @subkeys</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::SubKey objects are generally instantiated through various methods of GnuPG::Interface. They embody various aspects of a GnuPG sub key.</p>
<p>This package inherits data members and object methods from GnuPG::Key, which are not described here, but rather in GnuPG::Key.</p> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>validity</dt> 
<dd>A scalar holding the value GnuPG reports for the trust of authenticity (a.k.a.) validity of a key. See GnuPG's DETAILS file for details.</dd> 
<dt>local_id</dt> 
<dd>GnuPG's local id for the key.</dd> 
<dt>owner_trust</dt> 
<dd>The scalar value GnuPG reports as the ownertrust for this key. See GnuPG's DETAILS file for details.</dd> 
<dt>signature</dt> 
<dd>* DEPRECATED* <p>A GnuPG::Signature object holding the representation of the signature on this key. Please use signatures (see GnuPG::Key) instead of signature. Using signature, you will get an arbitrary signature from the set of available signatures.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Key, GnuPG::Signature,</p>

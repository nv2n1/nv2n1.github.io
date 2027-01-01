---
title: "GnuPG::PrimaryKey(3)"
name: "gnupg-primarykey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-primarykey/"
description: "GnuPG::PrimaryKey – GnuPG Primary Key Objects"
---

<p>GnuPG::PrimaryKey – GnuPG Primary Key Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::Interface object in $gnupg
  my @keys = $gnupg-&gt;get_public_keys( 'ftobin' );
  # or
  my @keys = $gnupg-&gt;get_secret_keys( 'ftobin' );
  # now GnuPG::PrimaryKey objects are in @keys</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::PrimaryKey objects are generally instantiated as GnuPG::PublicKey or GnuPG::SecretKey objects through various methods of GnuPG::Interface. They embody various aspects of a GnuPG primary key.</p>
<p>This package inherits data members and object methods from GnuPG::Key, which is not described here, but rather in GnuPG::Key.</p> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>user_ids</dt> 
<dd>A list of GnuPG::UserId objects associated with this key.</dd> 
<dt>user_attributes</dt> 
<dd>A list of GnuPG::UserAttribute objects associated with this key.</dd> 
<dt>subkeys</dt> 
<dd>A list of GnuPG::SubKey objects associated with this key.</dd> 
<dt>local_id</dt> 
<dd>WARNING: DO NOT USE. This used to mean GnuPG's local id for the key, but modern versions of GnuPG do not produce it. Expect this to be the empty string or undef.</dd> 
<dt>owner_trust</dt> 
<dd>The scalar value GnuPG reports as the ownertrust for this key. See GnuPG's DETAILS file for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Key, GnuPG::UserId, GnuPG::SubKey,</p>

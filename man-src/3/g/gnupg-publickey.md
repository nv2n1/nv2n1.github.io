---
title: "GnuPG::PublicKey(3)"
name: "gnupg-publickey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-publickey/"
description: "GnuPG::PublicKey – GnuPG Public Key Objects"
---

<p>GnuPG::PublicKey – GnuPG Public Key Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::Interface object in $gnupg
  my @keys = $gnupg-&gt;get_public_keys( 'ftobin' );
  # now GnuPG::PublicKey objects are in @keys</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::PublicKey objects are generally instantiated through various methods of GnuPG::Interface. They embody various aspects of a GnuPG public key.</p>
<p>This package inherits data members and object methods from GnuPG::PrimaryKey, which is not described here, but rather in GnuPG::PrimaryKey.</p>
<p>Currently, this package is functionally no different from GnuPG::PrimaryKey.</p> <h2>SEE ALSO</h2>
<p>GnuPG::PrimaryKey,</p>

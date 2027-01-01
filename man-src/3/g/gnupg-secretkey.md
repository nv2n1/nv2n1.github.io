---
title: "GnuPG::SecretKey(3)"
name: "gnupg-secretkey"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-secretkey/"
description: "GnuPG::SecretKey – GnuPG Secret Key Objects"
---

<p>GnuPG::SecretKey – GnuPG Secret Key Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::Interface object in $gnupg
  my @keys = $gnupg-&gt;get_secret_keys( 'ftobin' );
  # now GnuPG::SecretKey objects are in @keys</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::SecretKey objects are generally instantiated through various methods of GnuPG::Interface. They embody various aspects of a GnuPG secret key.</p>
<p>This package inherits data members and object methods from GnuPG::PrimaryKey, which is described here, but rather in GnuPG::PrimaryKey.</p>
<p>Currently, this package is functionally no different from GnuPG::PrimaryKey.</p> <h2>SEE ALSO</h2>
<p>GnuPG::PrimaryKey,</p>

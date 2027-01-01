---
title: "GnuPG::Fingerprint(3)"
name: "gnupg-fingerprint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-fingerprint/"
description: "GnuPG::Fingerprint – GnuPG Fingerprint Objects"
---

<p>GnuPG::Fingerprint – GnuPG Fingerprint Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::Key in $key
  my $fingerprint = $key-&gt;fingerprint-&gt;as_hex_string();</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Fingerprint objects are generally part of GnuPG::Key objects, and are not created on their own.</p> <h2>OBJECT METHODS</h2> <h3>Initialization Methods</h3>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members.</dd> 
<dt>hash_init( <i>%args</i><i></i> ).</dt> 
 
<dt>compare( <i>$other</i><i></i> )</dt> 
<dd>Returns non-zero only when this fingerprint is identical to the other GnuPG::Fingerprint.</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>as_hex_string</dt> 
<dd>This is the hex value of the fingerprint that the object embodies, in string format.</dd>
</dl> <h2>SEE ALSO</h2>
<p>GnuPG::Key,</p>

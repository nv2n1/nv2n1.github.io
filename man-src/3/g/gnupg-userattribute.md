---
title: "GnuPG::UserAttribute(3)"
name: "gnupg-userattribute"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-userattribute/"
description: "GnuPG::UserAttribute – GnuPG User Attribute Objects"
---

<p>GnuPG::UserAttribute – GnuPG User Attribute Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::PublicKey object in $publickey
  my $jpgs_size = $publickey-&gt;user_attributes-&gt;[0]-&gt;subpacket_total_size();</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::UserAttribute objects are generally not instantiated on their own, but rather as part of GnuPG::PublicKey or GnuPG::SecretKey objects.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members;</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>validity</dt> 
<dd>A scalar holding the value GnuPG reports for the calculated validity of the binding between this User Attribute packet and its associated primary key. See GnuPG's DETAILS file for details.</dd> 
<dt>subpacket_count</dt> 
<dd>A scalar holding the number of attribute subpackets. This is usually 1, as most UATs seen in the wild contain a single image in JPEG format.</dd> 
<dt>subpacket_total_size</dt> 
<dd>A scalar holding the total byte count of all attribute subpackets.</dd> 
<dt>signatures</dt> 
<dd>A list of GnuPG::Signature objects embodying the signatures on this user attribute.</dd> 
<dt>revocations</dt> 
<dd>A list of revocations associated with this User Attribute, stored as GnuPG::Signature objects (since revocations are a type of certification as well).</dd>
</dl> <h2>BUGS</h2>
<p>No useful information about the embedded attributes is provided yet. It would be nice to be able to get ahold of the raw JPEG material.</p> <h2>SEE ALSO</h2>
<p>GnuPG::Signature,</p>

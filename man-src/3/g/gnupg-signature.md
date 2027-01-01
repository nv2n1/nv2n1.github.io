---
title: "GnuPG::Signature(3)"
name: "gnupg-signature"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnupg-signature/"
description: "GnuPG::Signature – GnuPG Key Signature Objects"
---

<p>GnuPG::Signature – GnuPG Key Signature Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  # assumes a GnuPG::Key or GnuPG::UserID or GnuPG::UserAttribute object in $signed
  my $signing_id = $signed-&gt;signatures-&gt;[0]-&gt;hex_id();</code></pre><h2>DESCRIPTION</h2>
<p>GnuPG::Signature objects are generally not instantiated on their own, but rather as part of GnuPG::Key objects. They embody various aspects of a GnuPG signature on a key.</p> <h2>OBJECT METHODS</h2>
<dl> 
<dt>new( <i>%initialization_args</i><i></i> )</dt> 
<dd>This methods creates a new object. The optional arguments are initialization of data members.</dd> 
<dt><b>is_valid()</b></dt> 
<dd>Returns 1 if GnuPG was able to cryptographically verify the signature, otherwise 0.</dd> 
<dt>compare( <i>$other</i><i></i> )</dt> 
<dd>Returns non-zero only when this Signature is identical to the other GnuPG::Signature.</dd>
</dl> <h2>OBJECT DATA MEMBERS</h2>
<dl> 
<dt>validity</dt> 
<dd>A character indicating the cryptographic validity of the key. GnuPG uses at least the following characters: &quot;!&quot; means valid, &quot;-&quot; means not valid, &quot;?&quot; means unknown (e.g. if the supposed signing key is not present in the local keyring), and &quot;%&quot; means an error occurred (e.g. a non-supported algorithm). See the documentation for --check-sigs in <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1).</dd> 
<dt>algo_num</dt> 
<dd>The number of the algorithm used for the signature.</dd> 
<dt>hex_id</dt> 
<dd>The hex id of the signing key.</dd> 
<dt>user_id_string</dt> 
<dd>The first user id string on the key that made the signature. This may not be defined if the signing key is not on the local keyring.</dd> 
<dt>sig_class</dt> 
<dd>Signature class. This is the numeric value of the class of signature. <p>A table of possible classes of signatures and their numeric types can be found at http://tools.ietf.org/html/rfc4880#section-5.2.1</p> </dd> 
<dt>is_exportable</dt> 
<dd>returns 0 for local-only signatures, non-zero for exportable signatures.</dd> 
<dt>date_string</dt> 
<dd>The formatted date the signature was performed on.</dd> 
<dt>date</dt> 
<dd>The date the signature was performed, represented as the number of seconds since midnight 1970-01-01 UTC.</dd> 
<dt>expiration_date_string</dt> 
<dd>The formatted date the signature will expire (signatures without expiration return undef).</dd> 
<dt>expiration_date</dt> 
<dd>The date the signature will expire, represented as the number of seconds since midnight 1970-01-01 UTC (signatures without expiration return undef)</dd>
</dl>

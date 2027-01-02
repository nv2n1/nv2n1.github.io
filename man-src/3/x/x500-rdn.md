---
title: "X500::RDN(3)"
name: "x500-rdn"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x500-rdn/"
description: "X500::RDN – handle X.500 RDNs (Relative Distinguished Names), parse and format them"
---

<p>X500::RDN – handle X.500 RDNs (Relative Distinguished Names), parse and format them</p> <h2>SYNOPSIS</h2>
<pre><code>  use X500::RDN;
  my $rdn = new X500::RDN ('c'=&gt;'DE');
  my $c = $rdn-&gt;getAttributeValue ('c');</code></pre><h2>DESCRIPTION</h2>
<p>This module handles X.500 RDNs (Relative Distinguished Names). This is a supporting module for X500::DN.</p> <h3>Methods</h3>
<ul> <li>$object = new X500::RDN ('type'=&gt;'value', 'type'=&gt;'value', ...); <p>Creates an RDN object from argument pairs, each pair an attribute type and value. With more than one pair as arguments, you will get a multi-valued RDN.</p> </li> <li>$object-&gt;<b>isMultivalued()</b>; <p>Returns whether the RDN is multi-valued.</p> </li> <li>$object-&gt;<b>getAttributeTypes()</b>; <p>Returns the RDN's attribute types, a list of strings.</p> </li> <li>$object-&gt;getAttributeValue (type); <p>Returns the RDN attribute's value.</p> </li> <li>$object-&gt;<b>getRFC2253String()</b>; <p>Returns the RDN as a string formatted according to RFC 2253 syntax.</p> </li> <li>$object-&gt;<b>getX500String()</b>; <p>Returns the RDN as a string formatted according to X.500 syntax. NOTE: This is a hack, there is no definition for a X.500 string syntax!?</p> </li> <li>$object-&gt;<b>getOpenSSLString()</b>; <p>Returns the RDN as a string formatted according to one of openssl's syntaxes. Croaks on multi-valued RDNs.</p> </li>
</ul> <h3>EXPORT</h3>
<p>None.</p>  <h2>AUTHOR</h2>
<p>Robert Joop &lt;yaph-070708@timesink.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002 Robert Joop. All Rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>X500::DN, perl.</p>

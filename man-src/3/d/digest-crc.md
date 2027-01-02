---
title: "Digest::CRC(3)"
name: "digest-crc"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-crc/"
description: "Digest::CRC – Generic CRC functions"
---

<p>Digest::CRC – Generic CRC functions</p> <h2>SYNOPSIS</h2>
<pre><code>  # Functional style
  use Digest::CRC qw(crc64 crc32 crc16 crcccitt crc crc8 crcopenpgparmor);
  $crc = crc64("123456789");
  $crc = crc32("123456789");
  $crc = crc16("123456789");
  $crc = crcccitt("123456789");
  $crc = crc8("123456789");
  $crc = crcopenpgparmor("123456789");
  $crc = crc($input,$width,$init,$xorout,$refout,$poly,$refin,$cont);
  # add data to existing
  $crc = crc32("ABCD", $crc);
  # OO style
  use Digest::CRC;
  $ctx = Digest::CRC-&gt;new(type=&gt;"crc16");
  $ctx = Digest::CRC-&gt;new(width=&gt;16, init=&gt;0x2345, xorout=&gt;0x0000, 
                          refout=&gt;1, poly=&gt;0x8005, refin=&gt;1, cont=&gt;1);
  $ctx-&gt;add($data);
  $ctx-&gt;addfile(*FILE);
  $digest = $ctx-&gt;digest;
  $digest = $ctx-&gt;hexdigest;
  $digest = $ctx-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Digest::CRC</b> module calculates CRC sums of all sorts. It contains wrapper functions with the correct parameters for CRC-CCITT, CRC-16, CRC-32 and CRC-64, as well as the CRC used in OpenPGP's ASCII-armored checksum.</p> <h2>SEE ALSO</h2>
<p>https://tools.ietf.org/html/rfc4880#section-6</p> <h2>AUTHOR</h2>
<p>Oliver Maul, oli@42.nu</p> <h2>COPYRIGHT</h2>
<p>CRC algorithm code taken from &quot;A PAINLESS GUIDE TO CRC ERROR DETECTION <br/> ALGORITHMS&quot;.</p>
<p>The author of this package disclaims all copyrights and releases it into the public domain.</p>

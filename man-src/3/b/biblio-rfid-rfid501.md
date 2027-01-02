---
title: "Biblio::RFID::RFID501(3)"
name: "biblio-rfid-rfid501"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-rfid501/"
description: "Biblio::RFID::RFID501 – RFID Standard for Libraries"
---

<p>Biblio::RFID::RFID501 – RFID Standard for Libraries</p> <h2>DESCRIPTION</h2>
<p>This module tries to decode tag format as described in document</p>

<pre>  RFID 501: RFID Standards for Libraries
</pre>
<p>&lt;http://solutions.3m.com/wps/portal/3M/en_US/3MLibrarySystems/Home/Resources/CaseStudiesAndWhitePapers/RFID501/&gt;</p>
<p>Goal is to be compatible with existing 3M Alphanumeric tag format which, as far as I know, isn't specificed anywhere. My documentation about this format is available at</p>
<p>&lt;http://saturn.ffzg.hr/rot13/index.cgi?hitchhikers_guide_to_rfid&gt;</p> <h2>Data model</h2> <h3>3M Alphanumeric tag</h3>
<pre> 0   04 is 00 tt   i [4 bit] = number of item in set    [1 .. i .. s]
                   s [4 bit] = total items in set
                   tt [8 bit] = item type
 1   dd dd dd dd   dd [16 bytes] = barcode data
 2   dd dd dd dd
 3   dd dd dd dd
 4   dd dd dd dd
 5   bb bl ll ll   b [12 bit] = branch [unsigned]
                   l [20 bit] = library [unsigned]
 6   cc cc cc cc   c [32 bit] = custom signed integer
</pre> <h3>3M Manufacturing Blank</h3>
<pre> 0   55 55 55 55
 1   55 55 55 55
 2   55 55 55 55
 3   55 55 55 55
 4   55 55 55 55
 5   55 55 55 55
 6   00 00 00 00
</pre> <h3>Generic blank</h3>
<pre> 0   00 00 00 00
 1   00 00 00 00
 2   00 00 00 00
</pre> <h2>Security</h2>
<p>AFI byte on RFID tag is used for security.</p>
<p>In my case, we have RFID door which can only read AFI bytes from tag and issue alarm sound or ignore it depending on value of byte.</p>
<dl> 
<dt>0xD7 214</dt> 
<dd>secured item (door will beep)</dd> 
<dt>0xDA 218</dt> 
<dd>unsecured (door will ignore it)</dd>
</dl> <h2>METHODS</h2> <h3>to_hash</h3>
<pre>  my $hash = Biblio::RFID::Decode::RFID501-&gt;to_hash( $bytes );
  my $hash = Biblio::RFID::Decode::RFID501-&gt;to_hash( [ 'blk1', 'blk2', ... , 'blk7' ] );
</pre> <h3>from_hash</h3>
<pre>  my $blocks = Biblio::RFID::Decode::RFID-&gt;from_hash({ content =&gt; &quot;1301234567&quot; });
</pre> <h3>blank_3m</h3> <h3>blank</h3>
<pre>  my $blocks = Biblio::RFID::Decode::RFID-&gt;blank;
</pre>

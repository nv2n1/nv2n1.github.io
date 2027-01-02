---
title: "Biblio::RFID::Reader::3M810(3)"
name: "biblio-rfid-reader-3m810"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-reader-3m810/"
description: "Biblio::RFID::Reader::3M810 – support for 3M 810 RFID reader"
---

<p>Biblio::RFID::Reader::3M810 – support for 3M 810 RFID reader</p> <h2>DESCRIPTION</h2>
<p>This module uses Biblio::RFID::Reader::Serial over USB/serial adapter with 3M 810 RFID reader, often used in library applications.</p>
<p>This is most mature implementation which supports full API defined in Biblio::RFID::Reader::API. This include scanning for all tags in reader range, reading and writing of data, and AFI security manipulation.</p>
<p>This implementation is developed using Portmon on Windows to capture serial traffic &lt;http://technet.microsoft.com/en-us/sysinternals/bb896644.aspx&gt;</p>
<p>Checksum for this reader is developed using help from &quot;selwyn&quot; &lt;http://stackoverflow.com/questions/149617/how-could-i-guess-a-checksum-algorithm&gt;</p>
<p>More inforation about process of reverse engeeniring protocol with this reader is available at &lt;http://blog.rot13.org/rfid/&gt;</p> <h3>afi_retry</h3>
<p>This specified how many times will driver try to write afi to tag</p>

<pre>  Biblio::RFID::Reader::3M810::afi_retry = 100;
</pre> <h2>SEE ALSO</h2>
<p>Biblio::RFID::Reader::API</p>

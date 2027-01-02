---
title: "Biblio::RFID::Reader::Serial(3)"
name: "biblio-rfid-reader-serial"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-reader-serial/"
description: "Biblio::RFID::Reader::Serial – base class for serial or serial over TCP RFID readers"
---

<p>Biblio::RFID::Reader::Serial – base class for serial or serial over TCP RFID readers</p> <h2>METHODS</h2> <h3>new</h3>
<p>Open serial port (if needed) and init reader</p> <h3>port</h3>
<p>Tries to open usb serial ports &quot;/dev/ttyUSB*&quot; and serial ports &quot;/dev/ttyS*&quot;</p>

<pre>  my $serial_obj = $self-&gt;port;
</pre>
<p>To try just one device use &quot;RFID_DEVICE=/dev/ttyUSB1&quot; environment variable</p>
<p>If you want to define serial connection over TCP socket, you have to export enviroment variable &quot;RFID_TCP=hostname:port&quot;.</p> <h2>SEE ALSO</h2>
<p>Biblio::RFID::Reader::3M810</p>
<p>Biblio::RFID::Reader::CPRM01</p>
<p>Biblio::RFID::Reader::API</p>

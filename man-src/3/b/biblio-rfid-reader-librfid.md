---
title: "Biblio::RFID::Reader::librfid(3)"
name: "biblio-rfid-reader-librfid"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-rfid-reader-librfid/"
description: "Biblio::RFID::Reader::librfid – execute librfid-tool"
---

<p>Biblio::RFID::Reader::librfid – execute librfid-tool</p> <h2>DESCRIPTION</h2>
<p>This is wrapper around &quot;librfid-tool&quot; from</p>
<p>&lt;http://openmrtd.org/projects/librfid/&gt;</p>
<p>Due to limitation of librfid-tool only &quot;inventory&quot; in Biblio::RFID::Reader::API and &quot;read_blocks&quot; in Biblio::RFID::Reader::API is supported.</p>
<p>This version uses modidified &quot;librfid-tool&quot; which supports new &quot;-s&quot; flag which reads sectors 0-3 with &quot;-k&quot; key and sectors 4-7 with key from &quot;-s&quot; option.</p>
<p>However, this code might provide template for integration with any command-line utilities for different RFID readers.</p>
<p>Currently tested with only with Omnikey CardMan 5321 which has problems. After a while it stops responding to commands by &quot;librfid-tool&quot; so I provided small C program to reset it:</p>
<p>&quot;examples/usbreset.c&quot;</p>

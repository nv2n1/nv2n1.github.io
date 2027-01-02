---
title: "MARC::File::Encode(3)"
name: "marc-file-encode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-file-encode/"
description: "MARC::File::Encode – Encode wrapper for MARC::Record"
---

<p>MARC::File::Encode – Encode wrapper for MARC::Record</p> <h2>DESCRIPTION</h2>
<p>Encode.pm exports <b>encode()</b> by default, and MARC::File::USMARC already has a function <b>encode()</b> so we need this wrapper to keep things the way they are. I was half tempted to change <b>MARC::File::USMARC::encode()</b> to something else but there could very well be code in the wild that uses it directly and I don't want to break backwards compat. This probably comes with a performance hit of some kind.</p> <h3><b>marc_to_utf8()</b></h3>
<p>Simple wrapper around <b>Encode::decode()</b>.</p>

---
title: "eidenv(1)"
name: "eidenv"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eidenv/"
description: "eidenv – utility for accessing visible data from electronic identity cards"
---

<p>eidenv – utility for accessing visible data from electronic identity cards</p> <h2>SYNOPSIS</h2>
<pre><code>eidenv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>eidenv</b> utility is used for accessing data from electronic identity cards (like national eID cards) which might not be present in PKCS#15 objects but available in custom files on the card. The data can be printed on screen or used by other programs via environment variables.</p> <h2>OPTIONS</h2>
<p><b>--exec</b> <i>prog</i>, <b>-x</b> <i>prog</i></p>
<p>Executes the given program with data in environment variables.</p>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--print</b>, <b>-p</b></p>
<p>Prints all data fields from the card, like validity period, document number etc.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--stats</b>, <b>-t</b></p>
<p>Prints key usage statistics (only for Estonian ID card).</p>
<p><b>--version</b>, <b>-v</b></p>
<p>Prints the version of the utility and exits.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted</p> <h2>AUTHORS</h2>
<p><b>eidenv</b> utility was written by Stef Hoeben and Martin Paljak &lt;martin@martinpaljak.net&gt;.</p>

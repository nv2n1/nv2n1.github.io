---
title: "text2tt(1)"
name: "text2tt"
section: "1"
letter: "t"
url: "/docs/linux/man/1-text2tt/"
description: "text2tt – Convert text to Touch Tone representation"
---

<p>text2tt – Convert text to Touch Tone representation</p>

 <h2>SYNOPSIS</h2>
<pre><code>text2tt text ...</code></pre><h2>DESCRIPTION</h2>
<p><b>text2tt</b> converts text to the Touch Tone sequence used by APRStt. There are two types of encoding:</p> <p><b>Multi-Press</b> - Used for comments.</p> <p>Letters are represented by one or more presses of the same key depending on their order listed on the button. e.g. Press 5 key once for J, twice for K, thrice for L.</p>
<p>To specify a digit use the number of letters listed on the button plus one. e.g. Press 5 key four times to get digit 5. When two characters in a row use the same key, use the &quot;A&quot; key as a separator.</p> <p><b>Two-Key</b> - Used for callsigns.</p> <p>Digits are represented by a single key press.</p>
<p>Letters (or space) are represented by the corresponding key followed by A, B, C, or D depending on the order of the letter in the order listed.</p> <p>This application will convert using both methods.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>None.</dt> 

</dl> <h2>EXAMPLES</h2>
<p><b>text2tt abcdefg 0123</b></p>

<p>Push buttons for multi-press method:</p>
<p>&quot;2A22A2223A33A33340A00122223333&quot;</p>
<p>Push buttons for two-key method:</p>
<p>&quot;2A2B2C3A3B3C4A0A0123&quot;</p>

 <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>

---
title: "decode_aprs(1)"
name: "decode_aprs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-decode_aprs/"
description: "decode_aprs – Convert APRS raw data to human readable form."
---

<p>decode_aprs – Convert APRS raw data to human readable form.</p>

 <h2>SYNOPSIS</h2>
<p>decode_aprs [ text-file ]</p><p>text-file should contain AX.25 packets in the standard monitoring format or as a series two digit hexadecimal numbers. If the first number is 00 or c0, it will be treated as a KISS frame. If no file specified, data will be read from stdin.</p><h2>DESCRIPTION</h2>
<p><b>decode_aprs</b> is useful for understanding sometimes obscure APRS packets and finding errors.</p>

 <h2>OPTIONS</h2>
<p>None.</p>

 <h2>EXAMPLES</h2>
<p>You see something like this show up on your screen:</p>

<p>M0XER-3&gt;APRS63,WIDE2-1:!/4\;u/)K$O J]YD/A=041216|h`RY(1&gt;q!(|</p>
<p>What does it mean? If you haven't spent a lot of time studying the APRS protocol specification, most of it probably looks like random noise. Pipe it into decode_aprs to find out.</p>

<p><b>echo 'M0XER-3&gt;APRS63,WIDE2-1:!/4\;u/)K$O J]YD/A=041216|h`RY(1&gt;q!(|' | decode_aprs</b></p>
<p>http://www.findu.com/cgi-bin/errors.cgi has a never-ending collection of packets with errors. Sometimes it's not obvious what is wrong with them. Dire Wolf will usually tell you what is wrong. First, cut-n-paste the bad packets into a text file. Here a few examples:</p>
 <pre>n2cma&gt;APRS,TCPIP*,qAC,SEVENTH:@212127z43.2333n/77.1w_338/002g001t025P000h65b10208.wview_5_19_0</pre>
<pre>K0YTH-10&gt;APNU3B,NULL,qAR,K0DMF-10:!4601.5NS09255.52W#PHG6360/W2,MNn 444.575</pre>
<pre>00 82 a0 ae ae 62 60 e0 82 96 68 84 40 40 60 9c 68 b0 ae 86 40 e0 40 ae 92 88 8a 64 63 03 f0 3e 45 4d 36 34 6e 65 2f 23 20 45 63 68 6f 6c 69 6e 6b 20 31 34 35 2e 33 31 30 2f 31 30 30 68 7a 20 54 6f 6e 65
+.fi</pre> <pre>If  you  simply  fed  this  into decode_aprs, it would complain about the 
lower case in qA-something, added by the IGate, in the via path.  
We can take it out with something like this:</pre>
 <pre><b>cat findu-errors.txt | sed -e 's/,qA.*:/:/' | decode_aprs</b></pre> <pre>In the first case, we get,</pre>
 <pre>Address has lower case letters. &quot;n2cma&quot; must be all upper case.</pre> <pre>After changing the source address to upper case, there are other issues.  Identifying them is left as an exercise for the reader.</pre>
<pre>In the second example,</pre>
 <pre>Invalid character in latitude.  Found 'N' when expecting 0-9 for hundredths of minutes.</pre>
<pre>Invalid character in longitude.  Found '9' when expecting 0 or 1 for hundreds of degrees.
</pre> 
<pre>In the third example,</pre>
 <pre>Warning: Lower case letter in Maidenhead locator.  Specification requires upper case.</pre>
<pre>Digi2 Address, &quot; WIDE2-1&quot; contains character other than letter or digit in character position 1.
</pre>  <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>

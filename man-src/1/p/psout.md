---
title: "psout(1)"
name: "psout"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psout/"
description: "psout – Export PIB Prescalers"
---

<p>psout – Export PIB Prescalers</p>
 <h2>SYNOPSIS</h2>
<pre><code>psout [options] file [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Export the prescaler section of a PIB file as an amplitude map suitable for input to program <b>psin</b> or the Qualcomm Atheros Windows Device Manager. Prescalers are stored in the PIB in binary format but the amplitude map is in text format so that values may be changed using an ordinary text editor. Program <b>psin</b> can be used to import an amplitude map into the original or another PIB file.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros Parameter Information Block (<b>PIB</b>) file. This file is not modified. By convention, PIB files have a <b>.pib</b> extension but this program does not enforce that convention and does not make any assumption based on filename or extension but the program will reject invalid PIB files. Only one filename is permitted on the command line.  </dd>
</dl> <h2>FILES</h2>
<p>An amplitude map consists of 1155 frequency-amplitude pairs. Each pair consists of a decimal <b>index</b> and a hexadecimal <b>scaler</b>. The index represents a frequecy from 1.8 mhz through 30 mhz. The <b>scaler</b> represents the amplitude attenuation applied at that frequency. The frequency and attenuation are computed as follows.</p>

<p>	<b>frequency = 40.96 * (index + 74)</b></p>

<p>	<b>index = (frequency / 40.96) - 74</b></p>

<p>	<b>decibels = 20 * log10 (scaler / 256)</b></p>

<p>	<b>scaler = 256 * pow (decibels / 20)</b></p>
 <h2>EXAMPLES</h2>
<p>The following example prints the prescaler section of file <b>abc.pib</b> on stdout as an amplitude map. The output has been abbreviated here to save space. A single comment line identifies the prescaler source file. Output may be directed to a text file, edited using a text editor and read into the same or another PIB file with program <b>psin</b>.</p>

<p> <br/> # psout abc.pib <br/> # file: abc.pib <br/> 00000000 00000000 <br/> 00000001 00000000 <br/> 00000002 00000000 <br/> 00000003 00000000 <br/> ... <br/> 00000027 000000D0 <br/> 00000028 000000D0 <br/> 00000029 000000D1 <br/> 00000030 000000D1 <br/> ... <br/> 00000214 00000000 <br/> 00000215 00000000 <br/> 00000216 00000000 <br/> ... <br/> 00001155 00000000</p>

<p>The next example copies prescalers from file <b>abc.pib</b> to <b>def.pib</b> using a command line pipe.</p>

<p> <br/> # psout abc.pib | psin def.pib</p>
 <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>

<p>Tampering with prescaler settings may violate national or international electo-magnetic emission standards and lead to fines or penalties. Qualcomm Atheros shall not be held responsible for any consequences of modifications made to prescaler sets provided to their customers.</p>
 <h2>SEE ALSO</h2>
<p><b>psgraph</b>(<b>1</b>), <b>pskey</b>(<b>1</b>), <b>psin</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

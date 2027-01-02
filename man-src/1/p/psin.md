---
title: "psin(1)"
name: "psin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psin/"
description: "psin – Import PIB Prescalers"
---

<p>psin – Import PIB Prescalers</p>
 <h2>SYNOPSIS</h2>
<pre><code>psin [options] [&lt;stdin] file</code></pre><h2>SYNOPSIS</h2>
<p>Read an amplitude map from stdin and insert it into a nexisting PIB file, replacing the previous amplitude map. This program permits custom amplitude maps to be loaded into a PIB file. It can also pipe a map directly from one PIB file to another. Atheros can provide standard amplitude maps (<b>prescalers</b>) that conform to most national or international EMI regulations. Generally speaking, these maps should not be modified but there are execeptions.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>CAVEATS</h2>
<p>The Atheros Windows Device Manager determines the type of prescalers stored in the PIB by inspecting the <b>ToneMaskType</b> code which is also stored in the PIB but is not part of the prescaler set. If this program is used to store a new prescaler set in a PIB and the ToneMaskType code is not updated to reflect the change then the Windows Device Manager will continue to display the previous prescaler type. This will confuse Windows Device Manager users. Use program <b>setpib</b> to set the <b>ToneMaskType</b> code and program <b>pskey</b> to verify the true prescaler type.</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an Atheros Parameter Information Block (<b>PIB</b>) file. The original prescalers are replaced and the checksum is re-computed. By convention, PIB files have a <b>.pib</b> extension but this program does not enforce that convention and does not make any assumption based on filename or extension but the program will reject invalid PIB files. Only one file may be specified on the command line.  </dd>
</dl> <h2>FILES</h2>
<p>An amplitude map consists of 1155 frequency-amplitude pairs. Each pair consists of a decimal <b>index</b> and a hexadecimal <b>scaler</b> value. The index represents a frequecy from 1.8 mhz through 30 mhz. The <b>scaler</b> represents the amplitude attenuation applied at that frequency. The frequency and attenuation are computed as follows.</p>

<p> <br/> <b>frequency = (index + 74) / 40.96</b> <br/> <b>decibels = 20 * log10 (scaler / 256)</b></p>
 <h2>EXAMPLE</h2>
<p>The following example loads prescaler file <b>abc.psc</b> into PIB file <b>abc.pib</b>. The <b>ToneMaskType</b> code is not updated by this operation and should be updated separately to avoid confusing Windows Device Manager users. Program <b>setpib</b> is one means of updating this code.</p>

<p> <br/> # psin &lt; abc.psc abc.pib</p>
 <h2>DISCLAIMER</h2>
<p>PIB file structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify PIB file structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>

<p>Tampering with prescaler settings may violate national or international electo-magnetic emission standards and lead to fines or penalties. Qualcomm Atheros shall not be held responsible for any consequences of modifications made to prescaler sets provided to their customers.</p>
 <h2>SEE ALSO</h2>
<p><b>psgraph</b>(7), <b>pskey</b>(<b>1</b>), <b>psout</b>(<b>1</b>), <b>setpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Nathaniel Houghton</p>

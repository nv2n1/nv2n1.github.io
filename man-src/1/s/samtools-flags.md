---
title: "samtools-flags(1)"
name: "samtools-flags"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-flags/"
description: "samtools-flags – convert between textual and numeric flag representation."
---

<p>samtools-flags – convert between textual and numeric flag representation.</p> <h2>SYNOPSIS</h2>
<pre><code>samtools flags FLAGS...</code></pre><h2>DESCRIPTION</h2>
<p>Convert between textual and numeric flag representation.</p>
<p>Each <i>FLAGS</i> argument may be either an integer (in decimal, hexadecimal, or octal) representing a combination of the listed numeric flag values, or a comma-separated string <i>NAME</i><b>,</b>...<b>,</b><i>NAME</i> representing a combination of the flag names listed below.</p>
<p><b>FLAGS:</b></p>
<table> <tr> <td style="text-align: right;"><b>0x1</b></td> <td>PAIRED</td> <td>paired-end (or multiple-segment) sequencing technology</td> </tr> <tr> <td style="text-align: right;"><b>0x2</b></td> <td>PROPER_PAIR</td> <td>each segment properly aligned according to the aligner</td> </tr> <tr> <td style="text-align: right;"><b>0x4</b></td> <td>UNMAP</td> <td>segment unmapped</td> </tr> <tr> <td style="text-align: right;"><b>0x8</b></td> <td>MUNMAP</td> <td>next segment in the template unmapped</td> </tr> <tr> <td style="text-align: right;"><b>0x10</b></td> <td>REVERSE</td> <td>SEQ is reverse complemented</td> </tr> <tr> <td style="text-align: right;"><b>0x20</b></td> <td>MREVERSE</td> <td>SEQ of the next segment in the template is reverse complemented</td> </tr> <tr> <td style="text-align: right;"><b>0x40</b></td> <td>READ1</td> <td>the first segment in the template</td> </tr> <tr> <td style="text-align: right;"><b>0x80</b></td> <td>READ2</td> <td>the last segment in the template</td> </tr> <tr> <td style="text-align: right;"><b>0x100</b></td> <td>SECONDARY</td> <td>secondary alignment</td> </tr> <tr> <td style="text-align: right;"><b>0x200</b></td> <td>QCFAIL</td> <td>not passing quality controls</td> </tr> <tr> <td style="text-align: right;"><b>0x400</b></td> <td>DUP</td> <td>PCR or optical duplicate</td> </tr> <tr> <td style="text-align: right;"><b>0x800</b></td> <td>SUPPLEMENTARY</td> <td>supplementary alignment</td> </tr>
</table>
 <h2>AUTHOR</h2>
<p>Written by Petr Danacek from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>

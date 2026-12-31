---
title: "sam(5)"
name: "sam"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sam/"
description: "sam – Sequence Alignment/Map file format"
---

<p>sam – Sequence Alignment/Map file format</p> <h2>DESCRIPTION</h2>
<p>Sequence Alignment/Map (SAM) format is TAB-delimited. Apart from the header lines, which are started with the `@' symbol, each alignment line consists of:</p>
<table> <tr> <td style="text-align: right;">1 </td> <td><b>QNAME</b></td> <td>Query template/pair NAME</td> </tr> <tr> <td style="text-align: right;">2 </td> <td><b>FLAG</b></td> <td>bitwise FLAG</td> </tr> <tr> <td style="text-align: right;">3 </td> <td><b>RNAME</b></td> <td>Reference sequence NAME</td> </tr> <tr> <td style="text-align: right;">4 </td> <td><b>POS</b></td> <td>1-based leftmost POSition/coordinate of clipped sequence</td> </tr> <tr> <td style="text-align: right;">5 </td> <td><b>MAPQ</b></td> <td>MAPping Quality (Phred-scaled)</td> </tr> <tr> <td style="text-align: right;">6 </td> <td><b>CIGAR</b></td> <td>extended CIGAR string</td> </tr> <tr> <td style="text-align: right;">7 </td> <td><b>MRNM</b></td> <td>Mate Reference sequence NaMe (`=' if same as RNAME)</td> </tr> <tr> <td style="text-align: right;">8 </td> <td><b>MPOS</b></td> <td>1-based Mate POSition</td> </tr> <tr> <td style="text-align: right;">9 </td> <td><b>TLEN</b></td> <td>inferred Template LENgth (insert size)</td> </tr> <tr> <td style="text-align: right;">10 </td> <td><b>SEQ</b></td> <td>query SEQuence on the same strand as the reference</td> </tr> <tr> <td style="text-align: right;">11 </td> <td><b>QUAL</b></td> <td>query QUALity (ASCII-33 gives the Phred base quality)</td> </tr> <tr> <td style="text-align: right;">12+ </td> <td><b>OPT</b></td> <td>variable OPTional fields in the format TAG:VTYPE:VALUE</td> </tr>
</table>
<p>Each bit in the FLAG field is defined as:</p>
<table> <tr> <td>0x0001</td> <td style="text-align: center;"><b>p</b></td> <td>the read is paired in sequencing</td> </tr> <tr> <td>0x0002</td> <td style="text-align: center;"><b>P</b></td> <td>the read is mapped in a proper pair</td> </tr> <tr> <td>0x0004</td> <td style="text-align: center;"><b>u</b></td> <td>the query sequence itself is unmapped</td> </tr> <tr> <td>0x0008</td> <td style="text-align: center;"><b>U</b></td> <td>the mate is unmapped</td> </tr> <tr> <td>0x0010</td> <td style="text-align: center;"><b>r</b></td> <td>strand of the query (1 for reverse)</td> </tr> <tr> <td>0x0020</td> <td style="text-align: center;"><b>R</b></td> <td>strand of the mate</td> </tr> <tr> <td>0x0040</td> <td style="text-align: center;"><b>1</b></td> <td>the read is the first read in a pair</td> </tr> <tr> <td>0x0080</td> <td style="text-align: center;"><b>2</b></td> <td>the read is the second read in a pair</td> </tr> <tr> <td>0x0100</td> <td style="text-align: center;"><b>s</b></td> <td>the alignment is not primary</td> </tr> <tr> <td>0x0200</td> <td style="text-align: center;"><b>f</b></td> <td>the read fails platform/vendor quality checks</td> </tr> <tr> <td>0x0400</td> <td style="text-align: center;"><b>d</b></td> <td>the read is either a PCR or an optical duplicate</td> </tr> <tr> <td>0x0800</td> <td style="text-align: center;"><b>S</b></td> <td>the alignment is supplementary</td> </tr>
</table>
<p>where the second column gives the string representation of the FLAG field.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>https://github.com/samtools/hts-specs</dt> 
<dd>The full SAM/BAM file format specification</dd>
</dl>

---
title: "SWISS::CRC64(3)"
name: "swiss-crc64"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-crc64/"
description: "SWISS::CRC64"
---

<h2>CRC64 perl module documentation</h2> <h3>NAME</h3>
<p>CRC64 - Calculate the cyclic redundancy check.</p> <h3>SYNOPSIS</h3>
<pre>   use SWISS::CRC64;
   
   $crc = SWISS::CRC64::crc64(&quot;IHATEMATH&quot;);
   #returns the string &quot;E3DCADD69B01ADD1&quot;
   ($crc_low, $crc_high) = SWISS::CRC64::crc64(&quot;IHATEMATH&quot;);
   #returns two 32-bit unsigned integers, 3822890454 and 2600578513
</pre> <h3>DESCRIPTION</h3>
<p>SWISS-PROT + TREMBL use a 64-bit Cyclic Redundancy Check for the amino acid sequences.</p>
<p>The algorithm to compute the CRC is described in the ISO 3309 standard. The generator polynomial is x64 + x4 + x3 + x + 1. Reference: W. H. Press, S. A. Teukolsky, W. T. Vetterling, and B. P. Flannery, &quot;Numerical recipes in C&quot;, 2nd ed., Cambridge University Press. Pages 896ff.</p> <h3>Functions</h3>
<dl> 
<dt>crc64 string</dt> 
<dd>Calculate the CRC64 (cyclic redundancy checksum) for <b>string</b>. <p>In array context, returns two integers equal to the higher and lower 32 bits of the CRC64. In scalar context, returns a 16-character string containing the CRC64 in hexadecimal format.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Alexandre Gattiker, gattiker@isb-sib.ch</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Based on SPcrc, a C implementation by Christian Iseli, available at ftp://ftp.ebi.ac.uk/pub/software/swissprot/Swissknife/old/SPcrc.tar.gz</p>

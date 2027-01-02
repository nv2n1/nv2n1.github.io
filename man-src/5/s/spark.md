---
title: "spark(5)"
name: "spark"
section: "5"
letter: "s"
url: "/docs/linux/man/5-spark/"
description: "spark – Archive file format for RISC OS version of the PC archiver Arc"
---

<p>spark – Archive file format for RISC OS version of the PC archiver Arc</p> <h2>CONVENTIONS</h2>
<p>Strings are given in ASCII with C-style escapes. No terminating   is present if not explicitily included.</p>
<p>Words are 32 bit little-endian numbers.</p>
<p>Half words are 16 bit little-endian numbers.</p>
 <h2>FORMAT</h2>
<p>An archive file consists of a sequence of archive marker, archive header and file data, ie. marker1, header1, data1, marker2, header2, data2, etc. The archive marker is a single byte of value 0x1a (26). The archive finishes with an archive marker followed by a zero byte.</p>
<p><i>Header version number</i> <br/> This tells you how the file data is stored and how many bytes there are in the header. The header version numbers for the PC, are detailed below. An Archimedes header version number is identical to the corresponding PC number except it has bit 7 set.</p>
<pre>	1	Old style, no compression
	2	New style, no compression
	3	Compression of repeated characters only (RLE)
	4	As 3 plus Huffman Squeezing
	5	Lempel-Ziv packing of repeated strings (old style)
	6	Lempel-Ziv packing of repeated strings (new style)
	7	Lempel-Ziv Welch packing with improved hash function
	8	Dynamic Lempel-Ziv packing with adaptive reset
	9	PKARC style squashing
	127	Un*x compression</pre>
<p><i>Filename</i> <br/> 14 bytes of name, zero terminated.</p>
<p><i>Compressed length</i> <br/> Compressed data length, one word.</p>
<p><i>Date</i> <br/> One half-word, date.</p>
<pre>	year = (date &gt;&gt; 9) &amp; 0x7f;
	month = (date &gt;&gt; 5) &amp; 0x0f;
	day = date &amp; 0x1f;</pre>
<p><i>Time</i> <br/> One half-word, time.</p>
<pre>	hour = (time &gt;&gt; 11) &amp; 0x1f;
	minute = (time &gt;&gt; 5)  &amp; 0x3f;
	second = (time &amp; 0x1f) * 2;</pre>
<p>The time and date fields are always filled in. If the file has a load and exec address, these are the time and date when the file was added to the archive otherwise, they are derived from the Archimedes datestamp. In all extract operations on Archimedes format archives, the contents of the load and exec fields take precedence.</p>
<p><i>CRC</i> <br/> One half-word, Cyclic Redundancy Check.</p>
<p><i>Original file length</i> <br/> Original file length, one word, only present if header type greater than 1.</p>
<p><i>Load address</i> <br/> Load address of the file, one word, only present if bit-7 of the header version number is set.</p>
<p><i>Exec address</i> <br/> Exec address of the file, one word, only present if bit-7 of the header version number is set.</p>
<p><i>Attributes</i> <br/> Attributes of the file, one word, only present if bit-7 of the header version number is set.</p>
<p><i>Compressed data...</i> <br/> Directories are stored as non-compressed archives within archives, ie. their load address &amp; 0xffffff00=0xfffddc.</p>
 <h2>COMPATIBILITY</h2>
<p>PC and Archimedes formats may be mixed in one archive for use on the Archimedes.</p>
 <h2>SEE ALSO</h2>
<p>arcfs(5), nspark(1)</p>

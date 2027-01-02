---
title: "iceprog(1)"
name: "iceprog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iceprog/"
description: "iceprog – simple programming tool for FTDI-based Lattice iCE programmers"
---

<p><b>iceprog </b>- simple programming tool for FTDI-based Lattice iCE programmers <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>iceprog [options] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Notes for iCEstick (iCE40HX-1k devel board):</p>

<pre>  An unmodified iCEstick can only be programmed via the serial flash.
  Direct programming of the SRAM is not supported. For direct SRAM
  programming the flash chip and one zero ohm resistor must be desoldered
  and the FT2232H SI pin must be connected to the iCE SPI_SI pin, as shown
  in this picture: http://www.clifford.at/gallery/2014-elektronik/IMG_20141115_183838
</pre><p>Notes for the iCE40-HX8K Breakout Board:</p>
<pre>  Make sure that the jumper settings on the board match the selected
  mode (SRAM or FLASH). See the iCE40-HX8K user manual for details.
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-d</b> &lt;device-string&gt;</b></dt> 
<dd>use the specified USB device:</dd>
</dl> <dl> 
<dt><b>d:&lt;devicenode&gt;</b></dt> 
<dd>(e.g. d:002/005)</dd> 
<dt><b>i:&lt;vendor&gt;:&lt;product&gt;</b></dt> 
<dd>(e.g. i:0x0403:0x6010)</dd> 
<dt><b>i:&lt;vendor&gt;:&lt;product&gt;:&lt;index&gt;</b></dt> 
<dd>(e.g. i:0x0403:0x6010:0) s:&lt;vendor&gt;:&lt;product&gt;:&lt;serial-string&gt;</dd>
</dl> <dl> 
<dt><b><b>-I</b> [ABCD]</b></dt> 
<dd>connect to the specified interface on the FTDI chip</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>read entire flash (32Mb / 4MB) and write to file</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>read first 256 kB from flash and write to file</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>do not write flash, only verify (check)</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>bulk erase entire flash before writing</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>do not erase flash before writing</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>perform SRAM programming</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>just read the flash ID sequence</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose output</dd>
</dl>

 <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>

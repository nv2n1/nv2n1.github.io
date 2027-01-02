---
title: "fitsort(1)"
name: "fitsort"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fitsort/"
description: "fitsort – sort FITS header information from a list of files"
---

<p>fitsort – sort FITS header information from a list of files</p> <h2>SYNOPSIS</h2>
<pre><code>dfits &lt;FITS files...&gt; | fitsort &lt;FITS keywords...&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>fitsort</b> extract keyword values from a set of FITS headers and outputs it in an ASCII table format, which is compatible with most data processing software packages. It shall only be used in combination with the <b>dfits</b> utility.</p>
<p>The ASCII output is shown in columns. Columns are aligned with blank characters and also separated by tabulations. Blank alignment allows human readers to visualize the output in a pretty format, tabulations are there for spreadsheet compatibility. If you want to load out <b>fitsort</b> output into any spreadsheet, specify that fields shall be separated by tabulations and entries separated by linefeeds.</p>
<p>Examples : <br/> <b>dfits</b> *.fits | <b>fitsort</b> BITPIX NAXIS NAXIS1 NAXIS2</p>
<p>The output would look like: <br/> FILE BITPIX NAXIS NAXIS1 NAXIS2 <br/> file0001.fits 16 2 128 128 <br/> file0002.fits 32 2 512 512 <br/> ...</p>
<p>ESO specific features in the FITS header are also supported. To get values for 'HIERARCH ESO' keywords, just give the complete names within double quotes. e.g.</p>
<p><b>dfits</b> *.fits | <b>fitsort</b> &quot;HIERARCH ESO INS LENS&quot;</p>
<p>Another way of giving HIERARCH ESO keywords is to use the short FITS notation, the above example can be given as:</p>
<p><b>dfits</b> *.fits | <b>fitsort</b> INS.LENS</p>
<p>Example: to retrieve the DPR keywords from an ESO FITS header, you would use:</p>
<p><b>dfits</b> *.fits | <b>fitsort</b> To be completed... DPR.CATG DPR.TYPE DPR.TECH</p>
<p>This second way of requesting HIERARCH ESO keywords is not only shorter to type, it also avoids typing quotes or double-quotes on the command-line, making it easier to script with <b>fitsort.</b></p>
<p>Notice that the keywords you give on the command-line are case-insensitive. The above line is equivalent to:</p>
<p><b>dfits</b> *.fits | <b>fitsort</b> dpr.catg dpr.type dpr.tech</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Do not print out the first output line. This option is useful to get only the query results, without the top line (giving all column names). This makes it easy to script <b>fitsort</b> from programs like awk or perl.</dd>
</dl> <h2>FILES</h2>
<p>Input files to <b>dfits</b> shall all comply with FITS format. <b>fitsort</b> also supports HIERARCH ESO FITS format.</p> <h2>SEE ALSO</h2>
<p><b>dfits (1)</b></p>

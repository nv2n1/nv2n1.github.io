---

title: "wcsware(1)"
name: "wcsware"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wcsware/"
description: "wcsware – Extract FITS WCS keywords for an image"
---

<p>wcsware – Extract FITS WCS keywords for an image</p> <h2>SYNOPSIS</h2>
<pre><code>wcsware [&lt;option&gt;]... [&lt;fitsfile&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>wcsware extracts the WCS keywords for an image from the specified FITS file, constructs wcsprm structs for each coordinate representation found and performs a variety of operations using them. It features a &quot;lint&quot; capability as one of its more useful operations.</p>
<p>By default, all known extensions to the FITS WCS standard are allowed, including deprecated usage. However, in &quot;lint&quot; mode, strict conformance to the standard is enforced.</p>
<p>The FITS file may be specified according to the syntax understood by cfitsio, for example &quot;file.fits.gz+1&quot; refers to the first extension (the second HDU) of a gzip'd FITS file. Use &quot;-&quot; or omit the file name for input from stdin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>&lt;alt&gt;</dt> 
<dd>Specify an alternate coordinate representation (ignored if there is only one). Can also be specified as a 0-relative index in the range 0 to 26, where alternates are sequenced alphabetically following the primary representation.</dd> 
<dt><b>-b</b></dt> 
<dd>Use wcsbth() for primary image headers, normally wcspih() is used. (Implies <b>-i</b>.)</dd> 
<dt><b>-c</b></dt> 
<dd>Apply wcspcx() to the wcsprm struct to decompose CDi_ja into PCi_ja and CDELTia.</dd> 
<dt><b>-cp</b></dt> 
<dd>As for <b>-c</b>, and also unscramble axes.</dd> 
<dt><b>-C</b></dt> 
<dd>As for <b>-c</b>, decompose CDi_ja if present, otherwise recompose PCi_ja and CDELTia.</dd> 
<dt><b>-Cp</b></dt> 
<dd>As for <b>-C</b>, and also unscramble axes.</dd> 
<dt><b>-f</b></dt> 
<dd>Apply wcsfix() to the header.</dd> 
<dt><b>-h</b>&lt;hdu&gt;</dt> 
<dd>Move to HDU number (1-relative) which is expected to contain an image array. Overrides cfitsio extended filename syntax. Also useful for input from stdin.</dd> 
<dt><b>-i</b></dt> 
<dd>Allow image header WCS keywords in binary table headers.</dd> 
<dt><b>-l</b></dt> 
<dd>Validate (lint) the WCS keyrecords in the specified FITS header for conformance to the WCS standard. (Implies <b>-s</b>.)</dd> 
<dt><b>-m</b></dt> 
<dd>Apply wcstrim() to the wcsprm struct.</dd> 
<dt><b>-o</b></dt> 
<dd>Use wcshdo() to translate the wcsprm struct into a FITS header and print it.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the struct(s) using wcsprt() (default operation).</dd> 
<dt><b>-P</b></dt> 
<dd>Same as <b>-p</b> but don't print a default struct.</dd> 
<dt><b>-r</b></dt> 
<dd>Require strict adherence to the FITS WCS standard, though allowing the deprecated AIPS-convention keywords, CROTAn, EPOCH, and VELREF, and also some other deprecated usage. (Must follow <b>-l</b> if relaxed linting is required.)</dd> 
<dt><b>-s</b></dt> 
<dd>Require strict adherence to the FITS WCS standard, disallowing all deprecated features.</dd> 
<dt><b>-t</b></dt> 
<dd>Terse (with <b>-l</b>), report rejected WCS keyrecords only.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose (with <b>-l</b>), report recognised WCS keyrecords as well.</dd> 
<dt><b>-w</b></dt> 
<dd>Convert world coordinates, obtained from stdin, to pixel coordinates using wcss2p().</dd> 
<dt><b>-x</b></dt> 
<dd>Convert pixel coordinates, obtained from stdin, to world coordinates using wcsp2s().</dd> 
<dt><b>-z</b></dt> 
<dd>Print the size of the wcsprm struct, including allocated memory.</dd>
</dl>

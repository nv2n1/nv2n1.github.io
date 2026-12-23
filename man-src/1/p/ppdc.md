---

title: "ppdc(1)"
name: "ppdc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppdc/"
description: "ppdc – cups ppd compiler (deprecated)"
---

<p>ppdc – cups ppd compiler (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>ppdc [ -D name[=value] ] [
    -I include-directory ] [ -c message-catalog ] [
    -d output-directory ] [ -l language(s) ] [
    -m ] [ -t ] [ -v ] [ -z ] [ --cr ] [
    --crlf ] [ --lf ] source-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ppdc</b> compiles PPDC source files into one or more PPD files. <b>This program is deprecated and will be removed in a future release of CUPS.</b></p> <h2>OPTIONS</h2>
<p><b>ppdc</b> supports the following options:</p>
<dl> 
<dt><b>-D </b><i>name</i>[<b>=</b><i>value</i>]</dt> 
<dd>Sets the named variable for use in the source file. It is equivalent to using the <i>#define</i> directive in the source file.</dd> 
<dt><b>-I </b><i>include-directory</i></dt> 
<dd>Specifies an alternate include directory. Multiple <i>-I</i> options can be supplied to add additional directories.</dd> 
<dt><b>-c </b><i>message-catalog</i></dt> 
<dd>Specifies a single message catalog file in GNU gettext (filename.po) or Apple strings (filename.strings) format to be used for localization.</dd> 
<dt><b>-d </b><i>output-directory</i></dt> 
<dd>Specifies the output directory for PPD files. The default output directory is &quot;ppd&quot;.</dd> 
<dt><b>-l </b><i>language(s)</i></dt> 
<dd>Specifies one or more languages to use when localizing the PPD file(s). The default language is &quot;en&quot; (English). Separate multiple languages with commas, for example &quot;de_DE,en_UK,es_ES,es_MX,es_US,fr_CA,fr_FR,it_IT&quot; will create PPD files with German, UK English, Spanish (Spain, Mexico, and US), French (France and Canada), and Italian languages in each file.</dd> 
<dt><b>-m</b></dt> 
<dd>Specifies that the output filename should be based on the ModelName value instead of FileName or PCFileName.</dd> 
<dt><b>-t</b></dt> 
<dd>Specifies that PPD files should be tested instead of generated.</dd> 
<dt><b>-v</b></dt> 
<dd>Specifies verbose output, basically a running status of which files are being loaded or written. <b>-z</b> Generates compressed PPD files (filename.ppd.gz). The default is to generate uncompressed PPD files.</dd> 
<dt><b>--cr</b></dt> 
 
<dt><b>--crlf</b></dt> 
 
<dt><b>--lf</b></dt> 
<dd>Specifies the line ending to use - carriage return, carriage return and line feed, or line feed alone. The default is to use the line feed character alone.</dd>
</dl> <h2>NOTES</h2>
<p>PPD files are deprecated and will no longer be supported in a future feature release of CUPS. Printers that do not support IPP can be supported using applications such as <b><a href="/docs/linux/man/1-ippeveprinter/">ippeveprinter</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ppdhtml/">ppdhtml</a></b>(1), <b><a href="/docs/linux/man/1-ppdi/">ppdi</a></b>(1), <b><a href="/docs/linux/man/1-ppdmerge/">ppdmerge</a></b>(1), <b><a href="/docs/linux/man/1-ppdpo/">ppdpo</a></b>(1), <b><a href="/docs/linux/man/5-ppdcfile/">ppdcfile</a></b>(5), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

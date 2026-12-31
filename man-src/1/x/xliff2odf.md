---

title: "xliff2odf(1)"
name: "xliff2odf"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xliff2odf/"
description: "xliff2odf – Convert XLIFF translation files to OpenDocument (ODF) files."
---

<p>xliff2odf – Convert XLIFF translation files to OpenDocument (ODF) files.</p> <h2>SYNOPSIS</h2>
<pre><code>xliff2odf [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/odf2xliff.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h/--help</dt> 
<dd>show this help message and exit</dd> 
<dt>--manpage</dt> 
<dd>output a manpage based on the help</dd> 
<dt>--progress</dt> 
<dd>show progress as: dots, none, bar, names, verbose</dd> 
<dt>--errorlevel</dt> 
<dd>show errorlevel as: none, message, exception, traceback</dd> 
<dt>-i/--input</dt> 
<dd>read from INPUT in xlf format</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in odc, odf, odg, odi, odm, odp, ods, odt, otc, otf, otg, oth, oti, otp, ots, ott formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in odc, odf, odg, odi, odm, odp, ods, odt, otc, otf, otg, oth, oti, otp, ots, ott formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd>
</dl>

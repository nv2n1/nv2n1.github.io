---

title: "po2moz(1)"
name: "po2moz"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2moz/"
description: "po2moz – Convert Gettext PO localization files to Mozilla .dtd and .properties files."
---

<p>po2moz – Convert Gettext PO localization files to Mozilla .dtd and .properties files.</p> <h2>SYNOPSIS</h2>
<pre><code>po2moz [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [-l|--locale LOCALE] [--threshold PERCENT] [--fuzzy] [--nofuzzy] [--removeuntranslated]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/moz2po.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in *, dtd.po, dtd.pot, inc.po, inc.pot, ini.po, ini.pot, it.po, it.pot, js, lang.po, lang.pot, manifest, properties.po, properties.pot, rdf formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in *, dtd, inc, ini, it, js, lang, manifest, properties, rdf formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in *, dtd, inc, ini, it, js, lang, manifest, properties, rdf formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>-l/--locale</dt> 
<dd>set output locale (required as this sets the directory names)</dd> 
<dt>--threshold</dt> 
<dd>only convert files where the translation completion is above PERCENT</dd> 
<dt>--fuzzy</dt> 
<dd>use translations marked fuzzy</dd> 
<dt>--nofuzzy</dt> 
<dd>don't use translations marked fuzzy (default)</dd> 
<dt>--removeuntranslated</dt> 
<dd>remove untranslated strings from output</dd>
</dl>

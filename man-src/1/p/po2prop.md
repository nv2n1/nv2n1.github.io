---

title: "po2prop(1)"
name: "po2prop"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2prop/"
description: "po2prop – Convert Gettext PO localization files to Java/Mozilla .properties files."
---

<p> po2prop &#8211; Convert Gettext PO localization files to Java/Mozilla .properties files.</p>
<h2>SYNOPSIS</h2>
<p> <code>po2prop </code>[--version] [-h|&#8211;help] [--manpage] [--progress <i>PROGRESS</i>] [--errorlevel <i>ERRORLEVEL</i>] [-i|&#8211;input] <i>INPUT</i> [-x|&#8211;exclude <i>EXCLUDE</i>] [-o|&#8211;output] <i>OUTPUT</i> [-t|&#8211;template <i>TEMPLATE</i>] [-S|&#8211;timestamp] [--personality <i>TYPE</i>] [--encoding <i>ENCODING</i>] [--removeuntranslated] [--threshold <i>PERCENT</i>] [--fuzzy] [--nofuzzy]</p>
<h2>DESCRIPTION</h2>
<p> See: <a rel="nofollow" href="http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/prop2po.html">http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/prop2po.html</a> for examples and usage instructions.</p>
<h2>OPTIONS</h2>
<dl>
<dt>--version</dt>
<dd> show program&#8217;s version number and exit</dd>
<dt>-h/&#8211;help</dt>
<dd> show this help message and exit</dd>
<dt>--manpage</dt>
<dd> output a manpage based on the help</dd>
<dt>--progress</dt>
<dd> show progress as: dots, none, bar, names, verbose</dd>
<dt>--errorlevel</dt>
<dd> show errorlevel as: none, message, exception, traceback</dd>
<dt>-i/&#8211;input</dt>
<dd> read from INPUT in po, pot formats</dd>
<dt>-x/&#8211;exclude</dt>
<dd> exclude names matching EXCLUDE from input paths</dd>
<dt>-o/&#8211;output</dt>
<dd> write to OUTPUT in properties, lang, strings formats</dd>
<dt>-t/&#8211;template</dt>
<dd> read from TEMPLATE in properties, lang, strings formats</dd>
<dt>-S/&#8211;timestamp</dt>
<dd> skip conversion if the output file has newer timestamp</dd>
<dt>--personality</dt>
<dd> override the input file format: flex, java, mozilla, java-utf8, skype, gaia, strings (for .properties files, default: java)</dd>
<dt>--encoding</dt>
<dd> override the encoding set by the personality</dd>
<dt>--removeuntranslated</dt>
<dd> remove key value from output if it is untranslated</dd>
<dt>--threshold</dt>
<dd> only convert files where the translation completion is above PERCENT</dd>
<dt>--fuzzy</dt>
<dd> use translations marked fuzzy</dd>
<dt>--nofuzzy</dt>
<dd> don&#8217;t use translations marked fuzzy (default) </dd>
</dl>

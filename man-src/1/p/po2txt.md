---

title: "po2txt(1)"
name: "po2txt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po2txt/"
description: "po2txt – Convert Gettext PO localization files to plain text (.txt) files."
---

<p> po2txt &#8211; Convert Gettext PO localization files to plain text (.txt) files.</p>
<h2>SYNOPSIS</h2>
<p> <code>po2txt </code>[--version] [-h|&#8211;help] [--manpage] [--progress <i>PROGRESS</i>] [--errorlevel <i>ERRORLEVEL</i>] [-i|&#8211;input] <i>INPUT</i> [-x|&#8211;exclude <i>EXCLUDE</i>] [-o|&#8211;output] <i>OUTPUT</i> [-t|&#8211;template <i>TEMPLATE</i>] [-S|&#8211;timestamp] [--encoding] [-w|&#8211;wrap <i>WRAP</i>] [--threshold <i>PERCENT</i>] [--fuzzy] [--nofuzzy]</p>
<h2>DESCRIPTION</h2>
<p> See: <a rel="nofollow" href="http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/txt2po.html">http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/txt2po.html</a> for examples and usage instructions.</p>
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
<dd> read from INPUT in xlf, po, pot formats</dd>
<dt>-x/&#8211;exclude</dt>
<dd> exclude names matching EXCLUDE from input paths</dd>
<dt>-o/&#8211;output</dt>
<dd> write to OUTPUT in txt format</dd>
<dt>-t/&#8211;template</dt>
<dd> read from TEMPLATE in txt format</dd>
<dt>-S/&#8211;timestamp</dt>
<dd> skip conversion if the output file has newer timestamp</dd>
<dt>--encoding</dt>
<dd> The encoding of the template file (default: UTF-8)</dd>
<dt>-w/&#8211;wrap</dt>
<dd> set number of columns to wrap text at</dd>
<dt>--threshold</dt>
<dd> only convert files where the translation completion is above PERCENT</dd>
<dt>--fuzzy</dt>
<dd> use translations marked fuzzy</dd>
<dt>--nofuzzy</dt>
<dd> don&#8217;t use translations marked fuzzy (default) </dd>
</dl>

---

title: "pretranslate(1)"
name: "pretranslate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pretranslate/"
description: "pretranslate – Fill localization files with suggested translations based on translation memory and existing translations."
---

<p> pretranslate &#8211; Fill localization files with suggested translations based on translation memory and existing translations.</p>
<h2>SYNOPSIS</h2>
<p> <code>pretranslate </code>[--version] [-h|&#8211;help] [--manpage] [--progress <i>PROGRESS</i>] [--errorlevel <i>ERRORLEVEL</i>] [-i|&#8211;input] <i>INPUT</i> [-x|&#8211;exclude <i>EXCLUDE</i>] [-o|&#8211;output] <i>OUTPUT</i> [-t|&#8211;template <i>TEMPLATE</i>] [-S|&#8211;timestamp] [--tm] [-s|&#8211;similarity] [--nofuzzymatching]</p>
<h2>DESCRIPTION</h2>
<p> See: <a rel="nofollow" href="http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pretranslate.html">http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pretranslate.html</a> for examples and usage instructions.</p>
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
<dd> read from INPUT in po, pot, xlf, pot formats</dd>
<dt>-x/&#8211;exclude</dt>
<dd> exclude names matching EXCLUDE from input paths</dd>
<dt>-o/&#8211;output</dt>
<dd> write to OUTPUT in po, pot, xlf formats</dd>
<dt>-t/&#8211;template</dt>
<dd> read from TEMPLATE in po, pot, xlf formats</dd>
<dt>-S/&#8211;timestamp</dt>
<dd> skip conversion if the output file has newer timestamp</dd>
<dt>--tm</dt>
<dd> The file to use as translation memory when fuzzy matching</dd>
<dt>-s/&#8211;similarity</dt>
<dd> The minimum similarity for inclusion (default: 75%)</dd>
<dt>--nofuzzymatching</dt>
<dd> Disable fuzzy matching </dd>
</dl>

---

title: "pretranslate(1)"
name: "pretranslate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pretranslate/"
description: "pretranslate – Fill localization files with suggested translations based on translation memory and existing translations."
---

<p>pretranslate – Fill localization files with suggested translations based on translation memory and existing translations.</p> <h2>SYNOPSIS</h2>
<pre><code>pretranslate [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-t|--template TEMPLATE] [-S|--timestamp] [--tm] [-s|--similarity] [--nofuzzymatching]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/pretranslate.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot, pot, xlf, xliff formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot, xlf, xliff formats</dd> 
<dt>-t/--template</dt> 
<dd>read from TEMPLATE in po, pot, xlf, xliff formats</dd> 
<dt>-S/--timestamp</dt> 
<dd>skip conversion if the output file has newer timestamp</dd> 
<dt>--tm</dt> 
<dd>The file to use as translation memory when fuzzy matching</dd> 
<dt>-s/--similarity</dt> 
<dd>The minimum similarity for inclusion (default: 75%)</dd> 
<dt>--nofuzzymatching</dt> 
<dd>Disable fuzzy matching</dd>
</dl>

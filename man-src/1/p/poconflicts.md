---

title: "poconflicts(1)"
name: "poconflicts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poconflicts/"
description: "poconflicts – Conflict finder for Gettext PO localization files."
---

<p>poconflicts – Conflict finder for Gettext PO localization files.</p> <h2>SYNOPSIS</h2>
<pre><code>poconflicts [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-x|--exclude EXCLUDE] [-i|--input] INPUT [-o|--output] OUTPUT [-I|--ignore-case] [-v|--invert] [--accelerator ACCELERATORS]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/poconflicts.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-i/--input</dt> 
<dd>read from INPUT (directory or file(s)) in po format</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT (directory) in po format</dd> 
<dt>-I/--ignore-case</dt> 
<dd>ignore case distinctions</dd> 
<dt>-v/--invert</dt> 
<dd>invert the conflicts thus extracting conflicting destination words</dd> 
<dt>--accelerator</dt> 
<dd>ignores the given accelerator characters when matching</dd>
</dl>

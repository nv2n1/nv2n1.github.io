---

title: "poterminology(1)"
name: "poterminology"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poterminology/"
description: "poterminology – Create a terminology file by reading a set of .po or .pot files to produce a pootle-terminology.pot."
---

<p>poterminology – Create a terminology file by reading a set of .po or .pot files to produce a pootle-terminology.pot.</p> <h2>SYNOPSIS</h2>
<pre><code>poterminology [--version] [-h|--help] [--manpage] [--progress PROGRESS] [--errorlevel ERRORLEVEL] [-i|--input] INPUT [-x|--exclude EXCLUDE] [-o|--output] OUTPUT [-u|--update UPDATEFILE] [-S|--stopword-list STOPFILE] [-F|--fold-titlecase] [-C|--preserve-case] [-I|--ignore-case] [--accelerator ACCELERATORS] [-t|--term-words LENGTH] [--nonstop-needed MIN] [--inputs-needed MIN] [--fullmsg-needed MIN] [--substr-needed MIN] [--locs-needed MIN] [--sort ORDER] [--source-language LANG] [-v|--invert]</code></pre><h2>DESCRIPTION</h2>
<p>See: http://docs.translatehouse.org/projects/translate-toolkit/en/latest/commands/poterminology.html for examples and usage instructions.</p> <h2>OPTIONS</h2>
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
<dd>read from INPUT in po, pot formats</dd> 
<dt>-x/--exclude</dt> 
<dd>exclude names matching EXCLUDE from input paths</dd> 
<dt>-o/--output</dt> 
<dd>write to OUTPUT in po, pot formats</dd> 
<dt>-u/--update</dt> 
<dd>update terminology in UPDATEFILE</dd> 
<dt>-S/--stopword-list</dt> 
<dd>read stopword (term exclusion) list from STOPFILE (default /usr/lib/python3/dist-packages/translate/share/stoplist-en)</dd> 
<dt>-F/--fold-titlecase</dt> 
<dd>fold &quot;Title Case&quot; to lowercase (default)</dd> 
<dt>-C/--preserve-case</dt> 
<dd>preserve all uppercase/lowercase</dd> 
<dt>-I/--ignore-case</dt> 
<dd>make all terms lowercase</dd> 
<dt>--accelerator</dt> 
<dd>ignore the given accelerator characters when matching</dd> 
<dt>-t/--term-words</dt> 
<dd>generate terms of up to LENGTH words (default 3)</dd> 
<dt>--nonstop-needed</dt> 
<dd>omit terms with less than MIN nonstop words (default 1)</dd> 
<dt>--inputs-needed</dt> 
<dd>omit terms appearing in less than MIN input files (default 2, or 1 if only one input file)</dd> 
<dt>--fullmsg-needed</dt> 
<dd>omit full message terms appearing in less than MIN different messages (default 1)</dd> 
<dt>--substr-needed</dt> 
<dd>omit substring-only terms appearing in less than MIN different messages (default 2)</dd> 
<dt>--locs-needed</dt> 
<dd>omit terms appearing in less than MIN different original source files (default 2)</dd> 
<dt>--sort</dt> 
<dd>output sort order(s): frequency, dictionary, length (may repeat option, default is all in above order)</dd> 
<dt>--source-language</dt> 
<dd>the source language code (default 'en')</dd> 
<dt>-v/--invert</dt> 
<dd>invert the source and target languages for terminology</dd>
</dl>

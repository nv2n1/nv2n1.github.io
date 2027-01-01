---
title: "cllualatex(1)"
name: "cllualatex"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cllualatex/"
description: "cluttex – a tool for processing TeX files"
---

<p><code>cluttex</code> – a tool for processing TeX files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cluttex</code></td> <td><code>-e</code> <var>ENGINE</var> [options] [<code>--</code>] <var>FILE.tex</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Process TeX files without cluttering your working directory.</p>
<p>The following options are accepted:</p>
<dl> 
<dt><code>-e</code>, <code>--engine</code>=<var>ENGINE</var></dt> 
<dd>Specify which TeX engine to use. <var>ENGINE</var> is one of the following: pdflatex, pdftex, lualatex, luatex, luajittex, xelatex, xetex, latex, etex, tex, platex, eptex, ptex, uplatex, euptex, uptex,</dd> 
<dt><code>--engine-executable</code>=<var>COMMAND+OPTIONs</var></dt> 
<dd>The actual TeX command to use. [default: <var>ENGINE</var>]</dd> 
<dt><code>-o</code>, <code>--output</code>=<var>FILE</var></dt> 
<dd>The name of output file. [default: <var>JOBNAME</var>.pdf or <var>JOBNAME</var>.dvi]</dd> 
<dt><code>--fresh</code></dt> 
<dd>Clean intermediate files before running TeX. Cannot be used with --output-directory.</dd> 
<dt><code>--max-iterations</code>=<var>N</var></dt> 
<dd>Maximum number of running TeX to resolve cross-references. [default: 4]</dd> 
<dt><code>--start-with-draft</code></dt> 
<dd>Start with draft mode.</dd> 
<dt><code>--change-directory</code>, <code>--no-change-directory</code></dt> 
<dd>Change directory before running TeX. [default: no]</dd> 
<dt><code>--watch</code>[=<var>ENGINE</var>]</dt> 
<dd>Watch input files for change. Requires fswatch or inotifywait to be installed. <var>ENGINE</var> is one of ‘fswatch’, ‘inotifywait’ or ‘auto’. [default: auto]</dd> 
<dt><code>--tex-option</code>=<var>OPTION</var></dt> 
<dd>Pass <var>OPTION</var> to TeX as a single option.</dd> 
<dt><code>--tex-options</code>=<var>OPTIONs</var></dt> 
<dd>Pass <var>OPTIONs</var> to TeX as multiple options.</dd> 
<dt><code>--dvipdfmx-option</code>=<var>OPTION</var>, <code>--dvipdfmx-options</code>=<var>OPTIONs</var></dt> 
<dd>Same for dvipdfmx.</dd> 
<dt><code>--makeindex</code>=<var>COMMAND+OPTIONs</var></dt> 
<dd>Command to generate index, such as ‘makeindex’ or ‘mendex’.</dd> 
<dt><code>--bibtex</code>=<var>COMMAND+OPTIONs</var></dt> 
<dd>Command for BibTeX, such as ‘bibtex’ or ‘pbibtex’.</dd> 
<dt><code>--biber</code>[=<var>COMMAND+OPTIONs</var>]</dt> 
<dd>Command for Biber.</dd> 
<dt><code>--makeglossaries</code>[=<var>COMMAND+OPTIONs</var>]</dt> 
<dd>Command for makeglossaries.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print this message and exit.</dd> 
<dt><code>-v</code>, <code>--version</code></dt> 
<dd>Print version information and exit.</dd> 
<dt><code>-V</code>, <code>--verbose</code></dt> 
<dd>Be more verbose.</dd> 
<dt><code>--color</code>[=<var>WHEN</var>]</dt> 
<dd>Make ClutTeX's message more colorful. <var>WHEN</var> is one of ‘always’, ‘auto’, or ‘never’. [default: ‘auto’ if Fl -color is omitted, ‘always’ if <var>WHEN</var> is omitted]</dd> 
<dt><code>--includeonly</code>=<var>NAMEs</var></dt> 
<dd>Insert ‘\includeonly{<var>NAMEs</var>}’.</dd> 
<dt><code>--make-depends</code>=<var>FILE</var></dt> 
<dd>Write dependencies as a Makefile rule.</dd> 
<dt><code>--print-output-directory</code></dt> 
<dd>Print the output directory and exit.</dd> 
<dt><code>--package-support</code>=<var>PKG1</var>[,<var>PKG2</var>,...]</dt> 
<dd>Enable special support for some shell-escaping packages. Currently supported: minted, epstopdf.</dd> 
<dt><code>--check-driver</code>=<var>DRIVER</var></dt> 
<dd>Check that the correct driver file is loaded. <var>DRIVER</var> is one of ‘dvipdfmx’, ‘dvips’, ‘dvisvgm’.</dd> 
<dt><code>--source-date-epoch</code>=<var>TIME</var></dt> 
<dd>Set ‘SOURCE_DATE_EPOCH’ variable to <var>TIME</var>. <var>TIME</var> can be ‘now’ to auto-detect.</dd> 
<dt><code>--config-file</code>=<var>FILE</var></dt> 
<dd>Use the specified config file.</dd> 
<dt><code>--shell-escape</code>, <code>--no-shell-escape</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--shell-restricted</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>--synctex</code>=<var>NUMBER</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--fmt</code>=<var>FMTNAME</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--file-line-error</code>, <code>--no-file-line-error</code></dt> 
<dd>[default: yes]</dd> 
<dt><code>--halt-on-error</code>, <code>--no-halt-on-error</code></dt> 
<dd>[default: yes]</dd> 
<dt><code>--interaction</code>=<var>STRING</var></dt> 
<dd>[default: nonstopmode]</dd> 
<dt><code>--jobname</code>=<var>STRING</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>--output-directory</code>=<var>DIR</var></dt> 
<dd>[default: somewhere in the temporary directory]</dd> 
<dt><code>--output-format</code>=<var>FORMAT</var></dt> 
<dd><var>FORMAT</var> is ‘pdf’ or ‘dvi’. [default: pdf]</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>cluttex</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>

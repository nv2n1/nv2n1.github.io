---
title: "aspcud(1)"
name: "aspcud"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aspcud/"
description: "aspcud – solve dependencies between packages"
---

<p>aspcud – solve dependencies between packages</p>
 <h2>SYNOPSIS</h2>
<pre><code>aspcud [OPTION]... [INPUT-FILE] [OUTPUT-FILE] [CRITERION]</code></pre><h2>DESCRIPTION</h2>
<p><b>aspcud</b> solves package installation/removal/upgrade problems expressed in the CUDF format. It is intended to be called by package installers, but may also be used independently.</p>
<p>If the tool is not able to find a solution, then it writes &quot;FAIL&quot; to the output file.</p>
 <h2>ARGUMENTS</h2>
<p>The following command-line arguments are accepted:</p>
<dl> 
<dt><i>INPUT-FILE</i></dt> 
<dd>is the pathname of the file containing the problem specification in CUDF format (both the universe and the request). If absent, the specification is read from stdin.</dd> 
<dt><i>OUTPUT-FILE</i></dt> 
<dd>is the pathname of the file into which the solution will be written in CUDF output format. If the file does not exist it will be created, if it does already exist it will be overwritten without warning. If absent, output is written to stdout.</dd> 
<dt><i>CRITERION</i></dt> 
<dd>selects the optimization criterion. To get a list of supported criteria, see the <b>-c</b> option of <i>cudf2lp</i>(1). If absent, the paranoid criterion is used. Note that the criterion can be passed via option <b>--criterion</b> as well.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>aspcud</b> supports the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help text, and default configurations and paths</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version and license information</dd> 
<dt><b>-c</b>, <b>--criterion</b> <i>CRIT</i></dt> 
<dd>set the optimization criterion</dd> 
<dt><b>-s</b>, <b>--solver-option</b> <i>OPT</i></dt> 
<dd>append clasp option OPT (can be given multiple times); if at least one clasp option is given, then default search options are not used</dd> 
<dt><b>-g</b>, <b>--grounder-option</b> <i>OPT</i></dt> 
<dd>append gringo option OPT (can be given multiple times)</dd> 
<dt><b>-e</b>, <b>--encoding</b> <i>ENC</i></dt> 
<dd>append encoding ENC (can be given multiple times); if at least one encoding is given, then the default encoding is not used</dd> 
<dt><b>-p</b>, <b>--preprocessor-option</b> <i>OPT</i></dt> 
<dd>append cudf2lp option OPT (can be given multiple times)</dd> 
<dt><b>-S</b>, <b>--solver</b> <i>SOL</i></dt> 
<dd>path to solver (clasp)</dd> 
<dt><b>-G</b>, <b>--grounder</b> <i>GRD</i></dt> 
<dd>path to grounder (gringo)</dd> 
<dt><b>-P</b>, <b>--preprocessor</b> <i>PRE</i></dt> 
<dd>path to cudf preprocessor (cudf2lp)</dd> 
<dt><b>-V</b>, <b>--verbosity</b> <i>N</i></dt> 
<dd>set the verbosity level</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>do not cleanup temporary files  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>aspcud</b> uses temporary files. These are put into the folder indicated by the environment variable TMPDIR or, if not set, by the POSIX constant P_tmpdir.</p>
 <h2>AUTHOR</h2>
<p><b>aspcud</b> has been written by Roland Kaminski and Martin Gebser.</p>
 <h2>SEE ALSO</h2>
<p><i>cudf2lp</i>(1), <i>gringo</i>(1), <i>clasp</i>(1), and &lt;http://www.mancoosi.org/cudf/&gt; for the specification of the CUDF format.</p>

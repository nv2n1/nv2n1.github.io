---

title: "chklref(1)"
name: "chklref"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chklref/"
description: "chklref – manual page for chklref 3.1.2"
---

<p>chklref – manual page for chklref 3.1.2</p> <h2>SYNOPSIS</h2>
<pre><code>chklref [options] texfile</code></pre><h2>DESCRIPTION</h2>
<p>Check unused labels and bibitems in a LaTeX file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--tex</b> &lt;compiler&gt;, <b>-t</b></dt> 
<dd>Specify the TeX compiler to be used. Default is `pdflatex`.</dd> 
<dt><b>--tex-options</b></dt> 
<dd>List of options to pass to the TeX compiler. It should be a quoted string of white space delimited options. Note that we always add `-interaction nonstopmode` on top of these options.</dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Run in debug mode. Do not clean the generated `.chk` file.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Run in quiet mode. Do not print the output of the TeX compiler.</dd> 
<dt><b>--parse-only</b></dt> 
<dd>Do not run the LaTeX compiler but use the already existing `.chk` file. When this option is passed, the following other options are meaningless: `--tex`, `--tex-options`, `--quiet`, `--debug`.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Print the version of this script.</dd> 
<dt><b>--help</b>,h</dt> 
<dd>Print this help.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jerome Lelong &lt;jerome.lelong@gmail.com&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/jlelong/chklref. `chklref` is known not to work with `cleveref`. If you would like to contribute to `chklref`, feel free to open a PR on https://github.com/jlelong/chklref.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2019 Jerome Lelong &lt;jerome.lelong@gmail.com&gt;. This program comes with ABSOLUTELY NO WARRANTY. <br/> This is free software, and you are welcome to redistribute it under GPLv3.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>chklref</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>chklref</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info chklref</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

---

title: "po4a-normalize(1)"
name: "po4a-normalize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po4a-normalize/"
description: "po4a-normalize – normalize a documentation file by parsing it in po4a, and writing it back"
---

<p>po4a-normalize – normalize a documentation file by parsing it in po4a, and writing it back</p> <h2>SYNOPSIS</h2>
<pre><code>po4a-normalize -f fmt master.doc</code></pre><h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>The <b>po4a-normalize</b> script is a debugging tool used to make sure that po4a don't change the document when it's not supposed to. Only use it if you're developing a new module, or if you doubt the sanity of the tools.</p>
<p>The generated document will be written to <i>po4a-normalize.output</i> while the generated POT file will be written to <i>po4a-normalize.po</i> by default, but you can use the <b>--localized</b> and <b>--pot</b> options to change that.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--option</b></dt> 
<dd>Extra option(s) to pass to the format plugin. See the documentation of each plugin for more information about the valid options and their meanings. For example, you could pass '-o tablecells' to the AsciiDoc parser, while the text parser would accept '-o tabs=split'.</dd> 
<dt><b>-w</b>, <b>--width</b></dt> 
<dd>Column at which we should wrap the resulting file if the format supports it (default: 76). If the provided value is 0 or negative, then the resulting file will not be wraped at all. This is useful with some formats that could break when rewraped.</dd> 
<dt><b>-b</b>, <b>--blank</b></dt> 
<dd>Create a blank translated document. The generated translated document will be generated assuming all messages are translated by a space or new line. <p>This is useful to check what parts of the document cannot be translated.</p> <p>Both <b>--blank</b> and <b>--capitalize</b> can't be specified at the same time.</p> </dd> 
<dt><b>-C</b>, <b>--capitalize</b></dt> 
<dd>Create a translated document and corresponding po-file with original strings translated as their capitalized versions. <p>This is useful to check what parts of the document cannot be translated and generate test data for po4a.</p> <p>Both <b>--blank</b> and <b>--capitalize</b> can't be specified at the same time.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a short help message.</dd> 
<dt><b>--help-format</b></dt> 
<dd>List the documentation formats understood by po4a.</dd> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd>Format of the documentation you want to handle. Use the <b>--help-format</b> option to see the list of available formats.</dd> 
<dt><b>-M</b>, <b>--master-charset</b></dt> 
<dd>Charset of the file containing the document to translate.</dd> 
<dt><b>-l</b>, <b>--localized</b></dt> 
<dd>Name of the normalized file to produce (<i>po4a-normalize.output</i> by default).</dd> 
<dt><b>-p</b>, <b>--pot</b></dt> 
<dd>Pot file to produce (<i>po4a-normalize.po</i> by default).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version of the script and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-po4a-gettextize/">po4a-gettextize</a></b>(1), <b><a href="/docs/linux/man/1-po4a-translate/">po4a-translate</a></b>(1), <b><a href="/docs/linux/man/1-po4a-updatepo/">po4a-updatepo</a></b>(1), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002-2023 by SPI, inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>

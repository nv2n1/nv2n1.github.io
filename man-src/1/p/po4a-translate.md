---

title: "po4a-translate(1)"
name: "po4a-translate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po4a-translate/"
description: "po4a-translate – convert a PO file back to documentation format"
---

<p>po4a-translate – convert a PO file back to documentation format</p> <h2>SYNOPSIS</h2>
<p>po4a-translate -f fmt -m master.doc -p XX.po -l XX.doc</p><pre><code>(XX.doc is the output, all others are inputs)</code></pre><h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>The <b>po4a-translate</b> script is in charge of converting the translation (which was done in a PO file) back into the documentation format. The provided PO file should be the translation of the POT file which was produced by <b><a href="/docs/linux/man/1-po4a-gettextize/">po4a-gettextize</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd>Format of the documentation you want to handle. Use the <b>--help-format</b> option to see the list of available formats.</dd> 
<dt><b>-a</b>, <b>--addendum</b></dt> 
<dd>Add a file to the resulting file (to put translator's name or a section &quot;About this translation&quot;, for example). The first line of the file to insert should be a PO4A header indicating where it should be added (see section <b>HOWTO add extra text to translations</b> in <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)).</dd> 
<dt><b>-A</b>, <b>--addendum-charset</b></dt> 
<dd>Charset of the addenda. Note that all the addenda should be in the same charset.</dd> 
<dt><b>-m</b>, <b>--master</b></dt> 
<dd>File containing the master document to translate.</dd> 
<dt><b>-M</b>, <b>--master-charset</b></dt> 
<dd>Charset of the file containing the document to translate.</dd> 
<dt><b>-l</b>, <b>--localized</b></dt> 
<dd>File where the localized (translated) document should be written.</dd> 
<dt><b>-L</b>, <b>--localized-charset</b></dt> 
<dd>Charset of the file containing the localized document.</dd> 
<dt><b>-p</b>, <b>--po</b></dt> 
<dd>File from which the message catalog should be read.</dd> 
<dt><b>-o</b>, <b>--option</b></dt> 
<dd>Extra option(s) to pass to the format plugin. See the documentation of each plugin for more information about the valid options and their meanings. For example, you could pass '-o tablecells' to the AsciiDoc parser, while the text parser would accept '-o tabs=split'.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Minimal threshold for translation percentage to keep (i.e. write) the resulting file (default: 80). I.e. by default, files have to be translated at least at 80% to get written.</dd> 
<dt><b>-w</b>, <b>--width</b></dt> 
<dd>Column at which we should wrap the resulting file if the format supports it (default: 76). If the provided value is 0 or negative, then the resulting file will not be wraped at all. This is useful with some formats that could break when rewraped.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a short help message.</dd> 
<dt><b>--help-format</b></dt> 
<dd>List the documentation formats understood by po4a.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display the version of the script and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the verbosity of the program.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Output some debugging information.</dd>
</dl> <h2>Adding content (beside translations) to generated files</h2>
<p>To add some extra content to the generated document beside what you translated (like the name of the translator, or an &quot;About this translation&quot; section), you should use the <b>--addendum</b> option.</p>
<p>The first line of the addendum must be a header indicating where to put it in the document (it can be before or after a given part of the document). The rest of the file will be added verbatim to the resulting file without further processing.</p>
<p>Note that if po4a-translate fails to add one of the given files, it discards the whole translation (because the missing file could be the one indicating the author, what would prevent the users to contact him to report bugs in the translation).</p>
<p>The header has a pretty rigid syntax. For more information on how to use this feature and how it works, please refer to the <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7) man page.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-po4a-gettextize/">po4a-gettextize</a></b>(1), <b><a href="/docs/linux/man/1-po4a-normalize/">po4a-normalize</a></b>(1), <b><a href="/docs/linux/man/1-po4a-updatepo/">po4a-updatepo</a></b>(1), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002-2023 by SPI, inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>

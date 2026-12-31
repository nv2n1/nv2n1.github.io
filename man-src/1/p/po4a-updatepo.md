---

title: "po4a-updatepo(1)"
name: "po4a-updatepo"
section: "1"
letter: "p"
url: "/docs/linux/man/1-po4a-updatepo/"
description: "po4a-updatepo – update the translation (in PO format) of documentation"
---

<p>po4a-updatepo – update the translation (in PO format) of documentation</p> <h2>SYNOPSIS</h2>
<p>po4a-updatepo -f fmt (-m master.doc)+ (-p XX.po)+</p><pre><code>(XX.po are the outputs, all others are inputs)</code></pre><h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>The <b>po4a-updatepo</b> script is in charge of updating PO files to make them reflect the changes made to the original documentation file. For that, it converts the documentation file to a POT file, and call <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1) on this new POT and on the provided PO files.</p>
<p>It is possible to give more than one PO file (if you want to update several languages at once), and several documentation files (if you want to store the translations of several documents in the same PO file).</p>
<p>If the master document has non-ASCII characters, this script will convert the PO files to UTF-8 (if they weren't already), for a transparent handling of non-standard characters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd>Format of the documentation you want to handle. Use the <b>--help-format</b> option to see the list of available formats.</dd> 
<dt><b>-m</b>, <b>--master</b></dt> 
<dd>File(s) containing the master document to translate.</dd> 
<dt><b>-M</b>, <b>--master-charset</b></dt> 
<dd>Charset of the files containing the document to translate. Note that all files must have the same charset.</dd> 
<dt><b>-p</b>, <b>--po</b></dt> 
<dd>PO file(s) to update. If these files do not exist, they are created by <b>po4a-updatepo</b>.</dd> 
<dt><b>-o</b>, <b>--option</b></dt> 
<dd>Extra option(s) to pass to the format plugin. See the documentation of each plugin for more information about the valid options and their meanings. For example, you could pass '-o tablecells' to the AsciiDoc parser, while the text parser would accept '-o tabs=split'.</dd> 
<dt><b>--no-previous</b></dt> 
<dd>This option removes <b>--previous</b> from the options passed to <b>msgmerge</b>. This helps supporting old versions of <b>gettext</b> (before v0.16).</dd> 
<dt><b>--previous</b></dt> 
<dd>This option adds <b>--previous</b> to the options passed to <b>msgmerge</b>. It requires <b>gettext</b> 0.16 or later, and is activated by default.</dd> 
<dt><b>--msgmerge-opt</b> <i>options</i></dt> 
<dd>Extra options for <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1).</dd> 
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
<dt><b>--porefs</b> <i>type</i>[,<b>wrap</b>|<b>nowrap</b>]</dt> 
<dd>Specify the reference format. Argument <i>type</i> can be one of <b>never</b> to not produce any reference, <b>file</b> to only specify the file without the line number, <b>counter</b> to replace line number by an increasing counter, and <b>full</b> to include complete references (default: full). <p>Argument can be followed by a comma and either <b>wrap</b> or <b>nowrap</b> keyword. References are written by default on a single line. The <b>wrap</b> option wraps references on several lines, to mimic <b>gettext</b> tools (<b>xgettext</b> and <b>msgmerge</b>). This option will become the default in a future release, because it is more sensible. The <b>nowrap</b> option is available so that users who want to keep the old behavior can do so.</p> </dd> 
<dt><b>--wrap-po</b> <b>no</b>|<b>newlines</b>|<i>number</i> (default: 76)</dt> 
<dd>Specify how the po file should be wrapped. This gives the choice between either files that are nicely wrapped but could lead to git conflicts, or files that are easier to handle automatically, but harder to read for humans. <p>Historically, the gettext suite has reformatted the po files at the 77th column for cosmetics. This option specifies the behavior of po4a. If set to a numerical value, po4a will wrap the po file after this column and after newlines in the content. If set to <b>newlines</b>, po4a will only split the msgid and msgstr after newlines in the content. If set to <b>no</b>, po4a will not wrap the po file at all. The wrapping of the reference comments is controlled by the <b>--porefs</b> option.</p> <p>Note that this option has no impact on how the msgid and msgstr are wrapped, i.e. on how newlines are added to the content of these strings.</p> </dd> 
<dt><b>--msgid-bugs-address</b> <i>email@address</i></dt> 
<dd>Set the report address for msgid bugs. By default, the created POT files have no Report-Msgid-Bugs-To fields.</dd> 
<dt><b>--copyright-holder</b> <i>string</i></dt> 
<dd>Set the copyright holder in the POT header. The default value is &quot;Free Software Foundation, Inc.&quot;</dd> 
<dt><b>--package-name</b> <i>string</i></dt> 
<dd>Set the package name for the POT header. The default is &quot;PACKAGE&quot;.</dd> 
<dt><b>--package-version</b> <i>string</i></dt> 
<dd>Set the package version for the POT header. The default is &quot;VERSION&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-po4a-gettextize/">po4a-gettextize</a></b>(1), <b><a href="/docs/linux/man/1-po4a-normalize/">po4a-normalize</a></b>(1), <b><a href="/docs/linux/man/1-po4a-translate/">po4a-translate</a></b>(1), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002-2023 by SPI, inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>

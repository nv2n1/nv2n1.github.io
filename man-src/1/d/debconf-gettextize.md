---

title: "debconf-gettextize(1)"
name: "debconf-gettextize"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debconf-gettextize/"
description: "debconf-gettextize – extract translations of debconf templates into PO files"
---

<p>debconf-gettextize – extract translations of debconf templates into PO files</p> <h2>SYNOPSIS</h2>
<pre><code>debconf-gettextize [-v] [-h] [--podir=DIR] [--choices] [--merge] master [master ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>/var/lib/dpkg/info/*.templates</i> files read by debconf contain English text and translations in the same file. But in source packages, translations are managed in separate files to help translators. In the initial implementation, a master <i>templates</i> file contained only English text, and <i>templates.xx</i> files contained both original and translated strings for the language <i>xx</i>. The <b>debconf-mergetemplate</b> program was merging master and translated templates files.</p>
<p>The new implementation with &quot;po-debconf&quot; is based on &quot;gettext&quot;. Maintainers mark translatable fields by prepending them with an underscore, English strings are automatically extracted into a POT file, translators work on normal PO files, and <b>po2debconf</b> generates a merged templates file with the same structure.</p>
<p>The <b>debconf-gettextize</b> program was initially designed to help migrating to the new implementation.</p>
<ul> <li>It reads a list of master files and their associated translations, and generates <i>po/*.po</i> files for each language containing translated strings.</li> <li>Each input file receives an &quot;.old&quot; suffix, and a new master file overwrites the old one; it is identical to the previous master file except that an underscore is prepended to translatable fields. Developers can then choose which fields translators have to work on and which ones are skipped because their values are not locale-dependent.</li> <li>A <i>po/POTFILES.in</i> file is also created, it contains the list of <i>templates</i> files <b>debconf-updatepo</b> has to process.</li>
</ul>
<p>Typically the <b>debconf-gettextize</b> program must be run only once when transforming from the first implementation to the &quot;po-debconf&quot; format, but it can also be used afterwards to transform a &quot;_Choices&quot; field into &quot;__Choices&quot; (or vice-versa) without losing translations, when using the &quot;--merge&quot; flag (alongside with &quot;--choices&quot; or not). The desired template containing the &quot;_Choices&quot; or &quot;__Choices&quot; fields to modify has to be copied into a temporary template file, which is passed to <b>debconf-gettextize</b> as an argument. Then the following steps are performed:</p>
<dl> 
<dt>1.</dt> 
<dd><b>po2debconf</b> is run on this template file to generate a translated templates file.</dd> 
<dt>2.</dt> 
<dd>This translated templates file is processed as described above and PO files are generated.</dd> 
<dt>3.</dt> 
<dd>Newly created PO files are merged with existing ones.</dd>
</dl>
<p>When PO files are merged, &quot;_Choices&quot; fields have to be replaced by &quot;__Choices&quot; (or vice-versa) in the original templates file before running <b>debconf-updatepo</b>, otherwise new translations will be fuzzy.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a usage summary for the program and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Process in verbose mode.</dd> 
<dt><b>--podir=</b><b><i>DIR</i></b></dt> 
<dd>Set directory for PO files. Default is to search for PO files in the <i>po</i> subdirectory below the location of the first master file.</dd> 
<dt><b>--choices</b></dt> 
<dd>By default, <b>debconf-gettextize</b> replaces &quot;Choices&quot; fields by &quot;_Choices&quot;. With this flag, &quot;__Choices&quot; fields are written instead.</dd> 
<dt><b>--merge</b></dt> 
<dd>When this flag is set, the strings are merged with existing PO files. The templates files and <i>po/POTFILES.in</i> are not modified.</dd>
</dl> <h2>CAVEATS</h2>
<p>The &quot;Default&quot; field is special when template type is &quot;Select&quot; or &quot;Multiselect&quot;, because a value has to be chosen amongst the <b>English</b> list of choices, even for localized values. Normally this field must not be changed, but in rare circumstances localized values are meaningful (e.g. to choose the default language of an application). In order to let translators know that this localized &quot;Default&quot; field is special, you must by convention call it &quot;_DefaultChoice&quot; instead of &quot;_Default&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-debconf-updatepo/">debconf-updatepo</a></b>(1), <b><a href="/docs/linux/man/1-po2debconf/">po2debconf</a></b>(1), <b><a href="/docs/linux/man/7-debconf-devel/">debconf-devel</a></b>(7), <b><a href="/docs/linux/man/7-po-debconf/">po-debconf</a></b>(7).</p> <h2>AUTHORS</h2>
<pre>  Denis Barbier &lt;barbier@linuxfr.org&gt;
  Martin Quinson &lt;martin.quinson@ens-lyon.fr&gt;
</pre>

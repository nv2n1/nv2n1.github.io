---
title: "Locale::Po4a::Po(3)"
name: "locale-po4a-po"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-po/"
description: "Locale::Po4a::Po – PO file manipulation module"
---

<p>Locale::Po4a::Po – PO file manipulation module</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::Po4a::Po;
    my $pofile=Locale::Po4a::Po-&gt;new();
    # Read PO file
    $pofile-&gt;read('file.po');
    # Add an entry
    $pofile-&gt;push('msgid' =&gt; 'Hello', 'msgstr' =&gt; 'bonjour',
                  'flags' =&gt; "wrap", 'reference'=&gt;'file.c:46');
    # Extract a translation
    $pofile-&gt;gettext("Hello"); # returns 'bonjour'
    # Write back to a file
    $pofile-&gt;write('otherfile.po');</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Po4a::Po is a module that allows you to manipulate message catalogs. You can load and write from/to a file (which extension is often <i>po</i>), you can build new entries on the fly or request for the translation of a string.</p>
<p>For a more complete description of message catalogs in the PO format and their use, please refer to the info documentation of the gettext program (node &quot;`PO Files&quot;').</p>
<p>This module is part of the po4a project, which objective is to use PO files (designed at origin to ease the translation of program messages) to translate everything, including documentation (man page, info manual), package description, debconf templates, and everything which may benefit from this.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<dl> 
<dt><b>--porefs</b> <i>type</i></dt> 
<dd>Specify the reference format. Argument <i>type</i> can be one of <b>never</b> to not produce any reference, <b>file</b> to only specify the file without the line number, <b>counter</b> to replace line number by an increasing counter, and <b>full</b> to include complete references (default: full).</dd> 
<dt><b>--wrap-po</b> <b>no</b>|<b>newlines</b>|<i>number</i> (default: 76)</dt> 
<dd>Specify how the po file should be wrapped. This gives the choice between either files that are nicely wrapped but could lead to git conflicts, or files that are easier to handle automatically, but harder to read for humans. <p>Historically, the gettext suite has reformatted the po files at the 77th column for cosmetics. This option specifies the behavior of po4a. If set to a numerical value, po4a will wrap the po file after this column and after newlines in the content. If set to <b>newlines</b>, po4a will only split the msgid and msgstr after newlines in the content. If set to <b>no</b>, po4a will not wrap the po file at all. The reference comments are always wrapped by the gettext tools that we use internally.</p> <p>Note that this option has no impact on how the msgid and msgstr are wrapped, i.e. on how newlines are added to the content of these strings.</p> </dd> 
<dt><b>--msgid-bugs-address</b> <i>email@address</i></dt> 
<dd>Set the report address for msgid bugs. By default, the created POT files have no Report-Msgid-Bugs-To fields.</dd> 
<dt><b>--copyright-holder</b> <i>string</i></dt> 
<dd>Set the copyright holder in the POT header. The default value is &quot;Free Software Foundation, Inc.&quot;</dd> 
<dt><b>--package-name</b> <i>string</i></dt> 
<dd>Set the package name for the POT header. The default is &quot;PACKAGE&quot;.</dd> 
<dt><b>--package-version</b> <i>string</i></dt> 
<dd>Set the package version for the POT header. The default is &quot;VERSION&quot;.</dd>
</dl> <h2>Functions concerning entire message catalogs</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>Creates a new message catalog. If an argument is provided, it's the name of a PO file we should load.</dd> 
<dt>read($)</dt> 
<dd>Reads a PO file (which name is given as argument). Previously existing entries in self are not removed, the new ones are added to the end of the catalog.</dd> 
<dt>write($)</dt> 
<dd>Writes the current catalog to the given file.</dd> 
<dt>write_if_needed($$)</dt> 
<dd>Like write, but if the PO or POT file already exists, the object will be written in a temporary file which will be compared with the existing file to check if the update is needed (this avoids to change a POT just to update a line reference or the POT-Creation-Date field).</dd> 
<dt>filter($)</dt> 
<dd>This function extracts a catalog from an existing one. Only the entries having a reference in the given file will be placed in the resulting catalog. <p>This function parses its argument, converts it to a Perl function definition, evals this definition and filters the fields for which this function returns true.</p> <p>I love Perl sometimes ;)</p> </dd>
</dl> <h2>Functions to use a message catalog for translations</h2>
<dl> 
<dt>gettext($%)</dt> 
<dd>Request the translation of the string given as argument in the current catalog. The function returns the original (untranslated) string if the string was not found. <p>After the string to translate, you can pass a hash of extra arguments. Here are the valid entries:</p> </dd>
</dl> <dl> 
<dt><b>wrap</b></dt> 
<dd>boolean indicating whether we can consider that whitespaces in string are not important. If yes, the function canonizes the string before looking for a translation, and wraps the result.</dd> 
<dt><b>wrapcol</b></dt> 
<dd>the column at which we should wrap (default: 76).</dd>
</dl> 
<dl> 
<dt><b>stats_get()</b></dt> 
<dd>Returns statistics about the hit ratio of gettext since the last time that <b>stats_clear()</b> was called. Please note that it's not the same statistics than the one printed by msgfmt --statistic. Here, it's statistics about recent usage of the PO file, while msgfmt reports the status of the file. Example of use:  <pre>    [some use of the PO file to translate stuff]
    ($percent,$hit,$queries) = $pofile-&gt;stats_get();
    print &quot;So far, we found translations for $percent\%  ($hit of $queries) of strings.\n&quot;;
    </pre> </dd> 
<dt><b>stats_clear()</b></dt> 
<dd>Clears the statistics about gettext hits.</dd>
</dl> <h2>Functions to build a message catalog</h2>
<dl> 
<dt>push(%)</dt> 
<dd>Push a new entry at the end of the current catalog. The arguments should form a hash table. The valid keys are:</dd>
</dl> <dl> 
<dt><b>msgid</b></dt> 
<dd>the string in original language.</dd> 
<dt><b>msgstr</b></dt> 
<dd>the translation.</dd> 
<dt><b>reference</b></dt> 
<dd>an indication of where this string was found. Example: file.c:46 (meaning in 'file.c' at line 46). It can be a space-separated list in case of multiple occurrences.</dd> 
<dt><b>comment</b></dt> 
<dd>a comment added here manually (by the translators). The format here is free.</dd> 
<dt><b>automatic</b></dt> 
<dd>a comment which was automatically added by the string extraction program. See the <b>--add-comments</b> option of the <b>xgettext</b> program for more information.</dd> 
<dt><b>flags</b></dt> 
<dd>space-separated list of all defined flags for this entry. <p>Valid flags are: <b>c-text</b>, <b>python-text</b>, <b>lisp-text</b>, <b>elisp-text</b>, <b>librep-text</b>, <b>smalltalk-text</b>, <b>java-text</b>, <b>awk-text</b>, <b>object-pascal-text</b>, <b>ycp-text</b>, <b>tcl-text</b>, <b>wrap</b>, <b>no-wrap</b> and <b>fuzzy</b>.</p> <p>See the gettext documentation for their meaning.</p> </dd> 
<dt><b>type</b></dt> 
<dd>this is mostly an internal argument: it is used while gettextizing documents. The idea here is to parse both the original and the translation into a PO object, and merge them, using one's msgid as msgid and the other's msgid as msgstr. To make sure that things get ok, each msgid in PO objects are given a type, based on their structure (like &quot;chapt&quot;, &quot;sect1&quot;, &quot;p&quot; and so on in DocBook). If the types of strings are not the same, that means that both files do not share the same structure, and the process reports an error. <p>This information is written as automatic comment in the PO file since this gives to translators some context about the strings to translate.</p> </dd> 
<dt><b>wrap</b></dt> 
<dd>boolean indicating whether whitespaces can be mangled in cosmetic reformattings. If true, the string is canonized before use. <p>This information is written to the PO file using the <b>wrap</b> or <b>no-wrap</b> flag.</p> </dd> 
<dt><b>wrapcol</b></dt> 
<dd>ignored; the key is kept for backward computability.</dd>
</dl>  <h2>Miscellaneous functions</h2>
<dl> 
<dt><b>count_entries()</b></dt> 
<dd>Returns the number of entries in the catalog (without the header).</dd> 
<dt><b>count_entries_doc()</b></dt> 
<dd>Returns the number of entries in document. If a string appears multiple times in the document, it will be counted multiple times.</dd> 
<dt>msgid($)</dt> 
<dd>Returns the msgid of the given number.</dd> 
<dt>msgid_doc($)</dt> 
<dd>Returns the msgid with the given position in the document.</dd> 
<dt>type_doc($)</dt> 
<dd>Returns the type of the msgid with the given position in the document. This is probably only useful to gettextization, and it's stored separately from {$msgid}{'type'} because the later location may be overwritten by another type when the $msgid is duplicated in the master document.</dd> 
<dt><b>get_charset()</b></dt> 
<dd>Returns the character set specified in the PO header. If it hasn't been set, it will return &quot;UTF-8&quot;.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Martin Quinson (mquinson#debian.org)
</pre>

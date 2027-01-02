---
title: "Text::BibTeX::File(3)"
name: "text-bibtex-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bibtex-file/"
description: "Text::BibTeX::File – interface to whole BibTeX files"
---

<p>Text::BibTeX::File – interface to whole BibTeX files</p> <h2>SYNOPSIS</h2>
<pre><code>   use Text::BibTeX::File;
   $bib = Text::BibTeX::File-&gt;new("foo.bib") or die "foo.bib: $!\n";
   # or:
   $bib =  Text::BibTeX::File-&gt;new;
   $bib-&gt;open("foo.bib", {binmode =&gt; 'utf-8', normalization =&gt; 'NFC'}) || die "foo.bib: $!\n";
   $bib-&gt;set_structure ($structure_name,
                        $option1 =&gt; $value1, ...);
   $at_eof = $bib-&gt;eof;
   $bib-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::BibTeX::File&quot; provides an object-oriented interface to BibTeX files. Its most obvious purpose is to keep track of a filename and filehandle together for use by the &quot;Text::BibTeX::Entry&quot; module (which is much more interesting). In addition, it allows you to specify certain options which are applicable to a whole database (file), rather than having to specify them for each entry in the file. Currently, you can specify the <i>database structure</i> and some <i>structure options</i>. These concepts are fully documented in Text::BibTeX::Structure.</p> <h2>METHODS</h2> <h3>Object creation, file operations</h3>
<dl> 
<dt>new ([FILENAME], [OPTS])</dt> 
<dd>Creates a new &quot;Text::BibTeX::File&quot; object. If FILENAME is supplied, passes it to the &quot;open&quot; method (along with OPTS). If the &quot;open&quot; fails, &quot;new&quot; fails and returns false; if the &quot;open&quot; succeeds (or if FILENAME isn't supplied), &quot;new&quot; returns the new object reference.</dd> 
<dt>open (FILENAME [OPTS])</dt> 
<dd>Opens the file specified by FILENAME. OPTS is an hashref that can have the following values:</dd>
</dl> <dl> 
<dt>MODE</dt> 
<dd>mode as specified by IO::File</dd> 
<dt>PERMS</dt> 
<dd>permissions as specified by IO::File. Can only be used in conjunction with &quot;MODE&quot;</dd> 
<dt>BINMODE</dt> 
<dd>By default, Text::BibTeX uses bytes directly. Thus, you need to encode strings accordingly with the encoding of the files you are reading. You can also select UTF-8. In this case, Text::BibTeX will return UTF-8 strings in NFC mode. Note that at the moment files with BOM are not supported. <p>Valid values are 'raw/bytes' or 'utf-8'.</p> </dd> 
<dt>NORMALIZATION</dt> 
<dd>By default, Text::BibTeX outputs UTF-8 in NFC form. You can change this by passing the name of a different form. <p>Valid values are those forms supported by the Unicode::Normalize module ('NFD', 'NFDK' etc.)</p> </dd> 
<dt>RESET_MACROS</dt> 
<dd>By default, Text::BibTeX accumulates macros. This means that when you open a second file, macros defined by the first are still available. This may result on warnings of macros being redefined. <p>This option can be used to force Text::BibTeX to clean up all macros definitions (except for the month macros).</p> </dd>
</dl> 
<dl> 
<dt>close ()</dt> 
<dd>Closes the filehandle associated with the object. If there is no such filehandle (i.e., &quot;open&quot; was never called on the object), does nothing.</dd> 
<dt>eof ()</dt> 
<dd>Returns the end-of-file state of the filehandle associated with the object: a true value means we are at the end of the file.</dd>
</dl> <h3>Object properties</h3>
<dl> 
<dt>set_structure (STRUCTURE [, OPTION =&gt; VALUE, ...])</dt> 
<dd>Sets the database structure for a BibTeX file. At the simplest level, this means that entries from the file are expected to conform to certain field requirements as specified by the <i>structure module</i>. It also gives you full access to the methods of the particular <i>structured</i> <i>entry class</i> for this structure, allowing you to perform operations specific to this kind of database. See &quot;CLASS INTERACTIONS&quot; in Text::BibTeX::Structure for all the consequences of setting the database structure for a &quot;Text::BibTeX::File&quot; object.</dd> 
<dt>structure ()</dt> 
<dd>Returns the name of the database structure associated with the object (as set by &quot;set_structure&quot;).</dd> 
<dt>preserve_values ([PRESERVE])</dt> 
<dd>Sets the &quot;preserve values&quot; flag, to control all future parsing of entries from this file. If PRESERVE isn't supplied, returns the current state of the flag. See Text::BibTeX::Value for details on parsing in &quot;value preservation&quot; mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::BibTeX, Text::BibTeX::Entry, Text::BibTeX::Structure</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2000 by Gregory P. Ward. All rights reserved. This file is part of the Text::BibTeX library. This library is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>

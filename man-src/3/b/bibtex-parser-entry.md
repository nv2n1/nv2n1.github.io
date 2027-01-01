---
title: "BibTeX::Parser::Entry(3)"
name: "bibtex-parser-entry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bibtex-parser-entry/"
description: "BibTeX::Parser::Entry – Contains a single entry of a BibTeX document."
---

<p>BibTeX::Parser::Entry – Contains a single entry of a BibTeX document.</p> <h2>SYNOPSIS</h2>
<p>This class is a wrapper for a single BibTeX entry. It is usually created by BibTeX::Parser.</p><pre><code>    use BibTeX::Parser::Entry;
    my $entry = BibTeX::Parser::Entry-&gt;new($type, $key, $parse_ok, \%fields);
    
    if ($entry-&gt;parse_ok) {
            my $type    = $entry-&gt;type;
            my $key     = $enty-&gt;key;
            print $entry-&gt;field("title");
            my @authors = $entry-&gt;author;
            my @editors = $entry-&gt;editor;
            ...
            print $entry-&gt;to_string;
    }</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>Create new entry.</p> <h3>parse_ok</h3>
<p>If the entry was correctly parsed, this method returns a true value, false otherwise.</p> <h3>error</h3>
<p>Return the error message, if the entry could not be parsed or undef otherwise.</p> <h3>type</h3>
<p>Get or set the type of the entry, eg. 'ARTICLE' or 'BOOK'. Return value is always uppercase.</p> <h3>key</h3>
<p>Get or set the reference key of the entry.</p> <h3>field($name [, $value])</h3>
<p>Get or set the contents of a field. The first parameter is the name of the field, the second (optional) value is the new value.</p> <h3>cleaned_field($name)</h3>
<p>Retrieve the contents of a field in a format that is cleaned of TeX markup.</p> <h3>cleaned_author</h3>
<p>Get an array of BibTeX::Parser::Author objects for the authors of this entry. Each name has been cleaned of accents and braces.</p> <h3>cleaned_editor</h3>
<p>Get an array of BibTeX::Parser::Author objects for the editors of this entry. Each name has been cleaned of accents and braces.</p> <h3>author([@authors])</h3>
<p>Get or set the authors. Returns an array of BibTeX::Author objects. The parameters can either be BibTeX::Author objects or strings.</p>
<p>Note: You can also change the authors with $entry-&gt;field('author', $authors_string)</p> <h3>editor([@editors])</h3>
<p>Get or set the editors. Returns an array of BibTeX::Author objects. The parameters can either be BibTeX::Author objects or strings.</p>
<p>Note: You can also change the authors with $entry-&gt;field('editor', $editors_string)</p> <h3>fieldlist ()</h3>
<p>Returns a list of all the fields used in this entry.</p> <h3>has($fieldname)</h3>
<p>Returns a true value if this entry has a value for $fieldname.</p> <h3>pre ()</h3>
<p>Return the text in BibTeX file before the entry</p> <h3>raw_bibtex ()</h3>
<p>Return raw BibTeX entry (if available).</p> <h3>to_string ([options])</h3>
<p>Returns a text of the BibTeX entry in BibTeX format. Options are a hash.</p>
<p>The return string is the entry reformated with lines indented by 4 spaces and the @entrytype uppercased. Example:</p>

<pre>    @BOOK{Knuth:TAOCP1,
        author = {Knuth, Donald E.},
        publisher = {Addison-Wesley},
        title = {The Art of Computer Programming},
        year = {1968},
        url = {https://www-cs-faculty.stanford.edu/~knuth/taocp.html},
    }
</pre>
<dl> 
<dt>&quot;canonize_names&quot;</dt> 
<dd>If true (the default), authors' and editors' names are translated into canonical bibtex form. The command &quot;$entry-&gt;to_string(canonize_names=&gt;0)&quot; overrides this behavior.</dd> 
<dt>&quot;field_capitalization&quot;</dt> 
<dd>Capitalization of the field names. Can take values 'Uppercase', 'Lowercase' (the default) or 'Titlecase'</dd> 
<dt>&quot;print_pre&quot;</dt> 
<dd>False by default. If true, the text in the Bib file before the entry is printed. Note that at present we assume the text before the entry NEVER has the @ symbol inside</dd> 
<dt>&quot;type_capitalization&quot;</dt> 
<dd>Capitalization of the type names. Can take values 'Uppercase' (the default), 'Lowercase' or 'Titlecase'</dd>
</dl> <h2>VERSION</h2>
<p>version 1.95</p> <h2>AUTHOR</h2>
<p>Gerhard Gossen &lt;gerhard.gossen@googlemail.com&gt; and Boris Veytsman &lt;boris@varphi.com&gt; and Karl Berry &lt;karl@freefriends.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2026 Gerhard Gossen, Boris Veytsman, Karl Berry</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

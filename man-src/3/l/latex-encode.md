---
title: "LaTeX::Encode(3)"
name: "latex-encode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-encode/"
description: "LaTeX::Encode – encode characters for LaTeX formatting"
---

<p>LaTeX::Encode – encode characters for LaTeX formatting</p> <h2>SYNOPSIS</h2>
<pre><code>  use LaTeX::Encode ':all', add =&gt; { '@' =&gt; 'AT' }, remove =&gt; [ '$' ];
  $latex_string  = latex_encode($text, %options);
  %old_encodings = add_latex_encodings( chr(0x2002) =&gt; '\\hspace{.6em}' );
  %old_encodings = remove_latex_encodings( '&lt;', '&gt;' );
  reset_latex_encodings(1);</code></pre><h2>VERSION</h2>
<p>This manual page describes version 0.091.5 of the &quot;LaTeX::Encode&quot; module.</p> <h2>DESCRIPTION</h2>
<p>This module provides a function to encode text that is to be formatted with LaTeX. It encodes characters that are special to LaTeX or that are represented in LaTeX by LaTeX text-mode commands.</p>
<p>The special characters are: &quot;\&quot; (command character), &quot;{&quot; (open group), &quot;}&quot; (end group), &quot;&amp;&quot; (table column separator), &quot;#&quot; (parameter specifier), &quot;%&quot; (comment character), &quot;_&quot; (subscript), &quot;^&quot; (superscript), &quot;~&quot; (non-breakable space), &quot;$&quot; (mathematics mode).</p>
<p>Note that some of the LaTeX commands for characters are defined in the LaTeX &quot;textcomp&quot; package. If your text includes such characters, you will need to include the following lines in the preamble to your LaTeX document.</p>

<pre>    \usepackage[T1]{fontenc}
    \usepackage{textcomp}
</pre>
<p>The function is useful for encoding data that is interpolated into LaTeX document templates, say with &quot;Template::Plugin::Latex&quot; (shameless plug!).</p> <h2>WARNING ABOUT UTF-8 DATA</h2>
<p>Note that &quot;latex_encode()&quot; will encode a UTF8 string (a string with the UTF8 flag set) or a non-UTF8 string, which will normally be regarded as ISO-8859-1 (Latin 1) and will be upgraded to UTF8. The UTF8 flag indicates whether the contents of a string are regarded as a sequence of Unicode characters or as a string of bytes. Refer to the Unicode Support in Perl, Perl Unicode Introduction and Perl Unicode Tutorial manual pages for more details.</p>
<p>If you are seeing spurious LaTeX commands in the output of &quot;latex_encode()&quot; then it may be that you are reading from a UTF-8 input or have data with UTF-8 characters in a literal but the UTF8 flag is not being set correctly. The fact that your programs are dealing with UTF-8 characters on a byte-by-byte basis may not be apparent normally as the terminal may make no distinction and happily display the byte sequence in the program's output as the UTF-8 characters they represent, however in a Perl program that deals with individual characters, what happens is that the individual bytes that make up multi-byte characters are regarded as separate characters; if the strings are promoted to UTF8 strings then the individual bytes are converted separately to UTF8. This is termed double encoding. &quot;latex_encode()&quot; will then map the double-encoded characters.</p>
<p>If the input text is Western European text then what you are likely to see in the output from &quot;latex_encode()&quot; is spurious sequences of &quot;{\^A}&quot; or &quot;{\~A}&quot; followed by the mapping of an apparently random character (or the right character if it is a symbol such as the Sterling POUND sign, i.e. &quot;£&quot; will map to &quot;{\^A}\textsterling&quot;); this is because the initial byte of a two-byte UTF-8 character in the LATIN1 range will either be 0xC2 or 0xC3 and the next byte will always have the top two bits set to 10 to indicate that it is a continuation byte.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;latex_encode($text, %options)&quot;</dt> 
<dd>Encodes the specified text such that it is suitable for processing with LaTeX. The behaviour of the filter is modified by the options:</dd>
</dl> <dl> 
<dt>&quot;except&quot;</dt> 
<dd>Lists the characters that should be excluded from encoding. By default no special characters are excluded, but it may be useful to specify &quot;except = &quot;\\{}&quot;&quot; to allow the input string to contain LaTeX commands such as &quot;this is \\textbf{bold} text&quot; (the doubled backslashes in the strings represent Perl escapes, and will be evaluated to single backslashes).</dd> 
<dt>&quot;iquotes&quot;</dt> 
<dd>If true then single or double quotes around words will be changed to LaTeX single or double quotes; double quotes around a phrase will be converted to &quot;``&quot; and &quot;''&quot; and single quotes to &quot;`&quot; and &quot;'&quot;. This is sometimes called &quot;intelligent quotes&quot;</dd> 
<dt>&quot;packages&quot;</dt> 
<dd>If passed a reference to a hash &quot;latex_encode()&quot; will update the hash with names of LaTeX packages that are required for typesetting the encoded string.</dd>
</dl> 
<dl> 
<dt>&quot;add_latex_encodings(%encodings)&quot;</dt> 
<dd>Adds a set of new or modified encodings. Returns a hash of any encodings that were modified.</dd> 
<dt>&quot;remove_latex_encodings(@keys)&quot;</dt> 
<dd>Removes a set of encodings. Returns a hash of the removed encodings.</dd> 
<dt>&quot;reset_latex_encodings($forget_import_specifiers)&quot;</dt> 
<dd>Resets the LaTeX encodings to the state that they were when the module was loaded (including any additions and removals specified on the 'use' statement), or to the standard set of encodings if $forget_import_specifiers is true.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following snippet shows how data from a database can be encoded and inserted into a LaTeX table, the source of which is generated with &quot;LaTeX::Table&quot;.</p>

<pre>    my $sth = $dbh-&gt;prepare('select col1, col2, col3 from table where $expr');
    $sth-&gt;execute;
    while (my $href = $sth-&gt;fetchrow_hashref) {
        my @row;
        foreach my $col (qw(col1 col2 col3)) {
            push(@row, latex_encode($href-&gt;{$col}));
        }
        push @data, \@row;
    }
    my $headings = [ [ 'Col1', 'Col2', 'Col3' ] ];
    my $table = LaTeX::Table-&gt;new( { caption =&gt; 'My caption',
                                     label   =&gt; 'table:caption',
                                     type    =&gt; 'xtab',
                                     header  =&gt; $header,
                                     data    =&gt; \@data } );
    my $table_text = $table-&gt;generate_string;
</pre>
<p>Now $table_text can be interpolated into a LaTeX document template.</p> <h2>DIAGNOSTICS</h2>
<p>None. You could probably break the &quot;latex_encode&quot; function by passing it an array reference as the options, but there are no checks for that.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Not applicable.</p> <h2>DEPENDENCIES</h2>
<p>The &quot;HTML::Entities&quot; and &quot;Pod::LaTeX&quot; modules were used for building the encoding table but this is not rebuilt at installation time. The &quot;LaTeX::Driver&quot; module is used for formatting the character encodings reference document.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Not all LaTeX special characters are included in the encoding tables (more may be added when I track down the definitions).</p> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;a.ford@ford-mason.co.uk&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2007-2012 Andrew Ford. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This software is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::Latex</p>
<p>Unicode Support in Perl</p>
<p>Perl Unicode Introduction</p>
<p>Perl Unicode Tutorial</p>

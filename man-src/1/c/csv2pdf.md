---
title: "csv2pdf(1)"
name: "csv2pdf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2pdf/"
description: "csv2pdf – A simple but yet powerful LaTeX::Table example application."
---

<p>csv2pdf – A simple but yet powerful LaTeX::Table example application.</p> <h2>SYNOPSIS</h2>
<pre><code>csv2pdf [OPTIONS] --in in.csv [--out out.pdf]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>&quot;--sep_char&quot;</dt> 
<dd>The separator character. Default comma ','.</dd> 
<dt>&quot;--latex_encode&quot;</dt> 
<dd>Use LaTeX::Encode.</dd> 
<dt>&quot;--landscape&quot;</dt> 
<dd>Output the PDF in landscape orientation.</dd> 
<dt>&quot;--theme&quot;</dt> 
<dd>The table theme. See LaTeX::Table. Default <i>Meyrin</i>.</dd> 
<dt>&quot;--coldef&quot;</dt> 
<dd>The column definition, e.g. 'llp{5cm}'. If unset, guessed by LaTeX::Table.</dd> 
<dt>&quot;--title&quot;</dt> 
<dd>If set, then uses the specified string as title.</dd> 
<dt>&quot;--header&quot;</dt> 
<dd>Instead of the first line, use the specified string as header.  <pre>  --header &quot;Header A, Header B, Header C&quot;
    </pre> <p>The separator character must be the same as in the file. If unset, then the first line is used as header.</p> </dd> 
<dt>&quot;--outputlatex&quot;</dt> 
<dd>Prints the LaTeX code to STDOUT.</dd> 
<dt>&quot;--man&quot;</dt> 
<dd>Display manpage.</dd> 
<dt>&quot;--version&quot;</dt> 
<dd>Print version number of this software.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a CSV file to PDF. Requires LaTeX.</p> <h2>EXAMPLE</h2>
<pre>  csv2pdf --landscape  --theme Redmond --in examples/imdbtop40.dat
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>&quot;csv2pdf&quot; does not support configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>LaTeX.</p>
<p>autodie, Carp, Cwd, File::Basename, Getopt::Long, LaTeX::Driver, LaTeX::Encode, LaTeX::Table, Pod::Usage, Template, Text::CSV</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-latex-table@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010, &quot;&lt;limaone@cpan.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

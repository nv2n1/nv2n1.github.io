---
title: "IO::HTML(3)"
name: "io-html"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-html/"
description: "IO::HTML – Open an HTML file with automatic charset detection"
---

<p>IO::HTML – Open an HTML file with automatic charset detection</p> <h2>VERSION</h2>
<p>This document describes version 1.004 of IO::HTML, released September 26, 2020.</p> <h2>SYNOPSIS</h2>
<pre><code>  use IO::HTML;                 # exports html_file by default
  use HTML::TreeBuilder;
  my $tree = HTML::TreeBuilder-&gt;new_from_file(
               html_file('foo.html')
             );
  # Alternative interface:
  open(my $in, '&lt;:raw', 'bar.html');
  my $encoding = IO::HTML::sniff_encoding($in, 'bar.html');</code></pre><h2>DESCRIPTION</h2>
<p>IO::HTML provides an easy way to open a file containing HTML while automatically determining its encoding. It uses the HTML5 encoding sniffing algorithm specified in section 8.2.2.2 of the draft standard.</p>
<p>The algorithm as implemented here is:</p>
<dl> 
<dt>1.</dt> 
<dd>If the file begins with a byte order mark indicating UTF-16LE, UTF-16BE, or UTF-8, then that is the encoding.</dd> 
<dt>2.</dt> 
<dd>If the first $bytes_to_check bytes of the file contain a &quot;&lt;meta&gt;&quot; tag that indicates the charset, and Encode recognizes the specified charset name, then that is the encoding. (This portion of the algorithm is implemented by &quot;find_charset_in&quot;.) <p>The &quot;&lt;meta&gt;&quot; tag can be in one of two formats:</p>  <pre>  &lt;meta charset=&quot;...&quot;&gt;
  &lt;meta http-equiv=&quot;Content-Type&quot; content=&quot;...charset=...&quot;&gt;
    </pre> <p>The search is case-insensitive, and the order of attributes within the tag is irrelevant. Any additional attributes of the tag are ignored. The first matching tag with a recognized encoding ends the search.</p> </dd> 
<dt>3.</dt> 
<dd>If the first $bytes_to_check bytes of the file are valid UTF-8 (with at least 1 non-ASCII character), then the encoding is UTF-8.</dd> 
<dt>4.</dt> 
<dd>If all else fails, use the default character encoding. The HTML5 standard suggests the default encoding should be locale dependent, but currently it is always &quot;cp1252&quot; unless you set $IO::HTML::default_encoding to a different value. Note: &quot;sniff_encoding&quot; does not apply this step; only &quot;html_file&quot; does that.</dd>
</dl> <h2>SUBROUTINES</h2> <h3>html_file</h3>
<pre>  $filehandle = html_file($filename, \%options);
</pre>
<p>This function (exported by default) is the primary entry point. It opens the file specified by $filename for reading, uses &quot;sniff_encoding&quot; to find a suitable encoding layer, and applies it. It also applies the &quot;:crlf&quot; layer. If the file begins with a BOM, the filehandle is positioned just after the BOM.</p>
<p>The optional second argument is a hashref containing options. The possible keys are described under &quot;find_charset_in&quot;.</p>
<p>If &quot;sniff_encoding&quot; is unable to determine the encoding, it defaults to $IO::HTML::default_encoding, which is set to &quot;cp1252&quot; (a.k.a. Windows-1252) by default. According to the standard, the default should be locale dependent, but that is not currently implemented.</p>
<p>It dies if the file cannot be opened, or if &quot;sniff_encoding&quot; cannot determine the encoding and $IO::HTML::default_encoding has been set to &quot;undef&quot;.</p> <h3>html_file_and_encoding</h3>
<pre>  ($filehandle, $encoding, $bom)
    = html_file_and_encoding($filename, \%options);
</pre>
<p>This function (exported only by request) is just like &quot;html_file&quot;, but returns more information. In addition to the filehandle, it returns the name of the encoding used, and a flag indicating whether a byte order mark was found (if $bom is true, the file began with a BOM). This may be useful if you want to write the file out again (especially in conjunction with the &quot;html_outfile&quot; function).</p>
<p>The optional second argument is a hashref containing options. The possible keys are described under &quot;find_charset_in&quot;.</p>
<p>It dies if the file cannot be opened, or if &quot;sniff_encoding&quot; cannot determine the encoding and $IO::HTML::default_encoding has been set to &quot;undef&quot;.</p>
<p>The result of calling &quot;html_file_and_encoding&quot; in scalar context is undefined (in the C sense of there is no guarantee what you'll get).</p> <h3>html_outfile</h3>
<pre>  $filehandle = html_outfile($filename, $encoding, $bom);
</pre>
<p>This function (exported only by request) opens $filename for output using $encoding, and writes a BOM to it if $bom is true. If $encoding is &quot;undef&quot;, it defaults to $IO::HTML::default_encoding. $encoding may be either an encoding name or an Encode::Encoding object.</p>
<p>It dies if the file cannot be opened, or if both $encoding and $IO::HTML::default_encoding are &quot;undef&quot;.</p> <h3>sniff_encoding</h3>
<pre>  ($encoding, $bom) = sniff_encoding($filehandle, $filename, \%options);
</pre>
<p>This function (exported only by request) runs the HTML5 encoding sniffing algorithm on $filehandle (which must be seekable, and should have been opened in &quot;:raw&quot; mode). $filename is used only for error messages (if there's a problem using the filehandle), and defaults to &quot;file&quot; if omitted. The optional third argument is a hashref containing options. The possible keys are described under &quot;find_charset_in&quot;.</p>
<p>It returns Perl's canonical name for the encoding, which is not necessarily the same as the MIME or IANA charset name. It returns &quot;undef&quot; if the encoding cannot be determined. $bom is true if the file began with a byte order mark. In scalar context, it returns only $encoding.</p>
<p>The filehandle's position is restored to its original position (normally the beginning of the file) unless $bom is true. In that case, the position is immediately after the BOM.</p>
<p>Tip: If you want to run &quot;sniff_encoding&quot; on a file you've already loaded into a string, open an in-memory file on the string, and pass that handle:</p>

<pre>  ($encoding, $bom) = do {
    open(my $fh, '&lt;', \$string);  sniff_encoding($fh)
  };
</pre>
<p>(This only makes sense if $string contains bytes, not characters.)</p> <h3>find_charset_in</h3>
<pre>  $encoding = find_charset_in($string_containing_HTML, \%options);
</pre>
<p>This function (exported only by request) looks for charset information in a &quot;&lt;meta&gt;&quot; tag in a possibly-incomplete HTML document using the &quot;two step&quot; algorithm specified by HTML5. It does not look for a BOM. The &quot;&lt;meta&gt;&quot; tag must begin within the first $IO::HTML::bytes_to_check bytes of the string.</p>
<p>It returns Perl's canonical name for the encoding, which is not necessarily the same as the MIME or IANA charset name. It returns &quot;undef&quot; if no charset is specified or if the specified charset is not recognized by the Encode module.</p>
<p>The optional second argument is a hashref containing options. The following keys are recognized:</p>
<dl> 
<dt>&quot;encoding&quot;</dt> 
<dd>If true, return the Encode::Encoding object instead of its name. Defaults to false.</dd> 
<dt>&quot;need_pragma&quot;</dt> 
<dd>If true (the default), follow the HTML5 spec and examine the &quot;content&quot; attribute only of &quot;&lt;meta http-equiv=&quot;Content-Type&quot;&quot;. If set to 0, relax the HTML5 spec, and look for &quot;charset=&quot; in the &quot;content&quot; attribute of <i>every</i> meta tag.</dd>
</dl> <h2>EXPORTS</h2>
<p>By default, only &quot;html_file&quot; is exported. Other functions may be exported on request.</p>
<p>For people who prefer not to export functions, all functions beginning with &quot;html_&quot; have an alias without that prefix (e.g. you can call &quot;IO::HTML::file(...)&quot; instead of &quot;IO::HTML::html_file(...)&quot;. These aliases are not exportable.</p>
<p>The following export tags are available:</p>
<dl> 
<dt>&quot;:all&quot;</dt> 
<dd>All exportable functions.</dd> 
<dt>&quot;:rw&quot;</dt> 
<dd>&quot;html_file&quot;, &quot;html_file_and_encoding&quot;, &quot;html_outfile&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The HTML5 specification, section 8.2.2.2 Determining the character encoding: &lt;http://www.w3.org/TR/html5/syntax.html#determining-the-character-encoding&gt;</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Could not read %s: %s&quot;</dt> 
<dd>The specified file could not be read from for the reason specified by $!.</dd> 
<dt>&quot;Could not seek %s: %s&quot;</dt> 
<dd>The specified file could not be rewound for the reason specified by $!.</dd> 
<dt>&quot;Failed to open %s: %s&quot;</dt> 
<dd>The specified file could not be opened for reading for the reason specified by $!.</dd> 
<dt>&quot;No default encoding specified&quot;</dt> 
<dd>The &quot;sniff_encoding&quot; algorithm didn't find an encoding to use, and you set $IO::HTML::default_encoding to &quot;undef&quot;.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>There are two global variables that affect IO::HTML. If you need to change them, you should do so using &quot;local&quot; if possible:</p>

<pre>  my $file = do {
    # This file may define the charset later in the header
    local $IO::HTML::bytes_to_check = 4096;
    html_file(...);
  };
</pre>
<dl> 
<dt>$bytes_to_check</dt> 
<dd>This is the number of bytes that &quot;sniff_encoding&quot; will read from the stream. It is also the number of bytes that &quot;find_charset_in&quot; will search for a &quot;&lt;meta&gt;&quot; tag containing charset information. It must be a positive integer. <p>The HTML 5 specification recommends using the default value of 1024, but some pages do not follow the specification.</p> </dd> 
<dt>$default_encoding</dt> 
<dd>This is the encoding that &quot;html_file&quot; and &quot;html_file_and_encoding&quot; will use if no encoding can be detected by &quot;sniff_encoding&quot;. The default value is &quot;cp1252&quot; (a.k.a. Windows-1252). <p>Setting it to &quot;undef&quot; will cause the file subroutines to croak if &quot;sniff_encoding&quot; fails to determine the encoding. (&quot;sniff_encoding&quot; itself does not use $default_encoding).</p> </dd>
</dl> <h2>DEPENDENCIES</h2>
<p>IO::HTML has no non-core dependencies for Perl 5.8.7+. With earlier versions of Perl 5.8, you need to upgrade Encode to at least version 2.10, and you may need to upgrade Exporter to at least version 5.57.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-IO-HTML AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=IO-HTML&gt;.</p>
<p>You can follow or contribute to IO-HTML's development at &lt;https://github.com/madsen/io-html&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

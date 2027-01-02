---
title: "Pod::Thread(3)"
name: "pod-thread"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-thread/"
description: "Pod::Thread – Convert POD data to the HTML macro language thread"
---

<p>Pod::Thread – Convert POD data to the HTML macro language thread</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Thread;
    my $parser = Pod::Thread-&gt;new;
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.th.
    $parser-&gt;parse_from_file ('file.pod', 'file.th');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Thread is a module that can convert documentation in the POD format (the preferred language for documenting Perl) into thread, an HTML macro language. It lets the converter from thread to HTML handle some of the annoying parts of conversion to HTML.</p>
<p>Pod::Thread is primarily intended for use with the DocKnot static site generator (the App::DocKnot::Spin module), which implements the thread macro language. This module provides POD formatting into thread and thus to HTML.</p>
<p>As a derived class from Pod::Simple, Pod::Thread supports the same methods and interfaces. Briefly, one creates a new parser with Pod::Thread-&gt;<b>new()</b>, sets the output destination with either <b>output_fh()</b> or <b>output_string()</b>, and then calls one of <b>parse_file()</b>, <b>parse_string_document()</b>, or <b>parse_lines()</b>. See Pod::Simple for all the details.</p>
<p><b>new()</b> can take the following options, in the form of key/value pairs, to control the behavior of the formatter:</p>
<dl> 
<dt>contents</dt> 
<dd>If set to a true value, output a table of contents section at the beginning of the document. Only top-level headings will be shown.</dd> 
<dt>navbar</dt> 
<dd>If set to a true value, output a navigation bar at the beginning of the document with links to all top-level headings.</dd> 
<dt>style</dt> 
<dd>Sets the name of the style sheet to use. If not given, no reference to a style sheet will be included in the generated page.</dd> 
<dt>title</dt> 
<dd>The title of the document. If this is set, it will be used rather than looking for and parsing a NAME section in the POD file, and NAME sections will no longer be required or special.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Cannot write to output: %s</dt> 
<dd>(F) An error occurred while attempting to write the thread result to the configured output string or file handle.</dd> 
<dt>POD document had syntax errors</dt> 
<dd>(F) The POD document being formatted had syntax errors.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;, based heavily on Pod::Text from podlators.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002, 2008-2009, 2013, 2021 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>SEE ALSO</h2>
<p>App::DocKnot::Spin, Pod::Simple, <b>docknot</b>(1)</p>
<p>This module is part of the Pod-Thread distribution. The current version of Pod-Thread is available from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/pod-thread/&gt;.</p>
<p>DocKnot is available as the App-DocKnot distribution from CPAN, or directly from its web site at &lt;https://www.eyrie.org/~eagle/software/docknot/&gt;.</p>

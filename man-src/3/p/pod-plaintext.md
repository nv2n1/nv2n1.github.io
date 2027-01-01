---
title: "Pod::PlainText(3)"
name: "pod-plaintext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-plaintext/"
description: "Pod::PlainText – Convert POD data to formatted ASCII text"
---

<p>Pod::PlainText – Convert POD data to formatted ASCII text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::PlainText;
    my $parser = Pod::PlainText-&gt;new (sentence =&gt; 0, width =&gt; 78);
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.txt.
    $parser-&gt;parse_from_file ('file.pod', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE: This module is considered legacy; modern Perl releases (5.31.1 and</b> <b>higher) are going to remove Pod-Parser from core and use Pod::Simple</b> <b>for all things POD.</b></p>
<p>Pod::PlainText is a module that can convert documentation in the POD format (the preferred language for documenting Perl) into formatted ASCII. It uses no special formatting controls or codes whatsoever, and its output is therefore suitable for nearly any device.</p>
<p>As a derived class from Pod::Parser, Pod::PlainText supports the same methods and interfaces. See Pod::Parser for all the details; briefly, one creates a new parser with &quot;Pod::PlainText-&gt;new()&quot; and then calls either <b>parse_from_filehandle()</b> or <b>parse_from_file()</b>.</p>
<p><b>new()</b> can take options, in the form of key/value pairs, that control the behavior of the parser. The currently recognized options are:</p>
<dl> 
<dt>alt</dt> 
<dd>If set to a true value, selects an alternate output format that, among other things, uses a different heading style and marks &quot;=item&quot; entries with a colon in the left margin. Defaults to false.</dd> 
<dt>indent</dt> 
<dd>The number of spaces to indent regular text, and the default indentation for &quot;=over&quot; blocks. Defaults to 4.</dd> 
<dt>loose</dt> 
<dd>If set to a true value, a blank line is printed after a &quot;=headN&quot; headings. If set to false (the default), no blank line is printed after &quot;=headN&quot;. This is the default because it's the expected formatting for manual pages; if you're formatting arbitrary text documents, setting this to true may result in more pleasing output.</dd> 
<dt>sentence</dt> 
<dd>If set to a true value, Pod::PlainText will assume that each sentence ends in two spaces, and will try to preserve that spacing. If set to false, all consecutive whitespace in non-verbatim paragraphs is compressed into a single space. Defaults to true.</dd> 
<dt>width</dt> 
<dd>The column at which to wrap text on the right-hand side. Defaults to 76.</dd>
</dl>
<p>The standard Pod::Parser method <b>parse_from_filehandle()</b> takes up to two arguments, the first being the file handle to read POD from and the second being the file handle to write the formatted output to. The first defaults to STDIN if not given, and the second defaults to STDOUT. The method <b>parse_from_file()</b> is almost identical, except that its two arguments are the input and output disk files instead. See Pod::Parser for the specific details.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Bizarre space in item</dt> 
<dd>(W) Something has gone wrong in internal &quot;=item&quot; processing. This message indicates a bug in Pod::PlainText; you should never see it.</dd> 
<dt>Can't open %s for reading: %s</dt> 
<dd>(F) Pod::PlainText was invoked via the compatibility mode <b>pod2text()</b> interface and the input file it was given could not be opened.</dd> 
<dt>Unknown escape: %s</dt> 
<dd>(W) The POD source contained an &quot;E&lt;&gt;&quot; escape that Pod::PlainText didn't know about.</dd> 
<dt>Unknown sequence: %s</dt> 
<dd>(W) The POD source contained a non-standard internal sequence (something of the form &quot;X&lt;&gt;&quot;) that Pod::PlainText didn't know about.</dd> 
<dt>Unmatched =back</dt> 
<dd>(W) Pod::PlainText encountered a &quot;=back&quot; command that didn't correspond to an &quot;=over&quot; command.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Embedded Ctrl-As (octal 001) in the input will be mapped to spaces on output, due to an internal implementation detail.</p> <h2>NOTES</h2>
<p>This is a replacement for an earlier Pod::Text module written by Tom Christiansen. It has a revamped interface, since it now uses Pod::Parser, but an interface roughly compatible with the old <b>Pod::Text::pod2text()</b> function is still available. Please change to the new calling convention, though.</p>
<p>The original Pod::Text contained code to do formatting via termcap sequences, although it wasn't turned on by default and it was problematic to get it to work at all. This rewrite doesn't even try to do that, but a subclass of it does. Look for Pod::Text::Termcap.</p> <h2>SEE ALSO</h2>
<p><b>Pod::PlainText</b> is part of the Pod::Parser distribution.</p>
<p>Pod::Parser, Pod::Text::Termcap, <b><a href="/docs/linux/man/1-pod2text/">pod2text</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Russ Allbery &lt;rra@stanford.edu&gt;, based <i>very</i> heavily on the original Pod::Text by Tom Christiansen &lt;tchrist@mox.perl.com&gt; and its conversion to Pod::Parser by Brad Appleton &lt;bradapp@enteract.com&gt;.</p>

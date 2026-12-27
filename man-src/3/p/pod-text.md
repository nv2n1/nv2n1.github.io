---
title: "Pod::Text(3)"
name: "pod-text"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-text/"
description: "Pod::Text – Convert POD data to formatted text"
---

<p>Pod::Text – Convert POD data to formatted text</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Text;
    my $parser = Pod::Text-&gt;new (sentence =&gt; 1, width =&gt; 78);
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_from_filehandle;
    # Read POD from file.pod and write to file.txt.
    $parser-&gt;parse_from_file ('file.pod', 'file.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Text is a module that can convert documentation in the POD format (the preferred language for documenting Perl) into formatted text. It uses no special formatting controls or codes, and its output is therefore suitable for nearly any device.</p> <h3>Encoding</h3>
<p>Pod::Text uses the following logic to choose an output encoding, in order:</p>
<dl> 
<dt>1.</dt> 
<dd>If a PerlIO encoding layer is set on the output file handle, do not do any output encoding and will instead rely on the PerlIO encoding layer.</dd> 
<dt>2.</dt> 
<dd>If the &quot;encoding&quot; or &quot;utf8&quot; options are set, use the output encoding specified by those options.</dd> 
<dt>3.</dt> 
<dd>If the input encoding of the POD source file was explicitly specified (using &quot;=encoding&quot;) or automatically detected by Pod::Simple, use that as the output encoding as well.</dd> 
<dt>4.</dt> 
<dd>Otherwise, if running on a non-EBCDIC system, use UTF-8 as the output encoding. Since this is a superset of ASCII, this will result in ASCII output unless the POD input contains non-ASCII characters without declaring or autodetecting an encoding (usually via E&lt;&gt; escapes).</dd> 
<dt>5.</dt> 
<dd>Otherwise, for EBCDIC systems, output without doing any encoding and hope this works.</dd>
</dl>
<p>One caveat: Pod::Text has to commit to an output encoding the first time it outputs a non-ASCII character, and then has to stick with it for consistency. However, &quot;=encoding&quot; commands don't have to be at the beginning of a POD document. If someone uses a non-ASCII character early in a document with an escape, such as E&lt;0xEF&gt;, and then puts &quot;=encoding iso-8859-1&quot; later, ideally Pod::Text would follow rule 3 and output the entire document as ISO 8859-1. Instead, it will commit to UTF-8 following rule 4 as soon as it sees that escape, and then stick with that encoding for the rest of the document.</p>
<p>Unfortunately, there's no universally good choice for an output encoding. Each choice will be incorrect in some circumstances. This approach was chosen primarily for backwards compatibility. Callers should consider forcing the output encoding via &quot;encoding&quot; if they have any knowledge about what encoding the user may expect.</p>
<p>In particular, consider importing the Encode::Locale module, if available, and setting &quot;encoding&quot; to &quot;locale&quot; to use an output encoding appropriate to the user's locale. But be aware that if the user is not using locales or is using a locale of &quot;C&quot;, Encode::Locale will set the output encoding to US-ASCII. This will cause all non-ASCII characters will be replaced with &quot;?&quot; and produce a flurry of warnings about unsupported characters, which may or may not be what you want.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Pod::Text object. ARGS should be a list of key/value pairs, where the keys are chosen from the following. Each option is annotated with the version of Pod::Text in which that option was added with its current meaning.</dd>
</dl> <dl> 
<dt>alt</dt> 
<dd>[2.00] If set to a true value, selects an alternate output format that, among other things, uses a different heading style and marks &quot;=item&quot; entries with a colon in the left margin. Defaults to false.</dd> 
<dt>code</dt> 
<dd>[2.13] If set to a true value, the non-POD parts of the input file will be included in the output. Useful for viewing code documented with POD blocks with the POD rendered and the code left intact.</dd> 
<dt>encoding</dt> 
<dd>[5.00] Specifies the encoding of the output. The value must be an encoding recognized by the Encode module (see Encode::Supported). If the output contains characters that cannot be represented in this encoding, that is an error that will be reported as configured by the &quot;errors&quot; option. If error handling is other than &quot;die&quot;, the unrepresentable character will be replaced with the Encode substitution character (normally &quot;?&quot;). <p>If the output file handle has a PerlIO encoding layer set, this parameter will be ignored and no encoding will be done by Pod::Man. It will instead rely on the encoding layer to make whatever output encoding transformations are desired.</p> <p>WARNING: The input encoding of the POD source is independent from the output encoding, and setting this option does not affect the interpretation of the POD input. Unless your POD source is US-ASCII, its encoding should be declared with the &quot;=encoding&quot; command in the source, as near to the top of the file as possible. If this is not done, Pod::Simple will will attempt to guess the encoding and may be successful if it's Latin-1 or UTF-8, but it will produce warnings. See <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1) for more information.</p> </dd> 
<dt>errors</dt> 
<dd>[3.17] How to report errors. &quot;die&quot; says to throw an exception on any POD formatting error. &quot;stderr&quot; says to report errors on standard error, but not to throw an exception. &quot;pod&quot; says to include a POD ERRORS section in the resulting documentation summarizing the errors. &quot;none&quot; ignores POD errors entirely, as much as possible. <p>The default is &quot;pod&quot;.</p> </dd> 
<dt>guesswork</dt> 
<dd>[5.01] By default, Pod::Text applies some default formatting rules based on guesswork and regular expressions that are intended to make writing Perl documentation easier and require less explicit markup. These rules may not always be appropriate, particularly for documentation that isn't about Perl. This option allows turning all or some of it off. <p>The special value &quot;all&quot; enables all guesswork. This is also the default for backward compatibility reasons. The special value &quot;none&quot; disables all guesswork. Otherwise, the value of this option should be a comma-separated list of one or more of the following keywords:</p> </dd>
</dl> <dl> 
<dt>quoting</dt> 
<dd>If no guesswork is enabled, any text enclosed in C&lt;&gt; is surrounded by double quotes in nroff (terminal) output unless the contents are already quoted. When this guesswork is enabled, quote marks will also be suppressed for Perl variables, function names, function calls, numbers, and hex constants.</dd>
</dl> <p>Any unknown guesswork name is silently ignored (for potential future compatibility), so be careful about spelling.</p> <dl> 
<dt>indent</dt> 
<dd>[2.00] The number of spaces to indent regular text, and the default indentation for &quot;=over&quot; blocks. Defaults to 4.</dd> 
<dt>loose</dt> 
<dd>[2.00] If set to a true value, a blank line is printed after a &quot;=head1&quot; heading. If set to false (the default), no blank line is printed after &quot;=head1&quot;, although one is still printed after &quot;=head2&quot;. This is the default because it's the expected formatting for manual pages; if you're formatting arbitrary text documents, setting this to true may result in more pleasing output.</dd> 
<dt>margin</dt> 
<dd>[2.21] The width of the left margin in spaces. Defaults to 0. This is the margin for all text, including headings, not the amount by which regular text is indented; for the latter, see the <i>indent</i> option. To set the right margin, see the <i>width</i> option.</dd> 
<dt>nourls</dt> 
<dd>[3.17] Normally, L&lt;&gt; formatting codes with a URL but anchor text are formatted to show both the anchor text and the URL. In other words:  <pre>    L&lt;foo|http://example.com/&gt;
    </pre> <p>is formatted as:</p>  <pre>    foo &lt;http://example.com/&gt;
    </pre> <p>This option, if set to a true value, suppresses the URL when anchor text is given, so this example would be formatted as just &quot;foo&quot;. This can produce less cluttered output in cases where the URLs are not particularly important.</p> </dd> 
<dt>quotes</dt> 
<dd>[4.00] Sets the quote marks used to surround C&lt;&gt; text. If the value is a single character, it is used as both the left and right quote. Otherwise, it is split in half, and the first half of the string is used as the left quote and the second is used as the right quote. <p>This may also be set to the special value &quot;none&quot;, in which case no quote marks are added around C&lt;&gt; text.</p> </dd> 
<dt>sentence</dt> 
<dd>[3.00] If set to a true value, Pod::Text will assume that each sentence ends in two spaces, and will try to preserve that spacing. If set to false, all consecutive whitespace in non-verbatim paragraphs is compressed into a single space. Defaults to false.</dd> 
<dt>stderr</dt> 
<dd>[3.10] Send error messages about invalid POD to standard error instead of appending a POD ERRORS section to the generated output. This is equivalent to setting &quot;errors&quot; to &quot;stderr&quot; if &quot;errors&quot; is not already set. It is supported for backward compatibility.</dd> 
<dt>utf8</dt> 
<dd>[3.12] If this option is set to a true value, the output encoding is set to UTF-8. This is equivalent to setting &quot;encoding&quot; to &quot;UTF-8&quot; if &quot;encoding&quot; is not already set. It is supported for backward compatibility.</dd> 
<dt>width</dt> 
<dd>[2.00] The column at which to wrap text on the right-hand side. Defaults to 76.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<p>As a derived class from Pod::Simple, Pod::Text supports the same methods and interfaces. See Pod::Simple for all the details. This section summarizes the most-frequently-used methods and the ones added by Pod::Text.</p>
<dl> 
<dt>output_fh(FH)</dt> 
<dd>Direct the output from <b>parse_file()</b>, <b>parse_lines()</b>, or <b>parse_string_document()</b> to the file handle FH instead of &quot;STDOUT&quot;.</dd> 
<dt>output_string(REF)</dt> 
<dd>Direct the output from <b>parse_file()</b>, <b>parse_lines()</b>, or <b>parse_string_document()</b> to the scalar variable pointed to by REF, rather than &quot;STDOUT&quot;. For example:  <pre>    my $man = Pod::Man-&gt;new();
    my $output;
    $man-&gt;output_string(\$output);
    $man-&gt;parse_file('/some/input/file');
    </pre> <p>Be aware that the output in that variable will already be encoded (see &quot;Encoding&quot;).</p> </dd> 
<dt>parse_file(PATH)</dt> 
<dd>Read the POD source from PATH and format it. By default, the output is sent to &quot;STDOUT&quot;, but this can be changed with the <b>output_fh()</b> or <b>output_string()</b> methods.</dd> 
<dt>parse_from_file(INPUT, OUTPUT)</dt> 
 
<dt>parse_from_filehandle(FH, OUTPUT)</dt> 
<dd>Read the POD source from INPUT, format it, and output the results to OUTPUT. <p><b>parse_from_filehandle()</b> is provided for backward compatibility with older versions of Pod::Man. <b>parse_from_file()</b> should be used instead.</p> </dd> 
<dt>parse_lines(LINES[, ...[, undef]])</dt> 
<dd>Parse the provided lines as POD source, writing the output to either &quot;STDOUT&quot; or the file handle set with the <b>output_fh()</b> or <b>output_string()</b> methods. This method can be called repeatedly to provide more input lines. An explicit &quot;undef&quot; should be passed to indicate the end of input. <p>This method expects raw bytes, not decoded characters.</p> </dd> 
<dt>parse_string_document(INPUT)</dt> 
<dd>Parse the provided scalar variable as POD source, writing the output to either &quot;STDOUT&quot; or the file handle set with the <b>output_fh()</b> or <b>output_string()</b> methods. <p>This method expects raw bytes, not decoded characters.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>Pod::Text exports one function for backward compatibility with older versions. This function is deprecated; instead, use the object-oriented interface described above.</p>
<dl> 
<dt>pod2text([[-a,] [-NNN,]] INPUT[, OUTPUT])</dt> 
<dd>Convert the POD source from INPUT to text and write it to OUTPUT. If OUTPUT is not given, defaults to &quot;STDOUT&quot;. INPUT can be any expression supported as the second argument to two-argument <b>open()</b>. <p>If &quot;-a&quot; is given as an initial argument, pass the &quot;alt&quot; option to the Pod::Text constructor. This enables alternative formatting.</p> <p>If &quot;-NNN&quot; is given as an initial argument, pass the &quot;width&quot; option to the Pod::Text constructor with the number &quot;NNN&quot; as its argument. This sets the wrap line width to NNN.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Bizarre space in item</dt> 
 
<dt>Item called without tag</dt> 
<dd>(W) Something has gone wrong in internal &quot;=item&quot; processing. These messages indicate a bug in Pod::Text; you should never see them.</dd> 
<dt>Can't open %s for reading: %s</dt> 
<dd>(F) Pod::Text was invoked via the compatibility mode <b>pod2text()</b> interface and the input file it was given could not be opened.</dd> 
<dt>Invalid errors setting &quot;%s&quot;</dt> 
<dd>(F) The &quot;errors&quot; parameter to the constructor was set to an unknown value.</dd> 
<dt>Invalid quote specification &quot;%s&quot;</dt> 
<dd>(F) The quote specification given (the &quot;quotes&quot; option to the constructor) was invalid. A quote specification must be either one character long or an even number (greater than one) characters long.</dd> 
<dt>Margin is wider than the output width</dt> 
<dd>(W) The requested margin width, determined from the sum of indentations requested by &quot;=over&quot; and the baseline indentation for text, is equal to or wider than the desired output width specified with &quot;width&quot;. The text will be formatted as if the margin was set to zero.</dd> 
<dt>POD document had syntax errors</dt> 
<dd>(F) The POD document being formatted had syntax errors and the &quot;errors&quot; option was set to &quot;die&quot;.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Pod::Text 2.03 (based on Pod::Parser) was the first version of this module included with Perl, in Perl 5.6.0. Earlier versions of Perl had a different Pod::Text module, with a different API.</p>
<p>The current API based on Pod::Simple was added in Pod::Text 3.00. Pod::Text 3.01 was included in Perl 5.9.3, the first version of Perl to incorporate those changes. This is the first version that correctly supports all modern POD syntax. The <b>parse_from_filehandle()</b> method was re-added for backward compatibility in Pod::Text 3.07, included in Perl 5.9.4.</p>
<p>Pod::Text 3.12, included in Perl 5.10.1, first implemented the current practice of attempting to match the default output encoding with the input encoding of the POD source, unless overridden by the &quot;utf8&quot; option or (added later) the &quot;encoding&quot; option.</p>
<p>Support for anchor text in L&lt;&gt; links of type URL was added in Pod::Text 3.14, included in Perl 5.11.5.</p>
<p><b>parse_lines()</b>, <b>parse_string_document()</b>, and <b>parse_file()</b> set a default output file handle of &quot;STDOUT&quot; if one was not already set as of Pod::Text 3.18, included in Perl 5.19.5.</p>
<p>Pod::Text 4.00, included in Perl 5.23.7, aligned the module version and the version of the podlators distribution. All modules included in podlators, and the podlators distribution itself, share the same version number from this point forward.</p>
<p>Pod::Text 4.09, included in Perl 5.25.7, fixed a serious bug on EBCDIC systems, present in all versions back to 3.00, that would cause opening brackets to disappear.</p>
<p>Pod::Text 5.00 and later, included in Perl 5.37.7, default, on non-EBCDIC systems, to UTF-8 encoding if it sees a non-ASCII character in the input and the input encoding is not specified. They also commit to an encoding with the first non-ASCII character and does not change the output encoding if the input encoding changes. The Encode module is now used for all output encoding rather than PerlIO layers, which fixes earlier problems with output to scalars.</p> <h2>CAVEATS</h2>
<p>Line wrapping is done only at ASCII spaces and tabs, rather than using a correct Unicode-aware line wrapping algorithm.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;, based <i>very</i> heavily on the original Pod::Text by Tom Christiansen &lt;tchrist@mox.perl.com&gt; and its conversion to Pod::Parser by Brad Appleton &lt;bradapp@enteract.com&gt;. Sean Burke's initial conversion of Pod::Man to use Pod::Simple provided much-needed guidance on how to use Pod::Simple.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2002, 2004, 2006, 2008-2009, 2012-2016, 2018-2019, 2022 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Encode::Locale, Encode::Supproted, Pod::Simple, Pod::Text::Termcap, <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1), <b><a href="/docs/linux/man/1-pod2text/">pod2text</a></b>(1)</p>
<p>The current version of this module is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>

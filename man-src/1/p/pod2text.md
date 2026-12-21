---

title: "pod2text(1)"
name: "pod2text"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2text/"
description: "pod2text – Convert POD data to formatted ASCII text"
---

<p>pod2text – Convert POD data to formatted ASCII text</p> <h2>SYNOPSIS</h2>
<p>pod2text [-aclostu] [--code] [-e encoding] [--errors=style] [--guesswork=rule[,rule...]] [-i indent] [-q quotes] [--nourls] [--stderr] [-w width] [input [output ...]]</p><p>pod2text -h</p><h2>DESCRIPTION</h2>
<p><b>pod2text</b> is a wrapper script around the Pod::Text and its subclasses. It uses them to generate formatted text from POD source. It can optionally use either termcap sequences or ANSI color escape sequences to format the text.</p>
<p><i>input</i> is the file to read for POD source (the POD can be embedded in code). If <i>input</i> isn't given, it defaults to &quot;STDIN&quot;. <i>output</i>, if given, is the file to which to write the formatted output. If <i>output</i> isn't given, the formatted output is written to &quot;STDOUT&quot;. Several POD files can be processed in the same <b>pod2text</b> invocation (saving module load and compile times) by providing multiple pairs of <i>input</i> and <i>output</i> files on the command line.</p>
<p>By default, the output encoding is the same as the encoding of the input file, or UTF-8 if that encoding is not set (except on EBCDIC systems). See the <b>-e</b> option to explicitly set the output encoding and &quot;Encoding&quot; in Pod::Text for more discussion.</p> <h2>OPTIONS</h2>
<p>Each option is annotated with the version of podlators in which that option was added with its current meaning.</p>
<dl> 
<dt><b>-a</b>, <b>--alt</b></dt> 
<dd>[1.00] Use an alternate output format that, among other things, uses a different heading style and marks &quot;=item&quot; entries with a colon in the left margin.</dd> 
<dt><b>--code</b></dt> 
<dd>[1.11] Include any non-POD text from the input file in the output as well. Useful for viewing code documented with POD blocks with the POD rendered and the code left intact.</dd> 
<dt><b>-c</b>, <b>--color</b></dt> 
<dd>[1.00] Format the output with ANSI color escape sequences. Using this option requires that Term::ANSIColor be installed on your system.</dd> 
<dt><b>-e</b> <i>encoding</i>, <b>--encoding</b>=<i>encoding</i></dt> 
<dd>[5.00] Specifies the encoding of the output. <i>encoding</i> must be an encoding recognized by the Encode module (see Encode::Supported). If the output contains characters that cannot be represented in this encoding, that is an error that will be reported as configured by the &quot;errors&quot; option. If error handling is other than &quot;die&quot;, the unrepresentable character will be replaced with the Encode substitution character (normally &quot;?&quot;). <p>WARNING: The input encoding of the POD source is independent from the output encoding, and setting this option does not affect the interpretation of the POD input. Unless your POD source is US-ASCII, its encoding should be declared with the &quot;=encoding&quot; command in the source, as near to the top of the file as possible. If this is not done, Pod::Simple will will attempt to guess the encoding and may be successful if it's Latin-1 or UTF-8, but it will produce warnings. See <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1) for more information.</p> </dd> 
<dt><b>--errors</b>=<i>style</i></dt> 
<dd>[2.5.0] Set the error handling style. &quot;die&quot; says to throw an exception on any POD formatting error. &quot;stderr&quot; says to report errors on standard error, but not to throw an exception. &quot;pod&quot; says to include a POD ERRORS section in the resulting documentation summarizing the errors. &quot;none&quot; ignores POD errors entirely, as much as possible. <p>The default is &quot;die&quot;.</p> </dd> 
<dt><b>--guesswork</b>=<i>rule</i>[,<i>rule</i>...]</dt> 
<dd>[5.01] By default, <b>pod2text</b> applies some default formatting rules based on guesswork and regular expressions that are intended to make writing Perl documentation easier and require less explicit markup. These rules may not always be appropriate, particularly for documentation that isn't about Perl. This option allows turning all or some of it off. <p>The special rule &quot;all&quot; enables all guesswork. This is also the default for backward compatibility reasons. The special rule &quot;none&quot; disables all guesswork. Otherwise, the value of this option should be a comma-separated list of one or more of the following keywords:</p> </dd>
</dl> <dl> 
<dt>quoting</dt> 
<dd>If no guesswork is enabled, any text enclosed in C&lt;&gt; is surrounded by double quotes in nroff (terminal) output unless the contents are already quoted. When this guesswork is enabled, quote marks will also be suppressed for Perl variables, function names, function calls, numbers, and hex constants.</dd>
</dl> <p>Any unknown guesswork name is silently ignored (for potential future compatibility), so be careful about spelling.</p> <dl> 
<dt><b>-i</b> <i>indent</i>, <b>--indent=</b><i>indent</i></dt> 
<dd>[1.00] Set the number of spaces to indent regular text, and the default indentation for &quot;=over&quot; blocks. Defaults to 4 spaces if this option isn't given.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>[1.00] Print out usage information and exit.</dd> 
<dt><b>-l</b>, <b>--loose</b></dt> 
<dd>[1.00] Print a blank line after a &quot;=head1&quot; heading. Normally, no blank line is printed after &quot;=head1&quot;, although one is still printed after &quot;=head2&quot;, because this is the expected formatting for manual pages; if you're formatting arbitrary text documents, using this option is recommended.</dd> 
<dt><b>-m</b> <i>width</i>, <b>--left-margin</b>=<i>width</i>, <b>--margin</b>=<i>width</i></dt> 
<dd>[1.24] The width of the left margin in spaces. Defaults to 0. This is the margin for all text, including headings, not the amount by which regular text is indented; for the latter, see <b>-i</b> option.</dd> 
<dt><b>--nourls</b></dt> 
<dd>[2.5.0] Normally, L&lt;&gt; formatting codes with a URL but anchor text are formatted to show both the anchor text and the URL. In other words:  <pre>    L&lt;foo|http://example.com/&gt;
    </pre> <p>is formatted as:</p>  <pre>    foo &lt;http://example.com/&gt;
    </pre> <p>This flag, if given, suppresses the URL when anchor text is given, so this example would be formatted as just &quot;foo&quot;. This can produce less cluttered output in cases where the URLs are not particularly important.</p> </dd> 
<dt><b>-o</b>, <b>--overstrike</b></dt> 
<dd>[1.06] Format the output with overstrike printing. Bold text is rendered as character, backspace, character. Italics and file names are rendered as underscore, backspace, character. Many pagers, such as <b>less</b>, know how to convert this to bold or underlined text.</dd> 
<dt><b>-q</b> <i>quotes</i>, <b>--quotes</b>=<i>quotes</i></dt> 
<dd>[4.00] Sets the quote marks used to surround C&lt;&gt; text to <i>quotes</i>. If <i>quotes</i> is a single character, it is used as both the left and right quote. Otherwise, it is split in half, and the first half of the string is used as the left quote and the second is used as the right quote. <p><i>quotes</i> may also be set to the special value &quot;none&quot;, in which case no quote marks are added around C&lt;&gt; text.</p> </dd> 
<dt><b>-s</b>, <b>--sentence</b></dt> 
<dd>[1.00] Assume each sentence ends with two spaces and try to preserve that spacing. Without this option, all consecutive whitespace in non-verbatim paragraphs is compressed into a single space.</dd> 
<dt><b>--stderr</b></dt> 
<dd>[2.1.3] By default, <b>pod2text</b> dies if any errors are detected in the POD input. If <b>--stderr</b> is given and no <b>--errors</b> flag is present, errors are sent to standard error, but <b>pod2text</b> does not abort. This is equivalent to &quot;--errors=stderr&quot; and is supported for backward compatibility.</dd> 
<dt><b>-t</b>, <b>--termcap</b></dt> 
<dd>[1.00] Try to determine the width of the screen and the bold and underline sequences for the terminal from termcap, and use that information in formatting the output. Output will be wrapped at two columns less than the width of your terminal device. Using this option requires that your system have a termcap file somewhere where Term::Cap can find it and requires that your system support termios. With this option, the output of <b>pod2text</b> will contain terminal control sequences for your current terminal type.</dd> 
<dt><b>-u</b>, <b>--utf8</b></dt> 
<dd>[2.2.0] Set the output encoding to UTF-8. This is equivalent to &quot;--encoding=UTF-8&quot; and is supported for backward compatibility.</dd> 
<dt><b>-w</b>, <b>--width=</b><i>width</i>, <b>-</b><i>width</i></dt> 
<dd>[1.00] The column at which to wrap text on the right-hand side. Defaults to 76, unless <b>-t</b> is given, in which case it's two columns less than the width of your terminal device.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>As long as all documents processed result in some output, even if that output includes errata (a &quot;POD ERRORS&quot; section generated with &quot;--errors=pod&quot;), <b>pod2text</b> will exit with status 0. If any of the documents being processed do not result in an output document, <b>pod2text</b> will exit with status 1. If there are syntax errors in a POD document being processed and the error handling style is set to the default of &quot;die&quot;, <b>pod2text</b> will abort immediately with exit status 255.</p> <h2>DIAGNOSTICS</h2>
<p>If <b>pod2text</b> fails with errors, see Pod::Text and Pod::Simple for information about what those errors might mean. Internally, it can also produce the following diagnostics:</p>
<dl> 
<dt>-c (--color) requires Term::ANSIColor be installed</dt> 
<dd>(F) <b>-c</b> or <b>--color</b> were given, but Term::ANSIColor could not be loaded.</dd> 
<dt>Unknown option: %s</dt> 
<dd>(F) An unknown command line option was given.</dd>
</dl>
<p>In addition, other Getopt::Long error messages may result from invalid command-line options.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>COLUMNS</dt> 
<dd>If <b>-t</b> is given, <b>pod2text</b> will take the current width of your screen from this environment variable, if available. It overrides terminal width information in TERMCAP.</dd> 
<dt>TERMCAP</dt> 
<dd>If <b>-t</b> is given, <b>pod2text</b> will use the contents of this environment variable if available to determine the correct formatting sequences for your current terminal device.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2001, 2004, 2006, 2008, 2010, 2012-2019, 2022, 2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Encode::Supported, Pod::Text, Pod::Text::Color, Pod::Text::Overstrike, Pod::Text::Termcap, Pod::Simple, <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1)</p>
<p>The current version of this script is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>

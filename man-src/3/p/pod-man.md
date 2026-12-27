---
title: "Pod::Man(3)"
name: "pod-man"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-man/"
description: "Pod::Man – Convert POD data to formatted *roff input"
---

<p>Pod::Man – Convert POD data to formatted *roff input</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Man;
    my $parser = Pod::Man-&gt;new (release =&gt; $VERSION, section =&gt; 8);
    # Read POD from STDIN and write to STDOUT.
    $parser-&gt;parse_file (\*STDIN);
    # Read POD from file.pod and write to file.1.
    $parser-&gt;parse_from_file ('file.pod', 'file.1');</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Man is a module to convert documentation in the POD format (the preferred language for documenting Perl) into *roff input using the man macro set. The resulting *roff code is suitable for display on a terminal using <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1), normally via <b><a href="/docs/linux/man/1-man/">man</a></b>(1), or printing using <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1). It is conventionally invoked using the driver script <b>pod2man</b>, but it can also be used directly.</p>
<p>By default (on non-EBCDIC systems), Pod::Man outputs UTF-8. Its output should work with the <b>man</b> program on systems that use <b>groff</b> (most Linux distributions) or <b>mandoc</b> (most BSD variants), but may result in mangled output on older UNIX systems. To choose a different, possibly more backward-compatible output mangling on such systems, set the &quot;encoding&quot; option to &quot;roff&quot; (the default in earlier Pod::Man versions). See the &quot;encoding&quot; option and &quot;ENCODING&quot; for more details.</p>
<p>See &quot;COMPATIBILTY&quot; for the versions of Pod::Man with significant backward-incompatible changes (other than constructor options, whose versions are documented below), and the versions of Perl that included them.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>new(ARGS)</dt> 
<dd>Create a new Pod::Man object. ARGS should be a list of key/value pairs, where the keys are chosen from the following. Each option is annotated with the version of Pod::Man in which that option was added with its current meaning.</dd>
</dl> <dl> 
<dt>center</dt> 
<dd>[1.00] Sets the centered page header for the &quot;.TH&quot; macro. The default, if this option is not specified, is &quot;User Contributed Perl Documentation&quot;.</dd> 
<dt>date</dt> 
<dd>[4.00] Sets the left-hand footer for the &quot;.TH&quot; macro. If this option is not set, the contents of the environment variable POD_MAN_DATE, if set, will be used. Failing that, the value of SOURCE_DATE_EPOCH, the modification date of the input file, or the current time if <b>stat()</b> can't find that file (which will be the case if the input is from &quot;STDIN&quot;) will be used. If taken from any source other than POD_MAN_DATE (which is used verbatim), the date will be formatted as &quot;YYYY-MM-DD&quot; and will be based on UTC (so that the output will be reproducible regardless of local time zone).</dd> 
<dt>encoding</dt> 
<dd>[5.00] Specifies the encoding of the output. The value must be an encoding recognized by the Encode module (see Encode::Supported), or the special values &quot;roff&quot; or &quot;groff&quot;. The default on non-EBCDIC systems is UTF-8. <p>If the output contains characters that cannot be represented in this encoding, that is an error that will be reported as configured by the &quot;errors&quot; option. If error handling is other than &quot;die&quot;, the unrepresentable character will be replaced with the Encode substitution character (normally &quot;?&quot;).</p> <p>If the &quot;encoding&quot; option is set to the special value &quot;groff&quot; (the default on EBCDIC systems), or if the Encode module is not available and the encoding is set to anything other than &quot;roff&quot;, Pod::Man will translate all non-ASCII characters to &quot;\[uNNNN]&quot; Unicode escapes. These are not traditionally part of the *roff language, but are supported by <b>groff</b> and <b>mandoc</b> and thus by the majority of manual page processors in use today.</p> <p>If the &quot;encoding&quot; option is set to the special value &quot;roff&quot;, Pod::Man will do its historic transformation of (some) ISO 8859-1 characters into *roff escapes that may be adequate in troff and may be readable (if ugly) in nroff. This was the default behavior of versions of Pod::Man before 5.00. With this encoding, all other non-ASCII characters will be replaced with &quot;X&quot;. It may be required for very old troff and nroff implementations that do not support UTF-8, but its representation of any non-ASCII character is very poor and often specific to European languages.</p> <p>If the output file handle has a PerlIO encoding layer set, setting &quot;encoding&quot; to anything other than &quot;groff&quot; or &quot;roff&quot; will be ignored and no encoding will be done by Pod::Man. It will instead rely on the encoding layer to make whatever output encoding transformations are desired.</p> <p>WARNING: The input encoding of the POD source is independent from the output encoding, and setting this option does not affect the interpretation of the POD input. Unless your POD source is US-ASCII, its encoding should be declared with the &quot;=encoding&quot; command in the source. If this is not done, Pod::Simple will will attempt to guess the encoding and may be successful if it's Latin-1 or UTF-8, but it will produce warnings. See <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1) for more information.</p> </dd> 
<dt>errors</dt> 
<dd>[2.27] How to report errors. &quot;die&quot; says to throw an exception on any POD formatting error. &quot;stderr&quot; says to report errors on standard error, but not to throw an exception. &quot;pod&quot; says to include a POD ERRORS section in the resulting documentation summarizing the errors. &quot;none&quot; ignores POD errors entirely, as much as possible. <p>The default is &quot;pod&quot;.</p> </dd> 
<dt>fixed</dt> 
<dd>[1.00] The fixed-width font to use for verbatim text and code. Defaults to &quot;CW&quot;. Some systems prefer &quot;CR&quot; instead. Only matters for <b>troff</b> output.</dd> 
<dt>fixedbold</dt> 
<dd>[1.00] Bold version of the fixed-width font. Defaults to &quot;CB&quot;. Only matters for <b>troff</b> output.</dd> 
<dt>fixeditalic</dt> 
<dd>[1.00] Italic version of the fixed-width font (something of a misnomer, since most fixed-width fonts only have an oblique version, not an italic version). Defaults to &quot;CI&quot;. Only matters for <b>troff</b> output.</dd> 
<dt>fixedbolditalic</dt> 
<dd>[1.00] Bold italic (in theory, probably oblique in practice) version of the fixed-width font. Pod::Man doesn't assume you have this, and defaults to &quot;CB&quot;. Some systems (such as Solaris) have this font available as &quot;CX&quot;. Only matters for <b>troff</b> output.</dd> 
<dt>guesswork</dt> 
<dd>[5.00] By default, Pod::Man applies some default formatting rules based on guesswork and regular expressions that are intended to make writing Perl documentation easier and require less explicit markup. These rules may not always be appropriate, particularly for documentation that isn't about Perl. This option allows turning all or some of it off. <p>The special value &quot;all&quot; enables all guesswork. This is also the default for backward compatibility reasons. The special value &quot;none&quot; disables all guesswork. Otherwise, the value of this option should be a comma-separated list of one or more of the following keywords:</p> </dd>
</dl> <dl> 
<dt>functions</dt> 
<dd>Convert function references like foo() to bold even if they have no markup. The function name accepts valid Perl characters for function names (including &quot;:&quot;), and the trailing parentheses must be present and empty.</dd> 
<dt>manref</dt> 
<dd>Make the first part (before the parentheses) of manual page references like foo(1) bold even if they have no markup. The section must be a single number optionally followed by lowercase letters.</dd> 
<dt>quoting</dt> 
<dd>If no guesswork is enabled, any text enclosed in C&lt;&gt; is surrounded by double quotes in nroff (terminal) output unless the contents are already quoted. When this guesswork is enabled, quote marks will also be suppressed for Perl variables, function names, function calls, numbers, and hex constants.</dd> 
<dt>variables</dt> 
<dd>Convert Perl variable names to a fixed-width font even if they have no markup. This transformation will only be apparent in troff output, or some other output format (unlike nroff terminal output) that supports fixed-width fonts.</dd>
</dl> <p>Any unknown guesswork name is silently ignored (for potential future compatibility), so be careful about spelling.</p> <dl> 
<dt>language</dt> 
<dd>[5.00] Add commands telling <b>groff</b> that the input file is in the given language. The value of this setting must be a language abbreviation for which <b>groff</b> provides supplemental configuration, such as &quot;ja&quot; (for Japanese) or &quot;zh&quot; (for Chinese). <p>Specifically, this adds:</p>  <pre>    .mso &lt;language&gt;.tmac
    .hla &lt;language&gt;
    </pre> <p>to the start of the file, which configure correct line breaking for the specified language. Without these commands, groff may not know how to add proper line breaks for Chinese and Japanese text if the manual page is installed into the normal manual page directory, such as <i>/usr/share/man</i>.</p> <p>On many systems, this will be done automatically if the manual page is installed into a language-specific manual page directory, such as <i>/usr/share/man/zh_CN</i>. In that case, this option is not required.</p> <p>Unfortunately, the commands added with this option are specific to <b>groff</b> and will not work with other <b>troff</b> and <b>nroff</b> implementations.</p> </dd> 
<dt>lquote</dt> 
 
<dt>rquote</dt> 
<dd>[4.08] Sets the quote marks used to surround C&lt;&gt; text. &quot;lquote&quot; sets the left quote mark and &quot;rquote&quot; sets the right quote mark. Either may also be set to the special value &quot;none&quot;, in which case no quote mark is added on that side of C&lt;&gt; text (but the font is still changed for troff output). <p>Also see the &quot;quotes&quot; option, which can be used to set both quotes at once. If both &quot;quotes&quot; and one of the other options is set, &quot;lquote&quot; or &quot;rquote&quot; overrides &quot;quotes&quot;.</p> </dd> 
<dt>name</dt> 
<dd>[4.08] Set the name of the manual page for the &quot;.TH&quot; macro. Without this option, the manual name is set to the uppercased base name of the file being converted unless the manual section is 3, in which case the path is parsed to see if it is a Perl module path. If it is, a path like &quot;.../lib/Pod/Man.pm&quot; is converted into a name like &quot;Pod::Man&quot;. This option, if given, overrides any automatic determination of the name. <p>If generating a manual page from standard input, the name will be set to &quot;STDIN&quot; if this option is not provided. In this case, providing this option is strongly recommended to set a meaningful manual page name.</p> </dd> 
<dt>nourls</dt> 
<dd>[2.27] Normally, L&lt;&gt; formatting codes with a URL but anchor text are formatted to show both the anchor text and the URL. In other words:  <pre>    L&lt;foo|http://example.com/&gt;
    </pre> <p>is formatted as:</p>  <pre>    foo &lt;http://example.com/&gt;
    </pre> <p>This option, if set to a true value, suppresses the URL when anchor text is given, so this example would be formatted as just &quot;foo&quot;. This can produce less cluttered output in cases where the URLs are not particularly important.</p> </dd> 
<dt>quotes</dt> 
<dd>[4.00] Sets the quote marks used to surround C&lt;&gt; text. If the value is a single character, it is used as both the left and right quote. Otherwise, it is split in half, and the first half of the string is used as the left quote and the second is used as the right quote. <p>This may also be set to the special value &quot;none&quot;, in which case no quote marks are added around C&lt;&gt; text (but the font is still changed for troff output).</p> <p>Also see the &quot;lquote&quot; and &quot;rquote&quot; options, which can be used to set the left and right quotes independently. If both &quot;quotes&quot; and one of the other options is set, &quot;lquote&quot; or &quot;rquote&quot; overrides &quot;quotes&quot;.</p> </dd> 
<dt>release</dt> 
<dd>[1.00] Set the centered footer for the &quot;.TH&quot; macro. By default, this is set to the version of Perl you run Pod::Man under. Setting this to the empty string will cause some *roff implementations to use the system default value. <p>Note that some system &quot;an&quot; macro sets assume that the centered footer will be a modification date and will prepend something like &quot;Last modified: &quot;. If this is the case for your target system, you may want to set &quot;release&quot; to the last modified date and &quot;date&quot; to the version number.</p> </dd> 
<dt>section</dt> 
<dd>[1.00] Set the section for the &quot;.TH&quot; macro. The standard section numbering convention is to use 1 for user commands, 2 for system calls, 3 for functions, 4 for devices, 5 for file formats, 6 for games, 7 for miscellaneous information, and 8 for administrator commands. There is a lot of variation here, however; some systems (like Solaris) use 4 for file formats, 5 for miscellaneous information, and 7 for devices. Still others use 1m instead of 8, or some mix of both. About the only section numbers that are reliably consistent are 1, 2, and 3. <p>By default, section 1 will be used unless the file ends in &quot;.pm&quot; in which case section 3 will be selected.</p> </dd> 
<dt>stderr</dt> 
<dd>[2.19] If set to a true value, send error messages about invalid POD to standard error instead of appending a POD ERRORS section to the generated *roff output. This is equivalent to setting &quot;errors&quot; to &quot;stderr&quot; if &quot;errors&quot; is not already set. <p>This option is for backward compatibility with Pod::Man versions that did not support &quot;errors&quot;. Normally, the &quot;errors&quot; option should be used instead.</p> </dd> 
<dt>utf8</dt> 
<dd>[2.21] This option used to set the output encoding to UTF-8. Since this is now the default, it is ignored and does nothing.</dd>
</dl>  <h2>INSTANCE METHODS</h2>
<p>As a derived class from Pod::Simple, Pod::Man supports the same methods and interfaces. See Pod::Simple for all the details. This section summarizes the most-frequently-used methods and the ones added by Pod::Man.</p>
<dl> 
<dt>output_fh(FH)</dt> 
<dd>Direct the output from <b>parse_file()</b>, <b>parse_lines()</b>, or <b>parse_string_document()</b> to the file handle FH instead of &quot;STDOUT&quot;.</dd> 
<dt>output_string(REF)</dt> 
<dd>Direct the output from <b>parse_file()</b>, <b>parse_lines()</b>, or <b>parse_string_document()</b> to the scalar variable pointed to by REF, rather than &quot;STDOUT&quot;. For example:  <pre>    my $man = Pod::Man-&gt;new();
    my $output;
    $man-&gt;output_string(\$output);
    $man-&gt;parse_file('/some/input/file');
    </pre> <p>Be aware that the output in that variable will already be encoded in UTF-8.</p> </dd> 
<dt>parse_file(PATH)</dt> 
<dd>Read the POD source from PATH and format it. By default, the output is sent to &quot;STDOUT&quot;, but this can be changed with the <b>output_fh()</b> or <b>output_string()</b> methods.</dd> 
<dt>parse_from_file(INPUT, OUTPUT)</dt> 
 
<dt>parse_from_filehandle(FH, OUTPUT)</dt> 
<dd>Read the POD source from INPUT, format it, and output the results to OUTPUT. <p><b>parse_from_filehandle()</b> is provided for backward compatibility with older versions of Pod::Man. <b>parse_from_file()</b> should be used instead.</p> </dd> 
<dt>parse_lines(LINES[, ...[, undef]])</dt> 
<dd>Parse the provided lines as POD source, writing the output to either &quot;STDOUT&quot; or the file handle set with the <b>output_fh()</b> or <b>output_string()</b> methods. This method can be called repeatedly to provide more input lines. An explicit &quot;undef&quot; should be passed to indicate the end of input. <p>This method expects raw bytes, not decoded characters.</p> </dd> 
<dt>parse_string_document(INPUT)</dt> 
<dd>Parse the provided scalar variable as POD source, writing the output to either &quot;STDOUT&quot; or the file handle set with the <b>output_fh()</b> or <b>output_string()</b> methods. <p>This method expects raw bytes, not decoded characters.</p> </dd>
</dl> <h2>ENCODING</h2>
<p>As of Pod::Man 5.00, the default output encoding for Pod::Man is UTF-8. This should work correctly on any modern system that uses either <b>groff</b> (most Linux distributions) or <b>mandoc</b> (Alpine Linux and most BSD variants, including macOS).</p>
<p>The user will probably have to use a UTF-8 locale to see correct output. This may be done by default; if not, set the LANG or LC_CTYPE environment variables to an appropriate local. The locale &quot;C.UTF-8&quot; is available on most systems if one wants correct output without changing the other things locales affect, such as collation.</p>
<p>The backward-compatible output format used in Pod::Man versions before 5.00 is available by setting the &quot;encoding&quot; option to &quot;roff&quot;. This may produce marginally nicer results on older UNIX versions that do not use <b>groff</b> or <b>mandoc</b>, but none of the available options will correctly render Unicode characters on those systems.</p>
<p>Below are some additional details about how this choice was made and some discussion of alternatives.</p> <h3>History</h3>
<p>The default output encoding for Pod::Man has been a long-standing problem. <b>troff</b> and <b>nroff</b> predate Unicode by a significant margin, and their implementations for many UNIX systems reflect that legacy. It's common for Unicode to not be supported in any form.</p>
<p>Because of this, versions of Pod::Man prior to 5.00 maintained the highly conservative output of the original pod2man, which output pure ASCII with complex macros to simulate common western European accented characters when processed with troff. The nroff output was awkward and sometimes incorrect, and characters not used in western European scripts were replaced with &quot;X&quot;. This choice maximized backwards compatibility with <b>man</b> and <b>nroff</b>/<b>troff</b> implementations at the cost of incorrect rendering of many POD documents, particularly those containing people's names.</p>
<p>The modern implementations, <b>groff</b> (used in most Linux distributions) and <b>mandoc</b> (used by most BSD variants), do now support Unicode. Other UNIX systems often do not, but they're now a tiny minority of the systems people use on a daily basis. It's increasingly common (for very good reasons) to use Unicode characters for POD documents rather than using ASCII conversions of people's names or avoiding non-English text, making the limitations in the old output format more apparent.</p>
<p>Four options have been proposed to fix this:</p>
<ul> <li>Optionally support UTF-8 output but don't change the default. This is the approach taken since Pod::Man 2.1.0, which added the &quot;utf8&quot; option. Some Pod::Man users use this option for better output on platforms known to support Unicode, but since the defaults have not changed, people continued to encounter (and file bug reports about) the poor default rendering.</li> <li>Convert characters to troff &quot;\(xx&quot; escapes. This requires maintaining a large translation table and addresses only a tiny part of the problem, since many Unicode characters have no standard troff name. <b>groff</b> has the largest list, but if one is willing to assume <b>groff</b> is the formatter, the next option is better.</li> <li>Convert characters to groff &quot;\[uNNNN]&quot; escapes. This is implemented as the &quot;groff&quot; encoding for those who want to use it, and is supported by both <b>groff</b> and <b>mandoc</b>. However, it is no better than UTF-8 output for portability to other implementations. See &quot;Testing results&quot; for more details.</li> <li>Change the default output format to UTF-8 and ask those who want maximum backward compatibility to explicitly select the old encoding. This fixes the issue for most users at the cost of backwards compatibility. While the rendering of non-ASCII characters is different on older systems that don't support UTF-8, it's not always worse than the old output.</li>
</ul>
<p>Pod::Man 5.00 and later makes the last choice. This arguably produces worse output when manual pages are formatted with <b>troff</b> into PostScript or PDF, but doing this is rare and normally manual, so the encoding can be changed in those cases. The older output encoding is available by setting &quot;encoding&quot; to &quot;roff&quot;.</p> <h3>Testing results</h3>
<p>Here is the results of testing &quot;encoding&quot; values of &quot;utf-8&quot; and &quot;groff&quot; on various operating systems. The testing methodology was to create <i>man/man1</i> in the current directory, copy <i>encoding.utf8</i> or <i>encoding.groff</i> from the podlators 5.00 distribution to <i>man/man1/encoding.1</i>, and then run:</p>

<pre>    LANG=C.UTF-8 MANPATH=$(pwd)/man man 1 encoding
</pre>
<p>If the locale is not explicitly set to one that includes UTF-8, the Unicode characters were usually converted to ASCII (by, for example, dropping an accent) or deleted or replaced with &quot;&lt;?&gt;&quot; if there was no conversion.</p>
<p>Tested on 2022-09-25. Many thanks to the GCC Compile Farm project for access to testing hosts.</p>

<pre>    OS                   UTF-8      groff
    ------------------   -------    -------
    AIX 7.1              no [1]     no [2]
    Alpine 3.15.0        yes        yes
    CentOS 7.9           yes        yes
    Debian 7             yes        yes
    FreeBSD 13.0         yes        yes
    NetBSD 9.2           yes        yes
    OpenBSD 7.1          yes        yes
    openSUSE Leap 15.4   yes        yes
    Solaris 10           yes        no [2]
    Solaris 11           no [3]     no [3]
</pre>
<p>I did not have access to a macOS system for testing, but since it uses <b>mandoc</b>, it's behavior is probably the same as the BSD hosts.</p>
<p>Notes:</p>
<dl> 
<dt>[1]</dt> 
<dd>Unicode characters were converted to one or two random ASCII characters unrelated to the original character.</dd> 
<dt>[2]</dt> 
<dd>Unicode characters were shown as the body of the groff escape rather than the indicated character (in other words, text like &quot;[u00EF]&quot;).</dd> 
<dt>[3]</dt> 
<dd>Unicode characters were deleted entirely, as if they weren't there. Using &quot;nroff -man&quot; instead of <b>man</b> to format the page showed the same results as Solaris 10. Using &quot;groff -k -man -Tutf8&quot; to format the page produced the correct output.</dd>
</dl>
<p>PostScript and PDF output using groff on a Debian 12 system do not support combining accent marks or SMP characters due to a lack of support in the default output font.</p>
<p>Testing on additional platforms is welcome. Please let the author know if you have additional results.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>roff font should be 1 or 2 chars, not &quot;%s&quot;</dt> 
<dd>(F) You specified a *roff font (using &quot;fixed&quot;, &quot;fixedbold&quot;, etc.) that wasn't either one or two characters. Pod::Man doesn't support *roff fonts longer than two characters, although some *roff extensions do (the canonical versions of <b>nroff</b> and <b>troff</b> don't either).</dd> 
<dt>Invalid errors setting &quot;%s&quot;</dt> 
<dd>(F) The &quot;errors&quot; parameter to the constructor was set to an unknown value.</dd> 
<dt>Invalid quote specification &quot;%s&quot;</dt> 
<dd>(F) The quote specification given (the &quot;quotes&quot; option to the constructor) was invalid. A quote specification must be either one character long or an even number (greater than one) characters long.</dd> 
<dt>POD document had syntax errors</dt> 
<dd>(F) The POD document being formatted had syntax errors and the &quot;errors&quot; option was set to &quot;die&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PERL_CORE</dt> 
<dd>If set and Encode is not available, silently fall back to an encoding of &quot;groff&quot; without complaining to standard error. This environment variable is set during Perl core builds, which build Encode after podlators. Encode is expected to not (yet) be available in that case.</dd> 
<dt>POD_MAN_DATE</dt> 
<dd>If set, this will be used as the value of the left-hand footer unless the &quot;date&quot; option is explicitly set, overriding the timestamp of the input file or the current time. This is primarily useful to ensure reproducible builds of the same output file given the same source and Pod::Man version, even when file timestamps may not be consistent.</dd> 
<dt>SOURCE_DATE_EPOCH</dt> 
<dd>If set, and POD_MAN_DATE and the &quot;date&quot; options are not set, this will be used as the modification time of the source file, overriding the timestamp of the input file or the current time. It should be set to the desired time in seconds since UNIX epoch. This is primarily useful to ensure reproducible builds of the same output file given the same source and Pod::Man version, even when file timestamps may not be consistent. See &lt;https://reproducible-builds.org/specs/source-date-epoch/&gt; for the full specification. <p>(Arguably, according to the specification, this variable should be used only if the timestamp of the input file is not available and Pod::Man uses the current time. However, for reproducible builds in Debian, results were more reliable if this variable overrode the timestamp of the input file.)</p> </dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Pod::Man 1.02 (based on Pod::Parser) was the first version included with Perl, in Perl 5.6.0.</p>
<p>The current API based on Pod::Simple was added in Pod::Man 2.00. Pod::Man 2.04 was included in Perl 5.9.3, the first version of Perl to incorporate those changes. This is the first version that correctly supports all modern POD syntax. The <b>parse_from_filehandle()</b> method was re-added for backward compatibility in Pod::Man 2.09, included in Perl 5.9.4.</p>
<p>Support for anchor text in L&lt;&gt; links of type URL was added in Pod::Man 2.23, included in Perl 5.11.5.</p>
<p><b>parse_lines()</b>, <b>parse_string_document()</b>, and <b>parse_file()</b> set a default output file handle of &quot;STDOUT&quot; if one was not already set as of Pod::Man 2.28, included in Perl 5.19.5.</p>
<p>Support for SOURCE_DATE_EPOCH and POD_MAN_DATE was added in Pod::Man 4.00, included in Perl 5.23.7, and generated dates were changed to use UTC instead of the local time zone. This is also the first release that aligned the module version and the version of the podlators distribution. All modules included in podlators, and the podlators distribution itself, share the same version number from this point forward.</p>
<p>Pod::Man 4.10, included in Perl 5.27.8, changed the formatting for manual page references and function names to bold instead of italic, following the current Linux manual page standard.</p>
<p>Pod::Man 5.00, included in Perl 5.37.7, changed the default output encoding to UTF-8, overridable with the new &quot;encoding&quot; option. It also fixed problems with bold or italic extending too far when used with C&lt;&gt; escapes, and began converting Unicode zero-width spaces (U+200B) to the &quot;\:&quot; *roff escape. It also dropped attempts to add subtle formatting corrections in the output that would only be visible when typeset with <b>troff</b>, which had previously been a significant source of bugs.</p>
<p>Pod::Man v6.0.0 and later unconditionally convert &quot;-&quot; to the &quot;\-&quot; *roff escape, representing an ASCII hyphen-minus. Earlier versions attempted to use heuristics to decide when a given &quot;-&quot; character should translate to a hyphen-minus or a true hyphen, but these heuristics were buggy and fragile. v6.0.0 and later also unconditionally convert &quot;`&quot; and &quot;'&quot; to ASCII grave accent and apostrophe marks instead of the default *roff behavior of interpreting them as paired quotes.</p> <h2>BUGS</h2>
<p>There are numerous bugs and language-specific assumptions in the nroff fallbacks for accented characters in the &quot;roff&quot; encoding. Since the point of this encoding is backward compatibility with the output from earlier versions of Pod::Man, and it is deprecated except when necessary to support old systems, those bugs are unlikely to ever be fixed.</p>
<p>Pod::Man doesn't handle font names longer than two characters. Neither do most <b>troff</b> implementations, but groff does as an extension. It would be nice to support as an option for those who want to use it.</p> <h2>CAVEATS</h2> <h3>Sentence spacing</h3>
<p>Pod::Man copies the input spacing verbatim to the output *roff document. This means your output will be affected by how <b>nroff</b> generally handles sentence spacing.</p>
<p><b>nroff</b> dates from an era in which it was standard to use two spaces after sentences, and will always add two spaces after a line-ending period (or similar punctuation) when reflowing text. For example, the following input:</p>

<pre>    =pod
    One sentence.
    Another sentence.
</pre>
<p>will result in two spaces after the period when the text is reflowed. If you use two spaces after sentences anyway, this will be consistent, although you will have to be careful to not end a line with an abbreviation such as &quot;e.g.&quot; or &quot;Ms.&quot;. Output will also be consistent if you use the *roff style guide (and XKCD 1285 &lt;https://xkcd.com/1285/&gt;) recommendation of putting a line break after each sentence, although that will consistently produce two spaces after each sentence, which may not be what you want.</p>
<p>If you prefer one space after sentences (which is the more modern style), you will unfortunately need to ensure that no line in the middle of a paragraph ends in a period or similar sentence-ending paragraph. Otherwise, <b>nroff</b> will add a two spaces after that sentence when reflowing, and your output document will have inconsistent spacing.</p> <h3>Hyphens and quotes</h3>
<p>The *roff language distinguishes between two types of hyphens: &quot;-&quot;, which is a true typesetting hyphen (roughly equivalent to the Unicode U+2010 code point), and &quot;\-&quot;, which is the ASCII hyphen-minus (U+002D) that is used for UNIX command options and most filenames. Hyphens, where appropriate, produce better typesetting, but incorrectly using them for command names and options can cause problems with searching and cut-and-paste.</p>
<p>POD does not draw this distinction. Before podlators v6.0.0, Pod::Man attempted to translate &quot;-&quot; in the input into either a hyphen or a hyphen-minus, depending on context. However, this distinction proved impossible to do correctly with heuristics. Pod::Man therefore translates all &quot;-&quot; characters in the input to &quot;\-&quot; in the output, ensuring that command names and options are correct at the cost of somewhat inferior typesetting and line breaking issues with long hyphenated phrases.</p>
<p>To use true hyphens in the Pod::Man output, declare an input character set of UTF-8 (or some other Unicode encoding) and use Unicode hyphens. Pod::Man and *roff should handle those correctly with the default output format and most modern *roff implementations.</p>
<p>Similarly, Pod::Man disables the default *roff behavior of turning &quot;`&quot; and &quot;'&quot; characters into matched quotes, and pairs of those characters into matched double quotes, because there is no good way to tell from the POD input whether this interpretation is desired or whether the intent is to use a literal grave accent or neutral apostrophe. If you want paired quotes in the output, use Unicode and its paired quote characters.</p> <h2>AUTHOR</h2>
<p>Written by Russ Allbery &lt;rra@cpan.org&gt;, based on the original <b>pod2man</b> by Tom Christiansen &lt;tchrist@mox.perl.com&gt;.</p>
<p>The modifications to work with Pod::Simple instead of Pod::Parser were contributed by Sean Burke &lt;sburke@cpan.org&gt;, but I've since hacked them beyond recognition and all bugs are mine.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2020, 2022-2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>Substantial contributions by Sean Burke &lt;sburke@cpan.org&gt;.</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Encode::Supported, Pod::Simple, <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1), <b><a href="/docs/linux/man/1-pod2man/">pod2man</a></b>(1), <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1), <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1), <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/7-man/">man</a></b>(7)</p>
<p>Ossanna, Joseph F., and Brian W. Kernighan. &quot;Troff User's Manual,&quot; Computing Science Technical Report No. 54, AT&amp;T Bell Laboratories. This is the best documentation of standard <b>nroff</b> and <b>troff</b>. At the time of this writing, it's available at &lt;http://www.troff.org/54.pdf&gt;.</p>
<p>The manual page documenting the man macro set may be <b><a href="/docs/linux/man/5-man/">man</a></b>(5) instead of <b><a href="/docs/linux/man/7-man/">man</a></b>(7) on your system.</p>
<p>See <b><a href="/docs/linux/man/1-perlpodstyle/">perlpodstyle</a></b>(1) for documentation on writing manual pages in POD if you've not done it before and aren't familiar with the conventions.</p>
<p>The current version of this module is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>

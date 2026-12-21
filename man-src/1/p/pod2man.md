---
title: "pod2man(1)"
name: "pod2man"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2man/"
description: "pod2man – Convert POD data to formatted *roff input"
---

<p>pod2man – Convert POD data to formatted *roff input</p> <h2>SYNOPSIS</h2>
<p>pod2man [--center=string] [--date=string] [--encoding=encoding] [--errors=style] [--fixed=font] [--fixedbold=font] [--fixeditalic=font] [--fixedbolditalic=font] [--guesswork=rule[,rule...]] [--name=name] [--nourls] [--official] [--release=version] [--section=manext] [--quotes=quotes] [--lquote=quote] [--rquote=quote] [--stderr] [--utf8] [--verbose] [input [output] ...]</p><p>pod2man --help</p><h2>DESCRIPTION</h2>
<p><b>pod2man</b> is a wrapper script around the Pod::Man module, using it to generate *roff input from POD source. The resulting *roff code is suitable for display on a terminal using <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1), normally via <b><a href="/docs/linux/man/1-man/">man</a></b>(1), or printing using <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1).</p>
<p>By default (on non-EBCDIC systems), <b>pod2man</b> outputs UTF-8 manual pages. Its output should work with the <b>man</b> program on systems that use <b>groff</b> (most Linux distributions) or <b>mandoc</b> (most BSD variants), but may result in mangled output on older UNIX systems. To choose a different, possibly more backward-compatible output mangling on such systems, use &quot;--encoding=roff&quot; (the default in earlier Pod::Man versions). See the <b>--encoding</b> option and &quot;ENCODING&quot; in Pod::Man for more details.</p>
<p><i>input</i> is the file to read for POD source (the POD can be embedded in code). If <i>input</i> isn't given, it defaults to &quot;STDIN&quot;. <i>output</i>, if given, is the file to which to write the formatted output. If <i>output</i> isn't given, the formatted output is written to &quot;STDOUT&quot;. Several POD files can be processed in the same <b>pod2man</b> invocation (saving module load and compile times) by providing multiple pairs of <i>input</i> and <i>output</i> files on the command line.</p>
<p><b>--section</b>, <b>--release</b>, <b>--center</b>, <b>--date</b>, and <b>--official</b> can be used to set the headers and footers to use. If not given, Pod::Man will assume various defaults. See below for details.</p>
<p>For specific details and caveats about the translation from POD to *roff, see &quot;CAVEATS&quot; in Pod::Man.</p> <h2>OPTIONS</h2>
<p>Each option is annotated with the version of podlators in which that option was added with its current meaning.</p>
<dl> 
<dt><b>-c</b> <i>string</i>, <b>--center</b>=<i>string</i></dt> 
<dd>[1.00] Sets the centered page header for the &quot;.TH&quot; macro to <i>string</i>. The default is &quot;User Contributed Perl Documentation&quot;, but also see <b>--official</b> below.</dd> 
<dt><b>-d</b> <i>string</i>, <b>--date</b>=<i>string</i></dt> 
<dd>[4.00] Set the left-hand footer string for the &quot;.TH&quot; macro to <i>string</i>. By default, the first of POD_MAN_DATE, SOURCE_DATE_EPOCH, the modification date of the input file, or the current date (if input comes from &quot;STDIN&quot;) will be used, and the date will be in UTC. See &quot;CLASS METHODS&quot; in Pod::Man for more details.</dd> 
<dt><b>-e</b> <i>encoding</i>, <b>--encoding</b>=<i>encoding</i></dt> 
<dd>[5.00] Specifies the encoding of the output. <i>encoding</i> must be an encoding recognized by the Encode module (see Encode::Supported). The default on non-EBCDIC systems is UTF-8. <p>If the output contains characters that cannot be represented in this encoding, that is an error that will be reported as configured by the <b>--errors</b> option. If error handling is other than &quot;die&quot;, the unrepresentable character will be replaced with the Encode substitution character (normally &quot;?&quot;).</p> <p>If the &quot;encoding&quot; option is set to the special value &quot;groff&quot; (the default on EBCDIC systems), or if the Encode module is not available and the encoding is set to anything other than &quot;roff&quot; (see below), Pod::Man will translate all non-ASCII characters to &quot;\[uNNNN]&quot; Unicode escapes. These are not traditionally part of the *roff language, but are supported by <b>groff</b> and <b>mandoc</b> and thus by the majority of manual page processors in use today.</p> <p>If <i>encoding</i> is set to the special value &quot;roff&quot;, <b>pod2man</b> will do its historic transformation of (some) ISO 8859-1 characters into *roff escapes that may be adequate in troff and may be readable (if ugly) in nroff. This was the default behavior of versions of <b>pod2man</b> before 5.00. With this encoding, all other non-ASCII characters will be replaced with &quot;X&quot;. It may be required for very old troff and nroff implementations that do not support UTF-8, but its representation of any non-ASCII character is very poor and often specific to European languages. Its use is discouraged.</p> <p>WARNING: The input encoding of the POD source is independent from the output encoding, and setting this option does not affect the interpretation of the POD input. Unless your POD source is US-ASCII, its encoding should be declared with the &quot;=encoding&quot; command in the source. If this is not done, Pod::Simple will will attempt to guess the encoding and may be successful if it's Latin-1 or UTF-8, but it will produce warnings. See <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1) for more information.</p> </dd> 
<dt><b>--errors</b>=<i>style</i></dt> 
<dd>[2.5.0] Set the error handling style. &quot;die&quot; says to throw an exception on any POD formatting error. &quot;stderr&quot; says to report errors on standard error, but not to throw an exception. &quot;pod&quot; says to include a POD ERRORS section in the resulting documentation summarizing the errors. &quot;none&quot; ignores POD errors entirely, as much as possible. <p>The default is &quot;die&quot;.</p> </dd> 
<dt><b>--fixed</b>=<i>font</i></dt> 
<dd>[1.0] The fixed-width font to use for verbatim text and code. Defaults to &quot;CW&quot;. Some systems may want &quot;CR&quot; instead. Only matters for <b>troff</b> output.</dd> 
<dt><b>--fixedbold</b>=<i>font</i></dt> 
<dd>[1.0] Bold version of the fixed-width font. Defaults to &quot;CB&quot;. Only matters for <b>troff</b> output.</dd> 
<dt><b>--fixeditalic</b>=<i>font</i></dt> 
<dd>[1.0] Italic version of the fixed-width font (something of a misnomer, since most fixed-width fonts only have an oblique version, not an italic version). Defaults to &quot;CI&quot;. Only matters for <b>troff</b> output.</dd> 
<dt><b>--fixedbolditalic</b>=<i>font</i></dt> 
<dd>[1.0] Bold italic (in theory, probably oblique in practice) version of the fixed-width font. Pod::Man doesn't assume you have this, and defaults to &quot;CB&quot;. Some systems (such as Solaris) have this font available as &quot;CX&quot;. Only matters for <b>troff</b> output.</dd> 
<dt><b>--guesswork</b>=<i>rule</i>[,<i>rule</i>...]</dt> 
<dd>[5.00] By default, <b>pod2man</b> applies some default formatting rules based on guesswork and regular expressions that are intended to make writing Perl documentation easier and require less explicit markup. These rules may not always be appropriate, particularly for documentation that isn't about Perl. This option allows turning all or some of it off. <p>The special rule &quot;all&quot; enables all guesswork. This is also the default for backward compatibility reasons. The special rule &quot;none&quot; disables all guesswork. Otherwise, the value of this option should be a comma-separated list of one or more of the following keywords:</p> </dd>
</dl> <dl> 
<dt>functions</dt> 
<dd>Convert function references like foo() to bold even if they have no markup. The function name accepts valid Perl characters for function names (including &quot;:&quot;), and the trailing parentheses must be present and empty.</dd> 
<dt>manref</dt> 
<dd>Make the first part (before the parentheses) of man page references like foo(1) bold even if they have no markup. The section must be a single number optionally followed by lowercase letters.</dd> 
<dt>quoting</dt> 
<dd>If no guesswork is enabled, any text enclosed in C&lt;&gt; is surrounded by double quotes in nroff (terminal) output unless the contents are already quoted. When this guesswork is enabled, quote marks will also be suppressed for Perl variables, function names, function calls, numbers, and hex constants.</dd> 
<dt>variables</dt> 
<dd>Convert Perl variable names to a fixed-width font even if they have no markup. This transformation will only be apparent in troff output, or some other output format (unlike nroff terminal output) that supports fixed-width fonts.</dd>
</dl> <p>Any unknown guesswork name is silently ignored (for potential future compatibility), so be careful about spelling.</p> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>[1.00] Print out usage information.</dd> 
<dt><b>-l</b>, <b>--lax</b></dt> 
<dd>[1.00] No longer used. <b>pod2man</b> used to check its input for validity as a manual page, but this should now be done by <b><a href="/docs/linux/man/1-podchecker/">podchecker</a></b>(1) instead. Accepted for backward compatibility; this option no longer does anything.</dd> 
<dt><b>--language</b>=<i>language</i></dt> 
<dd>[5.00] Add commands telling <b>groff</b> that the input file is in the given language. The value of this setting must be a language abbreviation for which <b>groff</b> provides supplemental configuration, such as &quot;ja&quot; (for Japanese) or &quot;zh&quot; (for Chinese). <p>This adds:</p>  <pre>    .mso &lt;language&gt;.tmac
    .hla &lt;language&gt;
    </pre> <p>to the start of the file, which configure correct line breaking for the specified language. Without these commands, groff may not know how to add proper line breaks for Chinese and Japanese text if the man page is installed into the normal man page directory, such as <i>/usr/share/man</i>.</p> <p>On many systems, this will be done automatically if the man page is installed into a language-specific man page directory, such as <i>/usr/share/man/zh_CN</i>. In that case, this option is not required.</p> <p>Unfortunately, the commands added with this option are specific to <b>groff</b> and will not work with other <b>troff</b> and <b>nroff</b> implementations.</p> </dd> 
<dt><b>--lquote</b>=<i>quote</i></dt> 
<dd></dd> 
<dt><b>--rquote</b>=<i>quote</i></dt> 
<dd>[4.08] Sets the quote marks used to surround C&lt;&gt; text. <b>--lquote</b> sets the left quote mark and <b>--rquote</b> sets the right quote mark. Either may also be set to the special value &quot;none&quot;, in which case no quote mark is added on that side of C&lt;&gt; text (but the font is still changed for troff output). <p>Also see the <b>--quotes</b> option, which can be used to set both quotes at once. If both <b>--quotes</b> and one of the other options is set, <b>--lquote</b> or <b>--rquote</b> overrides <b>--quotes</b>.</p> </dd> 
<dt><b>-n</b> <i>name</i>, <b>--name</b>=<i>name</i></dt> 
<dd>[4.08] Set the name of the manual page for the &quot;.TH&quot; macro to <i>name</i>. Without this option, the manual name is set to the uppercased base name of the file being converted unless the manual section is 3, in which case the path is parsed to see if it is a Perl module path. If it is, a path like &quot;.../lib/Pod/Man.pm&quot; is converted into a name like &quot;Pod::Man&quot;. This option, if given, overrides any automatic determination of the name. <p>Although one does not have to follow this convention, be aware that the convention for UNIX manual pages is for the title to be in all-uppercase, even if the command isn't. (Perl modules traditionally use mixed case for the manual page title, however.)</p> <p>This option is probably not useful when converting multiple POD files at once.</p> <p>When converting POD source from standard input, the name will be set to &quot;STDIN&quot; if this option is not provided. Providing this option is strongly recommended to set a meaningful manual page name.</p> </dd> 
<dt><b>--nourls</b></dt> 
<dd>[2.5.0] Normally, L&lt;&gt; formatting codes with a URL but anchor text are formatted to show both the anchor text and the URL. In other words:  <pre>    L&lt;foo|http://example.com/&gt;
    </pre> <p>is formatted as:</p>  <pre>    foo &lt;http://example.com/&gt;
    </pre> <p>This flag, if given, suppresses the URL when anchor text is given, so this example would be formatted as just &quot;foo&quot;. This can produce less cluttered output in cases where the URLs are not particularly important.</p> </dd> 
<dt><b>-o</b>, <b>--official</b></dt> 
<dd>[1.00] Set the default header to indicate that this page is part of the standard Perl release, if <b>--center</b> is not also given.</dd> 
<dt><b>-q</b> <i>quotes</i>, <b>--quotes</b>=<i>quotes</i></dt> 
<dd>[4.00] Sets the quote marks used to surround C&lt;&gt; text to <i>quotes</i>. If <i>quotes</i> is a single character, it is used as both the left and right quote. Otherwise, it is split in half, and the first half of the string is used as the left quote and the second is used as the right quote. <p><i>quotes</i> may also be set to the special value &quot;none&quot;, in which case no quote marks are added around C&lt;&gt; text (but the font is still changed for troff output).</p> <p>Also see the <b>--lquote</b> and <b>--rquote</b> options, which can be used to set the left and right quotes independently. If both <b>--quotes</b> and one of the other options is set, <b>--lquote</b> or <b>--rquote</b> overrides <b>--quotes</b>.</p> </dd> 
<dt><b>-r</b> <i>version</i>, <b>--release</b>=<i>version</i></dt> 
<dd>[1.00] Set the centered footer for the &quot;.TH&quot; macro to <i>version</i>. By default, this is set to the version of Perl you run <b>pod2man</b> under. Setting this to the empty string will cause some *roff implementations to use the system default value. <p>Note that some system &quot;an&quot; macro sets assume that the centered footer will be a modification date and will prepend something like &quot;Last modified: &quot;. If this is the case for your target system, you may want to set <b>--release</b> to the last modified date and <b>--date</b> to the version number.</p> </dd> 
<dt><b>-s</b> <i>string</i>, <b>--section</b>=<i>string</i></dt> 
<dd>[1.00] Set the section for the &quot;.TH&quot; macro. The standard section numbering convention is to use 1 for user commands, 2 for system calls, 3 for functions, 4 for devices, 5 for file formats, 6 for games, 7 for miscellaneous information, and 8 for administrator commands. There is a lot of variation here, however; some systems (like Solaris) use 4 for file formats, 5 for miscellaneous information, and 7 for devices. Still others use 1m instead of 8, or some mix of both. About the only section numbers that are reliably consistent are 1, 2, and 3. <p>By default, section 1 will be used unless the file ends in &quot;.pm&quot;, in which case section 3 will be selected.</p> </dd> 
<dt><b>--stderr</b></dt> 
<dd>[2.1.3] By default, <b>pod2man</b> dies if any errors are detected in the POD input. If <b>--stderr</b> is given and no <b>--errors</b> flag is present, errors are sent to standard error, but <b>pod2man</b> does not abort. This is equivalent to &quot;--errors=stderr&quot; and is supported for backward compatibility.</dd> 
<dt><b>-u</b>, <b>--utf8</b></dt> 
<dd>[2.1.0] This option used to tell <b>pod2man</b> to produce UTF-8 output. Since this is now the default as of version 5.00, it is ignored and does nothing.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>[1.11] Print out the name of each output file as it is being generated.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>As long as all documents processed result in some output, even if that output includes errata (a &quot;POD ERRORS&quot; section generated with &quot;--errors=pod&quot;), <b>pod2man</b> will exit with status 0. If any of the documents being processed do not result in an output document, <b>pod2man</b> will exit with status 1. If there are syntax errors in a POD document being processed and the error handling style is set to the default of &quot;die&quot;, <b>pod2man</b> will abort immediately with exit status 255.</p> <h2>DIAGNOSTICS</h2>
<p>If <b>pod2man</b> fails with errors, see Pod::Man and Pod::Simple for information about what those errors might mean.</p> <h2>EXAMPLES</h2>
<pre>    pod2man program &gt; program.1
    pod2man SomeModule.pm /usr/perl/man/man3/SomeModule.3
    pod2man --section=7 note.pod &gt; note.7
</pre>
<p>If you would like to print out a lot of man page continuously, you probably want to set the C and D registers to set contiguous page numbering and even/odd paging, at least on some versions of <b><a href="/docs/linux/man/7-man/">man</a></b>(7).</p>

<pre>    troff -man -rC1 -rD1 perl.1 perldata.1 perlsyn.1 ...
</pre>
<p>To get index entries on &quot;STDERR&quot;, turn on the F register, as in:</p>

<pre>    troff -man -rF1 perl.1
</pre>
<p>The indexing merely outputs messages via &quot;.tm&quot; for each major page, section, subsection, item, and any &quot;X&lt;&gt;&quot; directives.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;rra@cpan.org&gt;, based on the original <b>pod2man</b> by Larry Wall and Tom Christiansen.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1999-2001, 2004, 2006, 2008, 2010, 2012-2019, 2022-2024 Russ Allbery &lt;rra@cpan.org&gt;</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Pod::Man, Pod::Simple, <b><a href="/docs/linux/man/1-man/">man</a></b>(1), <b><a href="/docs/linux/man/1-nroff/">nroff</a></b>(1), <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1), <b><a href="/docs/linux/man/1-podchecker/">podchecker</a></b>(1), <b><a href="/docs/linux/man/1-perlpodstyle/">perlpodstyle</a></b>(1), <b><a href="/docs/linux/man/1-troff/">troff</a></b>(1)</p>
<p>The man page documenting the &quot;an&quot; macro set is usually either <b><a href="/docs/linux/man/7-man/">man</a></b>(7) or <b><a href="/docs/linux/man/5-man/">man</a></b>(5) depending on the system.</p>
<p>The current version of this script is always available from its web site at &lt;https://www.eyrie.org/~eagle/software/podlators/&gt;. It is also part of the Perl core distribution as of 5.6.0.</p>

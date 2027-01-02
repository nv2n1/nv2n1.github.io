---
title: "Locale::XGettext(3)"
name: "locale-xgettext"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-xgettext/"
description: "Locale::XGettext – Extract Strings To PO Files"
---

<p>Locale::XGettext – Extract Strings To PO Files</p> <h2>SYNOPSIS</h2>
<pre><code>    use base 'Locale::XGettext';</code></pre><h2>DESCRIPTION</h2>
<p><b>Locale::XGettext</b> is the base class for various string extractors. These string extractors can be used as standalone programs on the command-line or as a module as a part of other software.</p>
<p>See &lt;https://github.com/gflohr/Locale-XGettext&gt; for an overall picture of the software.</p> <h2>USAGE</h2>
<p>This section describes the usage of extractors based on this library. See &quot;SUBCLASSING&quot; and the sections following it for the API documentation!</p>

<pre>    xgettext-LANG [OPTIONS] [INPUTFILE]...
</pre>
<p><b>LANG</b> will be replaced by an identifier for the language that a specific extractor was written for, for example &quot;xgettext-txt&quot; for plain text files or &quot;xgettext-tt2&quot; for templates for the Template Toolkit version 2 (see Template).</p>
<p>By default, string extractors based on this module extract strings from one or more <b>INPUTFILES</b> and write the output to a file &quot;messages.po&quot; if any strings had been found.</p> <h2>OPTIONS</h2>
<p>The command line options are mostly compatible to <i>xgettext</i> from GNU Gettext &lt;https://www.gnu.org/software/gettext/manual/html_node/xgettext-Invocation.html&gt;.</p> <h3>INPUT FILE LOCATION</h3>
<dl> 
<dt><b>INPUTFILE...</b></dt> 
<dd>All non-option arguments are interpreted as input files containing strings to be extracted. If the input file is &quot;-&quot;, standard input is read.</dd> 
<dt><b>-f FILE</b></dt> 
 
<dt><b>--files-from=FILE</b></dt> 
<dd>Read the names of the input files from <b>FILE</b> instead of getting them from the command line. <p><b>Note!</b> Unlike xgettext from GNU Gettext, extractors based on <b>Locale::XGettext</b> accept this option multiple times, so that you can read the list of input files from multiple files.</p> </dd> 
<dt><b>-D DIRECTORY</b></dt> 
 
<dt><b>--directory=DIRECTORY</b></dt> 
<dd>Add <b>DIRECTORY</b> to the list of directories. Source files are searched relative to this list of directories. The resulting .po file will be written relative to the current directory, though.</dd>
</dl> <h3>OUTPUT FILE LOCATION</h3>
<dl> 
<dt><b>-d NAME</b></dt> 
 
<dt><b>--default-domain=NAME</b></dt> 
<dd>Use <b>NAME</b>.po for output (instead of <i>messages.po</i>).</dd> 
<dt><b>-o FILE</b></dt> 
 
<dt><b>--output=FILE</b></dt> 
<dd>Write output to specified <i></i><b><i>FILE</i></b><i></i> (instead of <i></i><b><i>NAME</i></b><i>.po</i> or <i>messages.po</i>).</dd> 
<dt><b>-p DIR</b></dt> 
 
<dt><b>--output-dir=DIR</b></dt> 
<dd>Output files will be placed in directory <b>DIR</b>. <p>If the output file is <b>-</b> or <i>/dev/stdout</i>, the output is written to standard output.</p> </dd>
</dl> <h3>INPUT FILE INTERPRETATION</h3>
<dl> 
<dt><b>--from-code=NAME</b></dt> 
<dd>Specifies the encoding of the input files. This option is needed only if some untranslated message strings or their corresponding comments contain non-ASCII characters. <p>By default the input files are assumed to be in ASCII.</p> <p><b>Note!</b> Some extractors have a fixed input set, UTF-8 most of the times.</p> </dd>
</dl> <h3>OPERATION MODE</h3>
<dl> 
<dt><b>-j</b></dt> 
 
<dt><b>--join-existing</b></dt> 
<dd>Join messages with existing files. This is a shortcut for adding the output file to the list of input files. The output file is read, and then all messages from other input files are added. <p>For obvious reasons, you cannot use this option if output is written to standard output.</p> </dd> 
<dt><b>-x FILE.po</b></dt> 
 
<dt><b>--exclude-file=FILE.po</b></dt> 
<dd>PO entries that are present in <i>FILE.po</i> are not extracted.</dd> 
<dt><b>-c TAG</b></dt> 
 
<dt><b>--add-comments=TAG</b></dt> 
<dd>Place comment blocks starting with <b>TAG</b> in the output if they precede a keyword line.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--add-comments</b></dt> 
<dd>Place all comment blocks that precede a keyword line in the output.</dd>
</dl> <h3>LANGUAGE-SPECIFIC-OPTIONS</h3>
<dl> 
<dt><b>-a</b></dt> 
 
<dt><b>--extract-all</b></dt> 
<dd>Extract <b>all</b> strings, not just the ones marked with keywords. <p><b>Not all extractors support this option!</b></p> </dd> 
<dt><b>-k WORD</b></dt> 
 
<dt><b>--keyword=WORD</b></dt> 
<dd>Use <b>WORD</b> as an additional keyword. <p><b>Not all extractors support this option!</b></p> </dd> 
<dt><b>-k</b></dt> 
 
<dt><b>--keyword</b></dt> 
<dd>Do not use default keywords! If you define your own keywords, you use usually give the option '--keyword' first without an argument to reset the keyword list to empty, and then you give a '--keyword' option for everyt keyword wanted. <p><b>Not all extractors support this option!</b></p> </dd> 
<dt><b>--flag=WORD:ARG:FLAG</b></dt> 
<dd>Original explanation from GNU gettext:</dd>
</dl> 
<p>Specifies additional flags for strings occurring as part of the <i>arg</i>th argument of the function <i>word</i>. The possible flags are the possible format string indicators, such as Xc-formatX, and their negations, such as Xno-c-formatX, possibly prefixed with Xpass-X.</p><p>The meaning of --flag=<i>function:arg:lang-format</i> is that in language <i>lang</i>, the specified <i>function</i> expects as <i>arg</i>th argument a format string. (For those of you familiar with GCC function attributes, --flag=<i>function:arg</i>:c-format is roughly equivalent to the declaration X__attribute__ ((__format__ (__printf__, <i>arg</i>, ...)))X attached to <i>function</i> in a C source file.) For example, if you use the XerrorX function from GNU libc, you can specify its behaviour through --flag=error:3:c-format. The effect of this specification is that xgettext will mark as format strings all gettext invocations that occur as <i>arg</i>th argument of <i>function</i>. This is useful when such strings contain no format string directives: together with the checks done by Xmsgfmt -cX it will ensure that translators cannot accidentally use format string directives that would lead to a crash at runtime.</p>
<p>The meaning of --flag=<i>function:arg</i>:pass-<i>lang</i>-format is that in language <i>lang</i>, if the <i>function</i> call occurs in a position that must yield a format string, then its <i>arg</i>th argument must yield a format string of the same type as well. (If you know GCC function attributes, the --flag=<i>function:arg</i>:pass-c-format option is roughly equivalent to the declaration X__attribute__ ((__format_arg__ (<i>arg</i>)))X attached to function in a C source file.) For example, if you use the X_X shortcut for the gettext function, you should use --flag=_:1:pass-c-format. The effect of this specification is that xgettext will propagate a format string requirement for a _(&quot;string&quot;) call to its first argument, the literal &quot;string&quot;, and thus mark it as a format string. This is useful when such strings contain no format string directives: together with the checks done by Xmsgfmt -cX it will ensure that translators cannot accidentally use format string directives that would lead to a crash at runtime.</p> <p>Note that <b>Locale::XGettext</b> ignores the prefix <i>pass-</i> and therefore most extractors based on <b>Locale::XGettext</b> will also ignore it.</p> <p>Individual extractors may define more language-specific options.</p> <h3>Output Details</h3>
<dl> 
<dt><b>--force-po</b></dt> 
<dd>Write PO file even if empty. Normally, empty PO files are not written, and existing output files are not overwritten if they would be empty.</dd> 
<dt><b>--no-location</b></dt> 
<dd>Do not write '#: filename:line' lines into the output PO files.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--add-location</b></dt> 
<dd>Generate '#: filename:line' lines in the output PO files. This is the default.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--sort-output</b></dt> 
<dd>Sort output entries alphanumerically.</dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--sort-by-file</b></dt> 
<dd>Sort output entries by source file location.</dd> 
<dt><b>--omit-header</b></dt> 
<dd>Do not write header with meta information. The meta information is normally included as the &quot;translation&quot; for the empty string. <p>If you want to hava a translation for an empty string you should also consider using message contexts.</p> </dd> 
<dt><b>--copyright-holder=STRING</b></dt> 
<dd>Set the copyright holder to <b>STRING</b> in the output PO file.</dd> 
<dt><b>--foreign-user</b></dt> 
<dd>Omit FSF copyright in output for foreign user.</dd> 
<dt><b>--package-name=PACKAGE</b></dt> 
<dd>Set package name in output</dd> 
<dt><b>--package-version=VERSION</b></dt> 
<dd>Set package version in output.</dd> 
<dt><b>--msgid-bugs-address=EMAIL@ADDRESS</b></dt> 
<dd>Set report address for msgid bugs.</dd> 
<dt><b>-m[STRING]</b></dt> 
 
<dt><b>--msgstr-prefix[=STRING]</b></dt> 
<dd>Use STRING or &quot;&quot; as prefix for msgstr values.</dd> 
<dt><b>-M[STRING]</b></dt> 
 
<dt><b>--msgstr-suffix[=STRING]</b></dt> 
<dd>Use STRING or &quot;&quot; as suffix for msgstr values.</dd>
</dl> <h3>INFORMATIVE OUTPUT</h3>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>Writing a complete extractor script in Perl with <b>Locale::XGettext</b> is as simple as:</p>

<pre>    #! /usr/bin/env perl
    use Locale::Messages qw(setlocale LC_MESSAGES);
    use Locale::TextDomain qw(YOURTEXTDOMAIN);
    use Locale::XGettext::YOURSUBCLASS;
    Locale::Messages::setlocale(LC_MESSAGES, &quot;&quot;);
    Locale::XGettext::YOURSUBCLASS-&gt;newFromArgv(\@ARGV)-&gt;run-&gt;output;
</pre>
<p>Writing the extractor class is also trivial:</p>

<pre>    package Locale::XGettext::YOURSUBCLASS;
    use base 'Locale::XGettext';
    sub readFile {
        my ($self, $filename) = @_;
        foreach my $found (search_for_strings_in $filename) {
            $self-&gt;addEntry({
                msgid =&gt; $found-&gt;{string},
                # More possible fields following, see 
                # addEntry() below!
            }, $found-&gt;{possible_comment});
        }
        # The return value is actually ignored.
        return $self;
    }
</pre>
<p>All the heavy lifting happens in the method <b></b><b>readFile()</b><b></b> that you have to implement yourself. All other methods are optional.</p>
<p>See the section &quot;METHODS&quot; below for information on how to additionally modify the behavior your extractor.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new </b><b>$OPTIONS</b><b>, </b><b>@FILES</b><b></b></dt> 
<dd><b>OPTIONS</b> is a hash reference containing the above command-line options but with every hyphen replaced by an underscore. You should normally not use this constructor!</dd> 
<dt><b>newFromArgv </b><b>$ARGV</b><b></b></dt> 
<dd><b>ARGV</b> is a reference to a an array of command-line arguments that is passed verbatim to <b>Getopt::Long::GetOptionsFromArray</b>. After processing all options and arguments, the constructor <b></b><b>new()</b><b></b> above is then invoked with the cooked command-line arguments. <p>This is the constructor that you should normally use in custom extractors that you write.</p> </dd>
</dl> <h2>METHODS</h2>
<p><b>Locale::XGettext</b> is an abstract base class. All public methods may be overridden by subclassed extractors.</p>
<dl> 
<dt><b>readFile FILENAME</b></dt> 
<dd>You have to implement this method yourself. In it, read <b>FILENAME</b>, extract all relevant entries, and call <b></b><b>addEntry()</b><b></b> for each entry found. <p>The method is not invoked for filenames ending in &quot;.po&quot; or &quot;.pot&quot;! For those files, <b></b><b>readPO()</b><b></b> is invoked instead.</p> <p>This method is the only one that you have to implement!</p> </dd> 
<dt><b>addEntry ENTRY[, COMMENT]</b></dt> 
<dd>You should invoke this method for every entry found. <p><b>COMMENT</b> is an optional comment that you may have extracted along with the message. Note that <b></b><b>addEntry()</b><b></b> checks whether this comment should make it into the output. Therefore, just pass any comment that you have found preceding the keyword.</p> <p><b>ENTRY</b> should be a reference to a hash with these possible keys:</p> </dd>
</dl> <dl> 
<dt><b>msgid</b></dt> 
<dd>The entry's message id.</dd> 
<dt><b>msgid_plural</b></dt> 
<dd>A possible plural form.</dd> 
<dt><b>msgctxt</b></dt> 
<dd>A possible message context.</dd> 
<dt><b>reference</b></dt> 
<dd>A source reference in the form &quot;FILENAME: LINENO&quot;.</dd> 
<dt><b>flags</b></dt> 
<dd>Set a flag for this entry, for example &quot;perl-brace-format&quot; or &quot;no-perl-brace-format&quot;. You can comma-separate multiple flags.</dd> 
<dt><b>keyword</b></dt> 
<dd>The keyword that triggered the entry. If you set this property and the keyword definition contained an automatic comment, the comment will be added. You can try this out like this:  <pre>    xgettext-my.pl --keyword=greet:1,'&quot;Hello, world!&quot;'
    </pre> <p>If you set <b>keyword</b> to &quot;greet&quot;, the comment &quot;Hello, world&quot; will be added. Note that the &quot;double quotes&quot; are part of the command-line argument!</p> <p>Likewise, if &quot;--flag&quot; was specified on the command-line or the extractor ships with default flags, entries matching the flag definition will automatically have this flag.</p> <p>You can try this out with:</p>  <pre>    xgettext-my.pl --keyword=&quot;greet:1&quot; --flag=greet:1:hello-format
    </pre> <p>Now all PO entries for the keyword &quot;greet&quot; will have the flag &quot;hello-format&quot;</p> </dd> 
<dt><b>fuzzy</b></dt> 
<dd>True if the entry is fuzzy. There is no reason to use this in string extractors because they typically product .pot files without translations.</dd> 
<dt><b>automatic</b></dt> 
<dd>Sets an automatic comment, not recommended. Rather set the keyword (see above) and let <b>Locale::XGettext</b> set the comment as appropriate.</dd>
</dl> <p>Instead of a hash you can currently also pass a <b>Locale::PO</b> object. This may no longer be supported in the future. Do not use!</p> <dl> 
<dt><b>keywords</b></dt> 
<dd>Return a hash reference with all keyword definitions as Locale::XGettext::Util::Keyword objects.</dd> 
<dt><b>keywordOptionStrings</b></dt> 
<dd>Return a reference to an array with all keyword definitions as option strings suitable for the command-line option &quot;--keyword&quot;.</dd> 
<dt><b>flags</b></dt> 
<dd>Return an array reference with all flag definitions as Locale::XGettext::Util::Flag objects.</dd> 
<dt><b>flagOptionStrings</b></dt> 
<dd>Return a reference to an array with all flag definitions as option strings suitable for the command-line option &quot;--flag&quot;.</dd> 
<dt><b>options</b></dt> 
<dd>Get all command-line options as a hash reference.</dd> 
<dt><b>option OPTION</b></dt> 
<dd>Get the value for command line option <b>OPTION</b>.</dd> 
<dt><b>setOption OPTION, VALUE</b></dt> 
<dd>Set the value for command line option <b>OPTION</b> to <b>VALUE</b>.</dd> 
<dt><b>languageSpecificOptions</b></dt> 
<dd>The default representation returns nothing. <p>Your own implementation can return an reference to an array of arrays, each of them containing one option specification consisting of four items:</p> </dd>
</dl> <ul> <li>The option specification for <b>Getopt::Long</b>(3pm), for example &quot;f|filename=s&quot; for an option expecting a mandatory string argument.</li> <li>The name of the option. This is what gets passed to <b>option()</b> above. It should generally be the long option name with hyphens converted to underscores.</li> <li>The option description for the usage information, for example &quot;-f, --files=STRING&quot; for options taking arguments or something like &quot; --verbose&quot; for long-only options. This is printed in the left column, when you invoke your extractor with &quot;--help&quot;.</li> <li>The description of this option. This is printed in the right column, when you invoke your extractor with &quot;--help&quot;.</li>
</ul> 
<dl> 
<dt><b>printLanguageSpecificOptions</b></dt> 
<dd>Prints all language-specific options to standard output, calls <b>languageSpecificOptions()</b> internally. This is used for the output for the option &quot;--help&quot;.</dd> 
<dt><b>fileInformation</b></dt> 
<dd>Returns nothing by default. You can return a string describing the expected input format, when invoked with &quot;--help&quot;.</dd> 
<dt><b>versionInformation</b></dt> 
<dd>Returns nothing by default. You can return a string that is printed, when invoked with &quot;--version&quot;.</dd> 
<dt><b>bugTrackingAddress</b></dt> 
<dd>Returns nothing by default. You can return a string describing the bug tracking address, when invoked with &quot;--help&quot;.</dd> 
<dt><b>canExtractAll</b></dt> 
<dd>Returns false by default. Return a truthy value if your extractor supports the option &quot;--extract-all&quot;.</dd> 
<dt><b>canKeywords</b></dt> 
<dd>Returns true by default. Return a false value if your extractor does not support the option &quot;--keyword&quot;.</dd> 
<dt><b>canFlags</b></dt> 
<dd>Returns true by default. Return a false value if your extractor does not support the option &quot;--flag&quot;.</dd> 
<dt><b>needInputFiles</b></dt> 
<dd>Returns true by default. Return a false value if your extractor does not support input from files. In this case you should implement <b>readFromNonFiles()</b>.</dd> 
<dt><b>programName</b></dt> 
<dd>Return the name of the program for usage and help information. Defaults to just $0 but you can return another value here.</dd> 
<dt><b>run</b></dt> 
<dd>Runs the extractor once. The default implementation scans all input sources for translatable strings and collects them.</dd> 
<dt><b>output</b></dt> 
<dd>Print the output as a PO file to the specified output location.</dd> 
<dt><b>extractFromNonFiles</b></dt> 
<dd>This method is invoked after all input files have been processed. The default implementation does nothing. You may use the method for extracting strings from additional sources like a database.</dd> 
<dt><b>resolveFilename FILENAME</b></dt> 
<dd>Given an input filename <b>FILENAME</b> the method returns the absolute location of the file. The default implementation honors the option &quot;-D, --directory&quot;.</dd> 
<dt><b>defaultKeywords</b></dt> 
<dd>Returns a reference to an empty array. <p>Subclasses may return a reference to an array with default keyword definitions for the specific language. The default keywords (actually just a subset for it) for the language C would look like this (expressed in JSON):</p>  <pre>    [
        &quot;gettext:1&quot;,
        &quot;ngettext:1,2&quot;,
        &quot;pgettext:1c,2&quot;,
        &quot;npgettext:1c,2,3&quot;
    ]
    </pre> <p>See above the description of the command-line option &quot;--keyword&quot; for more information about the meaning of these strings.</p> </dd> 
<dt><b>defaultFlags</b></dt> 
<dd>Returns a reference to an empty array. <p>Subclasses may return a reference to an array with default flag specifications for the specific language. An example may look like this (expressed in JSON):</p>  <pre>    [
        &quot;gettextx:1:perl-brace-format&quot;,
        &quot;ngettextx:1:perl-brace-format&quot;,
        &quot;ngettextx:2:perl-brace-format&quot;,
    ]
    </pre> <p>We assume that &quot;<b>gettextx()</b>&quot; and &quot;<b>gettextx()</b> are keywords for the language in question. The above default flag definition would mean that in all invocations of the function &quot;<b>gettextx()</b>&quot;, the 1st argument would get the flag &quot;perl-brace-format&quot;. In all invocations of &quot;<b>ngettextx()</b>&quot;, the 1st and 2nd argument would get the flag &quot;perl-brace-format&quot;.</p> <p>You can prefix the format with &quot;no-&quot; which tells the GNU gettext tools that the particular never uses that format.</p> <p>You can additionally prefix the format with &quot;pass-&quot; but this is ignored by Locale::XGettext. If you want to implemnt the GNU xgettext behavior for the &quot;pass-&quot; prefix, you have to implement it yourself in your extractor.</p> </dd> 
<dt><b>recodeEntry ENTRY</b></dt> 
<dd>Gets invoked for every PO entry but <i>after</i> it has been promoted to a <b></b><b>Locale::PO</b><b>(3pm)</b> object. The implementation of this method is likely to be changed in the future. <p>Do not use!</p> </dd> 
<dt><b>readPO FILENAME</b></dt> 
<dd>Reads <b>FILENAME</b> as .po or .pot file. There is no reason why you should override or invoke this method.</dd> 
<dt><b>po</b></dt> 
<dd>Returns a list of PO entries represented by hash references. Do not use or override this method!</dd> 
<dt><b>printLanguageSpecificUsage</b></dt> 
<dd>Prints the help for language-specific options. Override it, if you are not happy with the formatting.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2017 Guido Flohr &lt;guido.flohr@cantanea.com&gt;, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>Getopt::Long, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1), perl</p>

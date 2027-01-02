---
title: "bibclean(1)"
name: "bibclean"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibclean/"
description: "bibclean – prettyprint and syntax check BibTeX and Scribe bibliography data base files"
---

<p>bibclean – prettyprint and syntax check BibTeX and Scribe bibliography data base files</p> <h2>SYNOPSIS</h2>
<p>bibclean [ -author ] [ -copyleft ] [ -copyright ] [ -error-log filename ] [ -help ] [ '-?' ] [ -init-file filename ] [ -ISBN-file filename ] [ -keyword-file filename ] [ -max-width nnn ] [ -[no-]align-equals ] [ -[no-]brace-protect ] [ -[no-]check-values ] [ -[no-]debug-match-failures ] [ -[no-]delete-empty-values ] [ -[no-]file-position ] [ -[no-]fix-accents ] [ -[no-]fix-braces ] [ -[no-]fix-degrees ] [ -[no-]fix-font-changes ] [ -[no-]fix-initials ] [ -[no-]fix-math ] [ -[no-]fix-names ] [ -[no-]German-style ] [ -[no-]keep-linebreaks ] [ -[no-]keep-parbreaks ] [ -[no-]keep-preamble-spaces ] [ -[no-]keep-spaces ] [ -[no-]keep-string-spaces ] [ -[no-]parbreaks ] [ -[no-]prettyprint ] [ -[no-]print-ISBN-table ] [ -[no-]print-keyword-table ] [ -[no-]print-patterns ] [ -[no-]quiet ] [ -[no-]read-init-files ] [ -[no-]remove-OPT-prefixes ] [ -[no-]scribe ] [ -[no-]trace-file-opening ] [ -[no-]warnings ] [ -output-file filename ] [ -version ] &lt;infile or bibfile1 bibfile2 bibfile3 ... &gt;outfile</p><p>All options can be abbreviated to a unique leading prefix.</p><p>An explicit file name of ``-'' represents standard input; it is assumed if no input files are specified.</p><p>On VAX VMS and IBM PC DOS, the leading ``-'' on option names may be replaced by a slash, ``/''; however, the ``-'' option prefix is always recognized.</p><h2>DESCRIPTION</h2>
<p><b>bibclean</b> prettyprints input BibTeX files to <i>stdout</i>, or to a user-specified file, and checks the brace balance and bibliography entry syntax as well. It can be used to detect problems in BibTeX files that sometimes confuse even BibTeX itself, and importantly, can be used to normalize the appearance of collections of BibTeX files.</p>
<p>Here is a summary of the formatting actions:</p>
<dl> 
<dt>•</dt> 
<dd>BibTeX items are formatted into a consistent structure with one <i>field = &quot;value&quot;</i> pair per line, and the initial @ and trailing right brace in column 1.</dd> 
<dt>•</dt> 
<dd>Tabs are expanded into blank strings; their use is discouraged because they inhibit portability, and can suffer corruption in electronic mail.</dd> 
<dt>•</dt> 
<dd>Long string values are split at a blank and continued onto the next line with leading indentation.</dd> 
<dt>•</dt> 
<dd>A single blank line separates adjacent bibliography entries.</dd> 
<dt>•</dt> 
<dd>Text outside BibTeX entries is passed through verbatim.</dd> 
<dt>•</dt> 
<dd>Outer parentheses around entries are converted to braces.</dd> 
<dt>•</dt> 
<dd>Personal names in <i>author</i> and <i>editor</i> field values are normalized to the form ``P. D. Q. Bach'', from ``P.D.Q. Bach'' and ``Bach, P.D.Q.''.</dd> 
<dt>•</dt> 
<dd>Hyphen sequences in page numbers are converted to en-dashes.</dd> 
<dt>•</dt> 
<dd>Month values are converted to standard BibTeX string abbreviations.</dd> 
<dt>•</dt> 
<dd>In titles, sequences of upper-case characters at brace level zero are braced to protect them from being converted to lower-case letters by some bibliography styles.</dd> 
<dt>•</dt> 
<dd>CODEN, ISBN (International Standard Book Number) and ISSN (International Standard Serial Number) entry values are examined to verify the checksums of each listed number, and correct ISBN hyphenation is automatically supplied.</dd>
</dl>
<p>The standardized format of the output of <b>bibclean</b> facilitates the later application of simple filters, such as <b>bibcheck</b>(1), <b>bibdup</b>(1), <b>bibextract</b>(1), <b>bibindex</b>(1), <b>bibjoin</b>(1), <b>biblabel</b>(1), <b>biblook</b>(1), <b>biborder</b>(1), <b>bibsort</b>(1), <b>citefind</b>(1), and <b>citetags</b>(1), to process the text, and also is the one expected by the GNU Emacs BibTeX support functions.</p> <h2>OPTIONS</h2>
<p>Command-line switches may be abbreviated to a unique leading prefix, and letter case is <i>not</i> significant. All options are parsed before any input bibliography files are read, no matter what their order on the command line. Options that correspond to a yes/no setting of a flag have a form with a prefix &quot;no-&quot; to set the flag to <i>no</i>. For such options, the last setting determines the flag value used. That is significant when options are also specified in initialization files (see the <b>INITIALIZATION FILES</b> manual section).</p>
<p>The leading hyphen that distinguishes an option from a filename may be doubled, for compatibility with GNU and POSIX conventions. Thus, <b>-author</b> and <b>--author</b> are equivalent.</p>
<p>To avoid confusion with options, if a filename begins with a hyphen, it must be disguised by a leading absolute or relative directory path, e.g., <i>/tmp/-foo.bib</i> or <i>./-foo.bib</i>.</p>
<dl> 
<dt><b>-author</b></dt> 
<dd>Display an author credit on the standard error unit, <i>stderr</i>, and then terminate with a success return code. Sometimes an executable program is separated from its documentation and source code; this option provides a way to recover from that.</dd> 
<dt><b>-copyleft</b></dt> 
<dd>Display copyright information on the standard error unit, <i>stderr</i>, and then terminate with a success return code.</dd> 
<dt><b>-copyright</b></dt> 
<dd>Display copyright information on the standard error unit, <i>stderr</i>, and then terminate with a success return code.</dd> 
<dt><b>-error-log</b><i> filename</i></dt> 
<dd>Redirect <i>stderr</i> to the indicated file, which then contains all of the error and warning messages. This option is provided for those systems that have difficulty redirecting <i>stderr</i>.</dd> 
<dt><b>-help</b> or <b>-?</b></dt> 
<dd>Display a help message on <i>stderr</i>, giving a usage description, similar to this section of the manual pages, and then terminate with a success return code.</dd> 
<dt><b>-ISBN-file</b><i> filename</i></dt> 
<dd>Provide an explicit ISBN-range initialization file. It is processed <i>after</i> any system-wide and job-wide ISBN initialization files found on the <b>PATH</b> (for VAX VMS, <b>SYS$SYSTEM</b>) and <b>BIBINPUTS</b> search paths, respectively, and may override them. The ISBN initialization file name can be changed at compile time, or at run time through a setting of the environment variable <b>BIBCLEANISBN</b>, but defaults to <i>.bibclean.isbn</i> on UNIX, and <i>bibclean.isb</i> elsewhere. For further details, see the <b>ISBN INITIALIZATION FILES</b> manual section.</dd> 
<dt><b>-init-file</b><i> filename</i></dt> 
<dd>Provide an explicit value pattern initialization file. It is processed <i>after</i> any system-wide and job-wide initialization files found on the <b>PATH</b> (for VAX VMS, <b>SYS$SYSTEM</b>) and <b>BIBINPUTS</b> search paths, respectively, and may override them. It in turn may be overridden by a subsequent file-specific initialization file. The initialization file name can be changed at compile time, or at run time through a setting of the environment variable <b>BIBCLEANINI</b>, but defaults to <i>.bibcleanrc</i> on UNIX, and to <i>bibclean.ini</i> elsewhere. For further details, see the <b>INITIALIZATION FILES</b> manual section.</dd> 
<dt><b>-keyword-file</b><i> filename</i></dt> 
<dd>Provide an explicit keyword initialization file. It is processed <i>after</i> any system-wide and job-wide keyword initialization files found on the <b>PATH</b> (for VAX VMS, <b>SYS$SYSTEM</b>) and <b>BIBINPUTS</b> search paths, respectively, and may override them. The keyword initialization file name can be changed at compile time, or at run time through a setting of the environment variable <b>BIBCLEANKEY</b>, but defaults to <i>.bibclean.key</i> on UNIX, and <i>bibclean.key</i> elsewhere. For further details, see the <b>KEYWORD INITIALIZATION FILES</b> manual section.</dd> 
<dt><b>-max-width</b><i> nnn</i></dt> 
<dd><b>bibclean</b> normally limits output line widths to 72 characters, and in the interests of consistency, that value should not be changed. Occasionally, special-purpose applications may require different maximum line widths, so this option provides that capability. The number following the option name can be specified in decimal, octal (starting with 0), or hexadecimal (starting with 0x). A zero or negative value is interpreted to mean unlimited, so <b>-max-width</b><i> 0</i> can be used to ensure that each field/value pair appears on a single line.</dd>
<dd>When <b>-no-prettyprint</b> requests <b>bibclean</b> to act as a lexical analyzer, the default line width is unlimited, unless overridden by this option.</dd> 
 
<dd>When <b>bibclean</b> is prettyprinting, line wrapping is done only at a space. Consequently, a long non-blank character sequence may result in the output exceeding the requested line width.</dd> 
 
<dd>When <b>bibclean</b> is lexing, line wrapping is done by inserting a backslash-newline pair when the specified maximum is reached, so no line length ever exceeds the maximum.</dd></dl>
<dl> 
<dt><b>-[no-]align-equals</b></dt> 
<dd>With the positive form, align the equals sign in key/value assignments at the same column, separated by a single space from the value string. Otherwise, the equals sign follows the key, separated by a single space. Default: <i>no</i>.</dd> 
<dt><b>-[no-]brace-protect</b></dt> 
<dd>Protect uppercase and mixedcase words at brace-level zero with braces to prevent downcasing by some BibTeX styles. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]check-values</b></dt> 
<dd>With the positive form, apply heuristic pattern matching to field values in order to detect possible errors (e.g., ``<i>year = &quot;192&quot;</i>'' instead of ``<i>year = &quot;1992&quot;</i>''), and issue warnings when unexpected patterns are found.</dd>
<dd>That checking is usually beneficial, but if it produces too many bogus warnings for a particular bibliography file, you can disable it with the negative form of this option. Default: <i>yes</i>.</dd></dl>
<dl> 
<dt><b>-[no-]debug-match-failures</b></dt> 
<dd>With the positive form, print out a warning when a value pattern fails to match a value string.</dd>
<dd>That is helpful in debugging new patterns, but because the output can be voluminous, you should use this option only with small test files, and initialization files that eliminate all patterns apart from the ones that you are testing. Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]delete-empty-values</b></dt> 
<dd>With the positive form, remove all field/value pairs for which the value is an empty string. That is helpful in cleaning up bibliographies generated from text editor templates. Compare this option with <b>-[no-]remove-OPT-prefixes</b> described below. Default: <i>no</i>.</dd> 
<dt><b>-[no-]file-position</b></dt> 
<dd>With the positive form, give detailed file position information in warning and error messages. Default: <i>no</i>.</dd> 
<dt><b>-[no-]fix-accents</b></dt> 
<dd>With the positive form, normalize TeX accents in annotes, authors, booktitles, editors, notes, remarks, and titles. Default: <i>no</i>.</dd> 
<dt><b>-[no-]fix-braces</b></dt> 
<dd>With the positive form, normalize bracing in annotes, authors, booktitles, editors, notes, remarks, and titles, by removing unnecessary levels of braces. Default: <i>no</i>.</dd> 
<dt><b>-[no-]fix-degrees</b></dt> 
<dd>With the positive form, remove spaces in author/editor fields inside braces after letter-ending periods. That makes reductions from <i>J. J. {Thomson, M. A., F. R. S.}</i>, <i>Frederick {Soddy, B. A. (Oxon.)}</i>, and <i>John A. {Cable, M. A., M. Ed., Dipl. Deutsch (Marburg), A. L. C. M.}</i> to <b>J. J. {Thomson, M.A., F.R.S.}</b>, <b>Frederick {Soddy, B.A. (Oxon.)}</b>, and <b>John A. {Cable, M.A., M.Ed., Dipl.Deutsch (Marburg), A.L.C.M.}</b>, respectively.</dd>
<dd>In journals in the humanities and history of science, as well as in some scientific journals until well into the 20th Century, academic, honorary, and professional titles and degrees are commonly attached to personal names. Even though modern publishing practice avoids such decorations, for accuracy, bibliography entries should preferably retain them. Journal typographical practice generally follows the reductions described here.</dd></dl>
<dl> 
<dt><b>-[no-]fix-font-changes</b></dt> 
<dd>With the positive form, supply an additional brace level around font changes in titles to protect against downcasing by some BibTeX styles. Font changes that already have more than one level of braces are not modified.</dd>
<dd>For example, if a title contains the Latin phrase <i>{\em Dictyostelium discoideum}</i> or <i>{\em {D}ictyostelium discoideum}</i>, then downcasing incorrectly converts the phrase to lower-case letters. Most BibTeX users are surprised that bracing the initial letters does not prevent the downcase action. The correct coding is <i>{{\em Dictyostelium discoideum}}</i>. However, there are also legitimate cases where an extra level of bracing wrongly protects from downcasing. Consequently, <b>bibclean</b> normally does <i>not</i> supply an extra level of braces, but if you have a bibliography where the extra braces are routinely missing, you can use this option to supply them.</dd> 
 
<dd>If you think that you need this option, it is <i>strongly</i> recommended that you apply <b>bibclean</b> to your bibliography file with and without <b>-fix-font-changes</b>, then compare the two output files to ensure that extra braces are not being supplied in titles where they should not be present. You must decide which of the two output files is the better choice, then repair the incorrect title bracing by hand.</dd> 
 
<dd>Because font changes in titles are uncommon, except for cases of the type that this option is designed to correct, it should do more good than harm. Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]fix-initials</b></dt> 
<dd>With the positive form, insert a space after a period following author initials. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]fix-math</b></dt> 
<dd>With the positive form, improve readability of math mode in titles by inserting spaces around operators, deleting other unnecessary space, and removing braces around single-character subscripts and superscripts. Default: <i>no</i>.</dd> 
<dt><b>-[no-]fix-names</b></dt> 
<dd>With the positive form, reorder <i>author</i> and <i>editor</i> name lists to remove commas at brace level zero, placing first names or initials before last names. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]German-style</b></dt> 
<dd>With the positive form, interpret quote characters [&quot;] inside <i>braced</i> value strings at brace level 1 according to the conventions of the TeX style file <i>german.sty</i>, which overloads quote to simplify input and representation of German umlaut accents, sharp-s (es-zet), ligature separators, invisible hyphens, raised/lowered quotes, French guillemets, and discretionary hyphens. Recognized character combinations are braced to prevent BibTeX from interpreting the quote as a string delimiter.</dd>
<dd>Quoted strings receive no special handling from this option, and because German nouns in titles must anyway be protected from the downcasing operation of most BibTeX bibliography styles, German value strings that use the overloaded quote character can always be entered in the form &quot;{...}&quot;, without the need to specify this option at all.</dd> 
 
<dd>Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]keep-linebreaks</b></dt> 
<dd>Normally, line breaks inside value strings are collapsed into a single space, so that long value strings can later be broken to provide lines of reasonable length.</dd>
<dd>With the positive form, linebreaks are preserved in value strings. If <b>-max-width</b> is set to zero, this preserves the original line breaks. Spacing <i>outside</i> value strings remains under <b>bibclean</b>'s control, and is not affected by this option.</dd> 
 
<dd>Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]keep-parbreaks</b></dt> 
<dd>With the positive form, preserve paragraph breaks (either formfeeds, or lines containing only spaces) in value strings. Normally, paragraph breaks are collapsed into a single space. Spacing <i>outside</i> value strings remains under <b>bibclean</b>'s control, and is not affected by this option. Default: <i>no</i>.</dd> 
<dt><b>-[no-]keep-preamble-spaces</b></dt> 
<dd>With the positive form, preserve all whitespace in @Preamble{...} entries. Default: <i>no</i>.</dd> 
<dt><b>-[no-]keep-spaces</b></dt> 
<dd>With the positive form, preserve all spaces in value strings. Normally, multiple spaces are collapsed into a single space. This option can be used together with <b>-keep-linebreaks</b>, <b>-keep-parbreaks</b>, and <b>-max-width</b><i> 0</i> to preserve the form of value strings while still providing syntax and value checking. Spacing <i>outside</i> value strings remains under <b>bibclean</b>'s control, and is not affected by this option. Default: <i>no</i>.</dd> 
<dt><b>-[no-]keep-string-spaces</b></dt> 
<dd>With the positive form, preserve all whitespace in @String{...} entries. Default: <i>no</i>.</dd> 
<dt><b>-[no-]parbreaks</b></dt> 
<dd>With the negative form, a paragraph break (either a formfeed, or a line containing only spaces) is not permitted in value strings, or between field/value pairs. That may be useful to quickly trap runaway strings arising from mismatched delimiters. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]prettyprint</b></dt> 
<dd>Normally, <b>bibclean</b> functions as a prettyprinter. However, with the negative form of this option, it acts as a lexical analyzer instead, producing a stream of lexical tokens. See the <b>LEXICAL ANALYSIS</b> manual section for further details. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]print-ISBN-table</b></dt> 
<dd>With the positive form, print the ISBN-range table on <i>stderr</i>, then terminate with a success return code.</dd>
<dd>That action is taken after all command-line options are processed, and before any input files are read (other than those that are values of command-line options).</dd> 
 
<dd>The format of the output ISBN-range table is acceptable for input as an ISBN initialization file (see the <b>ISBN INITIALIZATION FILES</b> manual section). Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]print-keyword-table</b></dt> 
<dd>With the positive form, print the keyword initialization table on <i>stderr</i>, then terminate with a success return code.</dd>
<dd>That action is taken after all command-line options are processed, and before any input files are read (other than those that are values of command-line options).</dd> 
 
<dd>The format of the output table is acceptable for input as a keyword initialization file (see the <b>KEYWORD INITIALIZATION FILES</b> manual section). Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]print-patterns</b></dt> 
<dd>With the positive form, print the value patterns read from initialization files as they are added to internal tables. Use this option to check newly-added patterns, or to see what patterns are being used.</dd>
<dd>When <b>bibclean</b> is compiled with native pattern-matching code (the default), those patterns are the ones that are used in checking value strings for valid syntax, and all of them are specified in initialization files, rather than hard-coded into the program. For further details, see the <b>INITIALIZATION FILES</b> manual section. Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]quiet</b></dt> 
<dd>This option is the opposite of <b>-[no-]warning</b>; it exists for user convenience, and for compatibility with other programs that use <b>-q</b>  for quiet operation, without warning messages.</dd> 
<dt><b>-[no-]read-init-files</b></dt> 
<dd>With the negative form, suppress loading of system-, user-, and file-specific initialization files. Initializations then come <i>only</i> from those files explicitly given by <b>-init-file</b><i> filename</i> options. Default: <i>yes</i>.</dd> 
<dt><b>-[no-]remove-OPT-prefixes</b></dt> 
<dd>With the positive form, remove the ``OPT'' prefix from each field name where the corresponding value is <i>not</i> an empty string. The prefix ``OPT'' must be entirely in upper-case to be recognized.</dd>
<dd>This option is for bibliographies generated with the help of the GNU Emacs BibTeX editing support, which generates templates with optional fields identified by the ``OPT'' prefix. Although the function <i>M-x bibtex-remove-OPT</i> normally bound to the keystrokes <i>C-c C-o</i> does the job, users often forget, with the result that BibTeX does not recognize the field name, and ignores the value string. Compare this option with <b>-[no-]delete-empty-values</b> described above. Default: <i>no</i>.</dd></dl>
<dl> 
<dt><b>-[no-]scribe</b></dt> 
<dd>With the positive form, accept input syntax conforming to the Scribe document system. The output is converted to conform to BibTeX syntax. See the <b>SCRIBE BIBLIOGRAPHY FORMAT</b> manual section for further details. Default: <i>no</i>.</dd> 
<dt><b>-[no-]trace-file-opening</b></dt> 
<dd>With the positive form, record in the error log file the names of all files that <b>bibclean</b> attempts to open. Use this option to identify where initialization files are located. Default: <i>no</i>.</dd> 
<dt><b>-[no-]warnings</b></dt> 
<dd>With the positive form, allow all warning messages. The negative form is <i>not</i> recommended because it may mask problems that should be repaired. Default: <i>yes</i>.</dd> 
<dt><b>-output-file</b><i> filename</i></dt> 
<dd>Supply an alternate output file to replace <i>stdout</i>. If the filename cannot be opened for output, execution terminates immediately with a nonzero exit code.</dd> 
<dt><b>-version</b></dt> 
<dd>Display the program version number on <i>stderr</i>, and then terminate with a success return code. That includes an indication of who compiled the program, the host name on which it was compiled, the time of compilation, and the type of string-value matching code selected, when that information is available to the compiler.</dd>
</dl> <h2>ERROR RECOVERY AND WARNINGS</h2>
<p>When <b>bibclean</b> detects an error, it issues an error message to both <i>stderr</i> and <i>stdout</i>. That way, the user is clearly notified, and the output bibliography also contains the message at the point of error.</p>
<p>Error messages begin with a distinctive pair of queries, ??, beginning in column 1, followed by the input file name and line number. If the <b>-file-position</b> option was specified, they also contain the input and output positions of the current file, entry, and value. Each position includes the file byte number, the line number, and the column number. In the event of a runaway string argument, the entry and value positions should precisely pinpoint the erroneous bibliography entry, and the file positions indicate where it was detected, which may be rather later in the files.</p>
<p>Warning messages identify possible problems, and are therefore sent only to <i>stderr</i>, and not to <i>stdout</i>, so they never appear in the output file. They are identified by a distinctive pair of percents, %%, beginning in column 1, and as with error messages, may be followed by file position messages if the <b>-file-position</b> option was specified.</p>
<p>For convenience, the first line of each error and warning message sent to <i>stderr</i> is formatted according to the expectations of the GNU Emacs <i>next-error</i> command. You can invoke <b>bibclean</b> with the Emacs <i>M-x compile&lt;RET&gt;bibclean filename.bib &gt;filename.new</i> command, then use the <i>next-error</i> command, normally bound to <i>C-x `</i> (that's a grave, or back, accent), to move to the location of the error in the input file.</p>
<p>If error messages are ignored, and left in the output bibliography file, they precipitates an error when the bibliography is next processed with BibTeX.</p>
<p>After issuing an error message, <b>bibclean</b> then resynchronizes its input by copying it verbatim to <i>stdout</i> until a new bibliography entry is recognized on a line in which the first non-blank character is an at-sign (@). That ensures that nothing is lost from the input file(s), allowing corrections to be made in either the input or the output files. However, if <b>bibclean</b> detects an internal error in its data structures, it terminates abruptly without further input or output processing; that kind of error should never happen, and if it does, it should be reported immediately to the author of the program. Errors in initialization files, and running out of dynamic memory, also immediately terminate <b>bibclean</b>.</p> <h2>SEARCH PATHS</h2>
<p>Versions of <b>bibclean</b> before 3.00 found some of their initialization files in the same directory as the executable program. That design choice means that those files can be copied anywhere in the file system, and still be found at run time. Some software distributions, however, prefer to follow the model where initialization and other related files are instead stored in a directory whose name is related to that of the executable by a conventional difference in filepath. For example, a program might be installed in <i>/opt/bin</i> and its associated files in <i>/opt/share/lib/PROGRAMNAME/</i> or <i>/opt/share/lib/PROGRAMNAME/PROGRAMVERSION/</i>. The second form is preferable, because it permits multiple versions of the same program to be installed, as long as the executable program names carry a version suffix. Thus, a site might have installed programs named <i>bibclean-1.00</i>, <i>bibclean-2.00</i>, <i>bibclean-2.15</i>, and <i>bibclean-3.00</i>, with the versionless name <i>bibclean</i> being a symbolic link to whichever version is the desired local default.</p>
<p>With most software packages, the absolute path to the directory containing associated files is compiled into the program, making it impossible to change the installation locations after the program has been built from source code.</p>
<p>Some packages, however, instead use the location of the executable program to find files by relative path at runtime. In the above example, the program would determine its filesystem location at runtime, say <i>/opt/bin</i>, then find its associated files relative to that location in <i>../share/lib/PROGRAMNAME/PROGRAMVERSION/</i>.</p>
<p>From version 3.00, <i>bibclean</i> uses that second approach, with an associated directory like <i>../share/lib/bibclean/3.00</i>. That allows an installation directory tree to be distributed to other systems and unbundled <i>anywhere</i> in the file system, as long as the relative paths are not changed. <i>bibclean</i> tests whether its compiled-in library path is a directory on the local system, and if so, uses it. Otherwise, it replaces that path by a reconstructed one based on the location of the executable program. If the reconstructed path for the library directory does not exist, it uses a warning. In either case, it continues normally.</p>
<p>With the old approach, initialization files on Unix systems were named with a leading period, making them `hidden' files for the <i>ls</i> command. With the new practice, initialization files are no longer named as hidden files.</p> <h2>INITIALIZATION FILES</h2>
<p><b>bibclean</b> can be compiled with one of three different types of pattern matching; the choice is made by the installer at compile time:</p> <dl> 
<dt>•</dt> 
<dd>The original version uses explicit hand-coded tests of value-string syntax.</dd> 
<dt>•</dt> 
<dd>The second version uses regular-expression pattern-matching host library routines together with regular-expression patterns that come entirely from initialization files.</dd> 
<dt>•</dt> 
<dd>The third version uses special patterns that come entirely from initialization files.</dd>
</dl> <p>The second and third versions are the ones of most interest here, because they allow the user to control what values are considered acceptable. However, command-line options can also be specified in initialization files, no matter which pattern matching choice was selected.</p>
<p>When <b>bibclean</b> starts, it searches for initialization files, finding the first one in the system executable program search path (on UNIX and IBM PC DOS, <b>PATH</b>) and the first one in the <b>BIBINPUTS</b> search path, and processes them in turn. Then, when command-line arguments are processed, any additional files specified by <b>-init-file</b><i> filename</i> options are also processed. Finally, immediately before each <i>named</i> bibliography file is processed, an attempt is made to process an initialization file with the same name, but with the extension changed to <i>.ini</i>. The default extension can be changed by a setting of the environment variable <b>BIBCLEANEXT</b>. That scheme permits system-wide, user-wide, session-wide, and file-specific initialization files to be supported.</p>
<p>When input is taken from <i>stdin</i>, there is no file-specific initialization.</p>
<p>For precise control, the <b>-no-read-init-files</b> option suppresses all initialization files except those explicitly named by <b>-init-file</b><i> filename</i> options, either on the command line, or in requested initialization files.</p>
<p>Recursive execution of initialization files with nested <b>-init-file</b> options is permitted; if the recursion is circular, <b>bibclean</b> finally gets a non-fatal initialization file open failure after opening too many files. That terminates further initialization file processing. As the recursion unwinds, the files are all closed, then execution proceeds normally.</p>
<p>An initialization file may contain empty lines, comments from percent to end of line (just like TeX), option switches, and field/pattern or field/pattern/message assignments. Leading and trailing spaces are ignored. That is best illustrated by a short example:</p>

<pre>% This is a small bibclean initialization file
-init-file /u/math/bib/.bibcleanrc  %% departmental patterns
chapter = &quot;\&quot;D\&quot;&quot;                 %% 23
pages   = &quot;\&quot;D--D\&quot;&quot;              %% 23--27
volume  = &quot;\&quot;D \\an\\d D\&quot;&quot;       %% 11 and 12
year    = \
   &quot;\&quot;dddd, dddd, dddd\&quot;&quot; \
   &quot;Multiple years specified.&quot;      %% 1989, 1990, 1991
-no-fix-names   %% do not modify author/editor lists</pre>
<p>Long logical lines can be split into multiple physical lines by breaking at a backslash-newline pair; the backslash-newline pair is discarded. That processing happens while characters are being read, before any further interpretation of the input stream.</p>
<p>Each logical line must contain a complete option (and its value, if any), or a complete field/pattern pair, or a field/pattern/message triple.</p>
<p>Comments are stripped during the parsing of the field, pattern, and message values. The comment start symbol is not recognized inside quoted strings, so it can be freely used in such strings.</p>
<p>Comments on logical lines that were input as multiple physical lines via the backslash-newline convention must appear on the <i>last</i> physical line; otherwise, the remaining physical lines become part of the comment.</p>
<p>Pattern strings must be enclosed in quotation marks; within such strings, a backslash starts an escape mechanism that is commonly used in UNIX software. The recognized escape sequences are:</p> <dl> 
<dt><b>\a</b></dt> 
<dd>alarm bell (octal 007)</dd> 
<dt><b>\b</b></dt> 
<dd>backspace (octal 010)</dd> 
<dt><b>\f</b></dt> 
<dd>formfeed (octal 014)</dd> 
<dt><b>\n</b></dt> 
<dd>newline (octal 012)</dd> 
<dt><b>\r</b></dt> 
<dd>carriage return (octal 015)</dd> 
<dt><b>\t</b></dt> 
<dd>horizontal tab (octal 011)</dd> 
<dt><b>\v</b></dt> 
<dd>vertical tab (octal 013)</dd> 
<dt><b>\ooo</b></dt> 
<dd>character number octal <i>ooo</i> (e.g <b>\012</b> is linefeed). Up to 3 octal digits may be used.</dd> 
<dt><b>\0xhh</b></dt> 
<dd>character number hexadecimal <i>hh</i> (e.g., <b>\0x0a</b> is linefeed). <i>xhh</i> may be in either letter case. Any number of hexadecimal digits may be used.</dd>
</dl> <p>Backslash followed by any other character produces just that character. Thus, \% gets a literal percent into a string (preventing its interpretation as a comment), \&quot; produces a quotation mark, and \\ produces a single backslash.</p>
<p>An ASCII NUL <i>(\0)</i> in a string terminates it; that is a feature of the C programming language in which <b>bibclean</b> is implemented.</p>
<p>Field/pattern pairs can be separated by arbitrary space, and optionally, either an equals sign or colon functioning as an assignment operator. Thus, the following are equivalent:</p>

<pre>pages=&quot;\&quot;D--D\&quot;&quot;
pages:&quot;\&quot;D--D\&quot;&quot;
pages &quot;\&quot;D--D\&quot;&quot;
  pages = &quot;\&quot;D--D\&quot;&quot;
  pages : &quot;\&quot;D--D\&quot;&quot;
pages   &quot;\&quot;D--D\&quot;&quot;</pre>
<p>Each field name can have an arbitrary number of patterns associated with it; however, they must be specified in separate field/pattern assignments.</p>
<p>An empty pattern string causes previously-loaded patterns for that field name to be forgotten. That feature permits an initialization file to completely discard patterns from earlier initialization files.</p>
<p>Patterns for value strings are represented in a tiny special-purpose language that is both convenient and suitable for bibliography value-string syntax checking. While not as powerful as the language of regular-expression patterns, its parsing can be portably implemented in less than 3% of the code in a widely-used regular-expression parser (the GNU <b>regexp</b> package).</p>
<p>The patterns are represented by the following special characters:</p> <dl> 
<dt><b>&lt;space&gt;</b></dt> 
<dd>one or more spaces</dd> 
<dt><b>a</b></dt> 
<dd>exactly one letter</dd> 
<dt><b>A</b></dt> 
<dd>one or more letters</dd> 
<dt><b>d</b></dt> 
<dd>exactly one digit</dd> 
<dt><b>D</b></dt> 
<dd>one or more digits</dd> 
<dt><b>r</b></dt> 
<dd>exactly one Roman numeral</dd> 
<dt><b>R</b></dt> 
<dd>one or more Roman numerals (i.e. a Roman number)</dd> 
<dt><b>w</b></dt> 
<dd>exactly one word (one or more letters and digits)</dd> 
<dt><b>W</b></dt> 
<dd>one or more space-separated words, beginning and ending with a word</dd> 
<dt><b>.</b></dt> 
<dd>one `special' character, one of the characters &lt;space&gt;!#()*+,-./:;?[]~, a subset of punctuation characters that are typically used in string values</dd> 
<dt><b>:</b></dt> 
<dd>one or more `special' characters</dd> 
<dt><b>X</b></dt> 
<dd>one or more `special'-separated words, beginning and ending with a word</dd> 
<dt><b>\x</b></dt> 
<dd>exactly one x (x is any character), possibly with an escape sequence interpretation given earlier</dd> 
<dt><b>x</b></dt> 
<dd>exactly the character x (x is anything but one of these pattern characters: aAdDrRwW.:&lt;space&gt;\)</dd>
</dl> <p>The <b>X</b> pattern character is very powerful, but generally inadvisable, because it matches almost anything likely to be found in a BibTeX value string. The reason for providing pattern matching on the value strings is to uncover possible errors, not mask them.</p>
<p>There is no provision for specifying ranges or repetitions of characters, but that can usually be done with separate patterns. It is a good idea to accompany the pattern with a comment showing the kind of thing it is expected to match. Here is a portion of an initialization file giving a few of the patterns used to match <i>number</i> value strings:</p>

<pre>number  =       &quot;\&quot;D\&quot;&quot;         %% 23
number  =       &quot;\&quot;A AD\&quot;&quot;      %% PN LPS5001
number  =       &quot;\&quot;A D(D)\&quot;&quot;    %% RJ 34(49)
number  =       &quot;\&quot;A D\&quot;&quot;       %% XNSS 288811
number  =       &quot;\&quot;A D\\.D\&quot;&quot;   %% Version 3.20
number  =       &quot;\&quot;A-A-D-D\&quot;&quot;   %% UMIAC-TR-89-11
number  =       &quot;\&quot;A-A-D\&quot;&quot;     %% CS-TR-2189
number  =       &quot;\&quot;A-A-D\\.D\&quot;&quot; %% CS-TR-21.7</pre>
<p>For a bibliography that contains only <i>article</i> entries, that list should probably be reduced to just the first pattern, so that anything other than a digit string fails the pattern-match test. That is easily done by keeping bibliography-specific patterns in a corresponding file with extension <i>.ini</i>, because that file is read automatically.</p>
<p>You should be sure to use empty pattern strings in the pattern file to discard patterns from earlier initialization files.</p>
<p>The value strings passed to the pattern matcher contain surrounding quotes, so the patterns should also. However, you could use a pattern specification like &quot;\&quot;D&quot; to match an initial digit string followed by anything else; the omission of the final quotation mark \&quot; in the pattern allows the match to succeed without checking that the next character in the value string is a quotation mark.</p>
<p>Because the value strings are intended to be processed by TeX, the pattern matching ignores braces, and TeX control sequences, together with any space following those control sequences. Spaces around braces are preserved. That convention allows the pattern fragment <i>A-AD-D</i> to match the value string <i>TN-K\slash 27-70</i>, because the value is implicitly collapsed to <i>TN-K27-70</i> during the matching operation.</p>
<p><b>bibclean</b>'s normal action when a string value fails to match any of the corresponding patterns is to issue a <i>warning</i> message something like this: <i>&quot;Unexpected value in ``year = &quot;192&quot;''</i>. In most cases, that is sufficient to alert the user to a problem. In some cases, however, it may be desirable to associate a different message with a particular pattern. That can be done by supplying a message string following the pattern string. Format items <i>%%</i> (single percent), <i>%e</i> (entry name), <i>%f</i> (field name), <i>%k</i> (citation key), and <i>%v</i> (string value) are available to get current values expanded in the messages. Here is an example:</p>

<pre>chapter = &quot;\&quot;D:D\&quot;&quot; &quot;Colon found in ``%f = %v''&quot; %% 23:2</pre>
<p>To be consistent with other messages output by <b>bibclean</b>, the message string should <i>not</i> end with punctuation.</p>
<p>If you wish to make the message an error, rather than just a warning, begin it with a query (?), like this:</p>

<pre>chapter = &quot;\&quot;D:D\&quot;&quot; &quot;?Colon found in ``%f = %v''&quot; %% 23:2</pre>
<p>The query is be included in the output message.</p>
<p>Escape sequences are supported in message strings, just as they are in pattern strings. You can use that to advantage for fancy things, such as terminal display mode control. If you rewrite the previous example as</p>

<pre>chapter = &quot;\&quot;D:D\&quot;&quot; \
          &quot;?\033[7mColon found in ``%f = %v''\033[0m&quot; %% 23:2</pre>
<p>the error message appears in inverse video on display screens that support ANSI terminal control sequences. Such practice is not normally recommended, because it may have undesirable effects on some output devices. Nevertheless, you may find it useful for restricted applications.</p>
<p>For some types of bibliography fields, <b>bibclean</b> contains special-purpose code to supplement or replace the pattern matching:</p> <dl> 
<dt>•</dt> 
<dd><i>CODEN</i>, <i>ISBN</i> and <i>ISSN</i> field values are handled that way because their validation requires evaluation of checksums that cannot be expressed by simple patterns; no patterns are even used in these three cases.</dd> 
<dt>•</dt> 
<dd>When <b>bibclean</b> is compiled with pattern-matching code support, <i>chapter</i>, <i>number</i>, <i>pages</i>, and <i>volume</i> values are checked only by pattern matching.</dd> 
<dt>•</dt> 
<dd><i>month</i> values are first checked against the standard BibTeX month abbreviations, and only if no match is found are patterns then used.</dd> 
<dt>•</dt> 
<dd><i>year</i> values are first checked against patterns, then if no match is found, the year numbers are found and converted to integer values for testing against reasonable bounds.</dd>
</dl> <p>Values for other fields are checked only against patterns. You can provide patterns for <i>any</i> field you like, even ones <b>bibclean</b> does not already know about. New ones are simply added to an internal table that is searched for each string to be validated.</p>
<p>The special field, <i>key</i>, represents the bibliographic citation key. It can be given patterns, like any other field. Here is an initialization file pattern assignment that matches an author name, a colon, a four-digit year, a colon, and an alphabetic string, in the BibNet Project style:</p>

<pre>key = &quot;A:dddd:A&quot;                     %% Knuth:1986:TB</pre>
<p>Notice that no quotation marks are included in the pattern, because the citation keys are not quoted. You can use such patterns to help enforce uniform naming conventions for citation keys, which is increasingly important as your bibliography data base grows.</p> <h2>ISBN INITIALIZATION FILES</h2>
<p><b>bibclean</b> contains a compiled-in table of ISBN ranges and country/language settings that is suitable for most applications.</p>
<p>However, ISBN data change yearly, as new countries adopt ISBNs, and as publishers are granted new, or additional, ISBN prefixes.</p>
<p>Thus, from version 2.12, <b>bibclean</b> supports reading of run-time ISBN initialization files found on the <b>PATH</b> (for VAX VMS, <b>SYS$SYSTEM</b>) and <b>BIBINPUTS</b> search paths, and then any specified by <b>-ISBN-file</b><i> filename</i> options.</p>
<p>That feature makes it possible to incorporate new ISBN data without having to produce a new <b>bibclean</b> release and reinstall the software at end-user sites.</p>
<p>The format of an ISBN initialization file is similar to that of the <b>bibclean</b> initialization files described in the preceding section: comments begin with percent and continue to end of line, blank and empty lines are ignored, backslash-newline joins adjacent lines, and otherwise, lines are expected to contain a required pair of ISBN country/language-publisher prefixes forming a non-decreasing range, optionally followed by one or more words of text that are treated as the country/language group value. The latter value plays no part in ISBN validation, but its presence is strongly recommended, in order to make the ISBN table more understandable for humans.</p>
<p>Here is a short example:</p> <pre>%% The Faeroes got ISBN assignments between 1993 and 1998
99918-0         99918-3        Faeroes
99918-40        99918-61
99918-900       99918-938</pre><p>It is not necessary to repeat the country names on succeeding entries with the same initial number (99918 in that example); that is handled internally.</p><p>Data from ISBN files normally augment the compiled-in data. However, if the first prefix begins with a hyphen, then <b>bibclean</b> deletes the first entry in the table matching that first prefix (ignoring the leading hyphen):</p> <pre>%% Latvia got ISBN ranges between 1993 and 1998
%% so we remove the old placeholder, then add the
%% new ranges.
-9984-0         9984-9         This one is no longer valid
9984-00         9984-20        Latvia
9984-500        9984-770
9984-9000       9984-9984</pre> <h2>KEYWORD INITIALIZATION FILES</h2>
<p><b>bibclean</b> contains a compiled-in table of keyword mappings that is suitable for most applications. The default settings merely adjust lettercase in certain keyword names, so that, for example, <i>isbn</i> is output as <i>ISBN</i>.</p>
<p>From version 2.12, <b>bibclean</b> supports reading of run-time keyword initialization files found on the <b>PATH</b> (for VAX VMS, <b>SYS$SYSTEM</b>) and <b>BIBINPUTS</b> search paths, and then any specified by <b>-keyword-file</b><i> filename</i> options.</p>
<p>That feature makes it possible to incorporate special spellings of new keywords without having to produce a new <b>bibclean</b> release and reinstall the software at end-user sites.</p>
<p>The format of a keyword initialization file is similar to that of the other <b>bibclean</b> initialization files described in the preceding sections: comments begin with percent and continue to end of line, blank and empty lines are ignored, backslash-newline joins adjacent lines, and otherwise, lines are expected to contain a required pair of old and new keyword names.</p>
<p>Here is a short example:</p> <pre>%% We want special handling of MathReviews keywords
mrclass         MRclass
mrnumber        MRnumber
mrreviewer      MRreviewer</pre> <p>Data from keywords files normally augment the compiled-in data. However, if the first keyword begins with a hyphen, then <b>bibclean</b> deletes the first entry in the table matching that keyword (ignoring the leading hyphen):</p> <pre>%% Remove special handling of ISBN, ISSN, and LCCN values.
-issn           ISSN
-isbn           ISBN
-lccn           LCCN</pre><p>Even though the second keyword in each deletion pair is not used, it still must be specified.</p><p>Notice that this feature can be used to regularize keyword names, but use it with care, in order to avoid producing duplicate key names in output BibTeX entries:</p> <pre>%% Map variations of keywords into a common name:
keys            keywords
keywds          keywords
keyword         keywords
keywrd          keywords
keywrds         keywords
searchkey       keywords</pre> <h2>LEXICAL ANALYSIS</h2>
<p>When <b>-no-prettyprint</b> is specified, <b>bibclean</b> acts as a lexical analyzer instead of a prettyprinter, producing output in lines of the form</p>
 <pre>&lt;token-number&gt;&lt;tab&gt;&lt;token-name&gt;&lt;tab&gt;&quot;&lt;token-value&gt;&quot;</pre> <p>Each output line contains a single complete token, identified by a small integer number for use by a computer program, a token type name for human readers, and a string value in quotes.</p>
<p>Special characters in the token value string are represented with ANSI/ISO Standard C escape sequences, so all characters other than NUL are representable, and multi-line values can be represented in a single line.</p>
<p>Here are the token numbers and token type names that can appear in the output when <b>-prettyprint</b> is specified:</p>
 <pre> 0   UNKNOWN
 1   ABBREV
 2   AT
 3   COMMA
 4   COMMENT
 5   ENTRY
 6   EQUALS
 7   FIELD
 8   INCLUDE
 9   INLINE
10   KEY
11   LBRACE
12   LITERAL
13   NEWLINE
14   PREAMBLE
15   RBRACE
16   SHARP
17   SPACE
18   STRING
19   VALUE</pre> <p>Programs that parse such output should also be prepared for lines beginning with the warning prefix, %%, or the error prefix, ??, and for ANSI/ISO Standard C line-number directives of the form</p>
<p># line 273 &quot;texbook1.bib&quot;</p><p>that record the line number and file name of the current input file.</p><p>If a <b>-max-width</b><i> nnn</i> command-line option was specified, long output lines are wrapped at a backslash-newline pair, and consequently, software that processes the lexical token stream should be prepared to collapse such wrapped lines back into single lines.</p>
<p>As an example of the use of <b>-no-prettyprint</b>, the UNIX command pipeline</p> <pre><b>bibclean -no-prettyprint</b> <i>mylib.bib</i> | \
    <b>awk</b> '$2 == &quot;KEY&quot; {print $3}' | \
    <b>sed</b> -e 's/&quot;//g' | \
    <b>sort</b></pre><p>extracts a sorted list of all citation keys in the file <i>mylib.bib</i>.</p><p>A certain amount of processing has been done on the tokens. In particular, delimiters equivalent to braces have been replaced by braces, and braced strings have become quoted strings.</p>
<p>The LITERAL token type is used for arbitrary text that <b>bibclean</b> does not examine further, such as the contents of a @Preamble{...} or a @Comment{...}.</p>
<p>The UNKNOWN token type should never appear in the output stream. It is used internally to initialize token type variables.</p> <h2>SCRIBE BIBLIOGRAPHY FORMAT</h2>
<p><b>bibclean</b>'s support for the Scribe bibliography format is based on the syntax description in the Scribe Introductory User's Manual, 3rd Edition, May 1980. Scribe was originally developed by Brian Reid at Carnegie-Mellon University, and was marketed by Unilogic, Ltd., later renamed to Scribe Systems, and apparently now long defunct.</p>
<p>The BibTeX bibliography format was strongly influenced by Scribe, and indeed, with care, it is possible to share bibliography files between the two systems. Nevertheless, there are some differences, so here is a summary of features of the Scribe bibliography file format:</p>
<dl> 
<dt>(1)</dt> 
<dd>Letter case is not significant in field names and entry names, but case is preserved in value strings.</dd> 
<dt>(2)</dt> 
<dd>In field/value pairs, the field and value may be separated by one of three characters: =, /, or space. Space may optionally surround these separators.</dd> 
<dt>(3)</dt> 
<dd>Value delimiters are any of these seven pairs: { } [ ] ( ) &lt; &gt; ' ' &quot; &quot; ` `</dd> 
<dt>(4)</dt> 
<dd>Value delimiters may not be nested, even though with the first four delimiter pairs, nested balanced delimiters would be unambiguous.</dd> 
<dt>(5)</dt> 
<dd>Delimiters can be omitted around values that contain only letters, digits, sharp (#), ampersand (&amp;), period (.), and percent (%).</dd> 
<dt>(6)</dt> 
<dd>Outside of delimited values, a literal at-sign (@) is represented by doubled at-signs (@@).</dd> 
<dt>(7)</dt> 
<dd>Bibliography entries begin with @name, as for BibTeX, but any of the seven Scribe value delimiter pairs may be used to surround the values in field/value pairs. As in (4), nested delimiters are forbidden.</dd> 
<dt>(8)</dt> 
<dd>Arbitrary space may separate entry names from the following delimiters.</dd> 
<dt>(9)</dt> 
<dd>@Comment is a special command whose delimited value is discarded. As in (4), nested delimiters are forbidden.</dd> 
<dt>(10)</dt> 
<dd>The special form</dd>
<dd> <pre>@Begin{comment}
 ...
@End{comment}</pre> </dd> 
 
<dd>permits encapsulating arbitrary text containing any characters or delimiters, other than ``@End{comment}''. Any of the seven delimiter pairs may be used around the word ``comment'' following the ``@Begin'' or ``@End''; the delimiters in the two cases need not be the same, and consequently, ``@Begin{comment}''/``@End{comment}'' pairs may <i>not</i> be nested.</dd></dl>
<dl> 
<dt>(11)</dt> 
<dd>The <i>key</i> field is required in each bibliography entry.</dd> 
<dt>(12)</dt> 
<dd>A backslashed quote in a string is assumed to be a TeX accent, and braced appropriately. While such accents do not conform to Scribe syntax, Scribe-format bibliographies have been found that appear to be intended for TeX processing.</dd>
</dl>
<p>Because of that loose syntax, <b>bibclean</b>'s normal error detection heuristics are less effective, and consequently, Scribe mode input is not the default; it must be explicitly requested.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>BIBCLEANEXT</b></dt> 
<dd>File extension of bibliography-specific initialization files. Default: <i>.ini</i>.</dd> 
<dt><b>BIBCLEANINI</b></dt> 
<dd>Name of <b>bibclean</b> initialization files. Default: <i>.bibcleanrc</i> (UNIX), <i>bibclean.ini</i> (non-UNIX).</dd> 
<dt><b>BIBCLEANISBN</b></dt> 
<dd>Name of <b>bibclean</b> ISBN initialization files. Default: <i>.bibclean.isbn</i> (UNIX), <i>bibclean.isb</i> (non-UNIX).</dd> 
<dt><b>BIBCLEANKEY</b></dt> 
<dd>Name of <b>bibclean</b> keyword initialization files. Default: <i>.bibclean.key</i> (UNIX), <i>bibclean.key</i> (non-UNIX).</dd> 
<dt><b>BIBINPUTS</b></dt> 
<dd>Search path for <b>bibclean</b> and BibTeX input files. On UNIX, it is a colon-separated list of directories that are searched in order from first to last. It is not an error for a specified directory to not exist.</dd>
<dd>On other operating systems, the directory names should be separated by whatever character is used in system search path specifications, such as a semicolon on IBM PC DOS.</dd></dl>
<dl> 
<dt><b>PATH</b></dt> 
<dd>On Atari TOS, IBM PC DOS, IBM PC OS/2, Microsoft NT, and UNIX, search path for system executable files. The system-wide <b>bibclean</b> initialization file is searched for in that path.</dd> 
<dt><b>SYS$SYSTEM</b></dt> 
<dd>On VAX VMS, search path for system executable files and the system-wide <b>bibclean</b> initialization file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>*.bib</i></dt> 
<dd>BibTeX and Scribe bibliography data base files.</dd> 
<dt><i>*.ini</i></dt> 
<dd>File-specific initialization files.</dd> 
<dt><i>.bibclean.isbn</i></dt> 
<dd>UNIX system-wide and user-specific ISBN initialization files.</dd> 
<dt><i>.bibclean.key</i></dt> 
<dd>UNIX system-wide and user-specific keyword initialization files.</dd> 
<dt><i>.bibcleanrc</i></dt> 
<dd>UNIX system-wide and user-specific initialization files.</dd> 
<dt><i>bibclean.ini</i></dt> 
<dd>Non-UNIX system-wide and user-specific initialization files.</dd> 
<dt><i>bibclean.isb</i></dt> 
<dd>Non-UNIX system-wide and user-specific ISBN initialization files.</dd> 
<dt><i>bibclean.key</i></dt> 
<dd>Non-UNIX system-wide and user-specific keyword initialization files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bibcheck</b>(1), <b>bibdup</b>(1), <b>bibextract</b>(1), <b>bibindex</b>(1), <b>bibjoin</b>(1), <b>biblabel</b>(1), <b>biblex</b>(1), <b>biblook</b>(1), <b>biborder</b>(1), <b>bibparse</b>(1), <b>bibsearch</b>(1), <b>bibsort</b>(1), <b><a href="/docs/linux/man/1-bibtex/">bibtex</a></b>(1), <b>bibunlex</b>(1), <b>citefind</b>(1), <b>citesub</b>(1), <b>citetags</b>(1), <b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b>scribe</b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>AUTHOR</h2>
<pre>Nelson H. F. Beebe
University of Utah
Department of Mathematics, 110 LCB
155 S 1400 E RM 233
Salt Lake City, UT 84112-0090
USA
Tel: +1 801 581 5254
FAX: +1 801 581 4148
Email: beebe@math.utah.edu, beebe@acm.org, beebe@computer.org (Internet)
URL: http://www.math.utah.edu/~beebe</pre> <h2>COPYRIGHT</h2>
<pre>########################################################################
########################################################################
########################################################################
###                                                                  ###
###     bibclean: prettyprint and syntax check BibTeX and Scribe     ###
###                   bibliography data base files                   ###
###                                                                  ###
###           Copyright (C) 1990--2016 Nelson H. F. Beebe            ###
###                                                                  ###
### This program is covered by the GNU General Public License (GPL), ###
### version 2 or later, available as the file COPYING in the program ###
### source distribution, and on the Internet at                      ###
###                                                                  ###
###               ftp://ftp.gnu.org/gnu/GPL                          ###
###                                                                  ###
###               http://www.gnu.org/copyleft/gpl.html               ###
###                                                                  ###
### This program is free software; you can redistribute it and/or    ###
### modify it under the terms of the GNU General Public License as   ###
### published by the Free Software Foundation; either version 2 of   ###
### the License, or (at your option) any later version.              ###
###                                                                  ###
### This program is distributed in the hope that it will be useful,  ###
### but WITHOUT ANY WARRANTY; without even the implied warranty of   ###
### MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the    ###
### GNU General Public License for more details.                     ###
###                                                                  ###
### You should have received a copy of the GNU General Public        ###
### License along with this program; if not, write to the Free       ###
### Software Foundation, Inc., 59 Temple Place, Suite 330, Boston,   ###
### MA 02111-1307 USA                                                ###
########################################################################
########################################################################
########################################################################<b></b></pre>

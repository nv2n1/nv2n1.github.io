---
title: "extract++(1)"
name: "extract"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extract/"
description: "extract++ – SWISH++ text extractor"
---

<p>extract++ – SWISH++ text extractor</p> <h2>SYNOPSIS</h2>
<pre><code>extract++ [ options ] directory... file...</code></pre><h2>DESCRIPTION</h2>
<p><b>extract++</b> is the SWISH++ text extractor, a utility to extract what text there is from a (mostly) binary file (similar to the <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1) command) prior to indexing. Original files are untouched.</p>
<p>Text is extracted from the specified files and files in the specified directories; text from files in subdirectories of specified directories is also extracted by default (unless the <b>-r</b>, <b>--no-recurse</b>, <b>-f</b>, or <b>--filter</b> option or the <b>RecurseSubdirs</b> or <b>ExtractFilter</b> variable is given).</p>
<p>Ordinarily, text is extracted from files either only if their filename matches one of the patterns in the set specified with either the <b>-e</b> or <b>--pattern</b> option or the <b>IncludeFile</b> variable (unless standard input is used; see next paragraph) or is not among the set specified with either the <b>-E</b> or <b>--no-pattern</b> option or the <b>ExcludeFile</b> variable.</p>
<p>If there is a single filename of `-', the list of directories and files to extract is instead taken from standard input (one per line). In this case, filename patterns of files to extract need not be specified explicitly: all files, regardless of whether they match a pattern (unless they are among the set not to extract specified with either the <b>-E</b> or <b>--no-pattern</b> option or the <b>ExcludeFile</b> variable), are extracted, i.e., <b>extract++</b> assumes you know what you're doing when specifying filenames in this manner.</p>
<p>Ordinarily, the text extracted from a file is written to another file in the same directory having the same filename but with the ``.txt'' extension appended by default, e.g., ``foo.doc'' becomes ``foo.doc.txt'' after extraction. (See also the <b>-x</b> or <b>--extension</b> option or the <b>ExtractExtension</b> variable.) However, extraction is not performed if the extracted text file exists.</p>
<p>If either the <b>-f</b> or <b>--filter</b> option or the <b>ExtractFilter</b> variable is given, then only a single file specified on the command line is extracted to standard output. In this case, filename patterns are not used and the existence of an extracted text file is irrelevant.</p> <h3>Filters</h3>
<p>Via the <b>FilterFile</b> configuration file variable, files having particular patterns can be filtered prior to extraction. (See the examples in <b>swish++.conf</b>(5).)</p> <h3>Character Mapping and Word Determination</h3>
<p><b>extract++</b> performs the same character mapping, character entity conversions, and word determination heuristics used by <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) but also additionally:</p>
<dl> 
<dt>1.</dt> 
<dd>Considers all PostScript Level 2 operators that are not also English words to be stop words. Such words in a file usually indicate an encapsulated PostScript (EPS) file and such should not be indexed.</dd> 
<dt>2.</dt> 
<dd>Looks specifically for encapsulated PostScript (EPS) data between everything between one of %%BeginSetup, %%BoundingBox, %%Creator, %%EndComments, or %%Title and %%Trailer and discards it.</dd> 
<dt>3.</dt> 
<dd>Discards strings of ASCII hex data Word_Hex_Min_Size characters or longer, e.g., ``7F454C46.'' (Default is 5.)</dd>
</dl> <h3>Motivation</h3>
<p><b>extract++</b> was developed to be able to index non-text files in proprietary formats such as Microsoft Office documents. There are a couple of reasons why the functionality of <b>extract++</b> isn't simply built into <b><a href="/docs/linux/man/1-index/">index++</a></b>(1):</p>
<dl> 
<dt>1.</dt> 
<dd>Users who do not need to index such documents shouldn't have to pay the performance penalty for doing the extra checks for PostScript and hex data.</dd> 
<dt>2.</dt> 
<dd>While <b><a href="/docs/linux/man/1-index/">index++</a></b>(1) can uncompress files on the fly using filters also, uncompressing them every time indexing is performed is excessive. Text extraction, on the other hand, is done only once per file; if the file is updated, the text-extracted version should be deleted and recreated.</dd>
</dl> <h2>OPTIONS</h2>
<p>Options begin with either a `-' for short options or a ``--'' for long options. Either a `-' or ``--'' by itself explicitly ends the options; however, the difference is that `-' is returned as the first non-option whereas ``--'' is skipped entirely. Long option names may be abbreviated so long as the abbreviation is unambiguous.</p>
<p>For a short option that takes an argument, the argument is either taken to be the remaining characters of the same option, if any, or, if not, is taken from the next option unless said option begins with a `-'.</p>
<p>Short options that take no arguments can be grouped (but the last option in the group can take an argument), e.g., -lrv4 is equivalent to -l -r -v4.</p>
<p>For a long option that takes an argument, the argument is either taken to be the characters after a `=', if any, or, if not, is taken from the next option unless said option begins with a `-'.</p>
<dl> 
<dt><b>-?</b></dt> 
<dd></dd> 
<dt><b>--help</b></dt> 
<dd>Print the usage (``help'') message and exit.</dd> 
<dt><b>-c</b><i>c</i></dt> 
<dd></dd> 
<dt><b>--config-file=</b><i>c</i></dt> 
<dd>The name of the configuration file, <i>c</i>, to use. (Default is swish++.conf in the current directory.) A configuration file is not required: if none is specified and the default does not exist, none is used; however, if one is specified and it does not exist, then this is an error.</dd> 
<dt><b>-e</b><i>p</i><b>[,</b><i>p</i><b>...]</b></dt> 
<dd></dd> 
<dt><b>--pattern=</b><i>p</i><b>[,</b><i>p</i><b>...]</b></dt> 
<dd>A filename pattern (or set of patterns separated by commas), <i>p</i>, of files to extract text from. Case is significant. Multiple <b>-e</b> or <b>--pattern</b> options may be specified.</dd> 
<dt><b>-E</b><i>p</i><b>[,</b><i>p</i><b>...]</b></dt> 
<dd></dd> 
<dt><b>--no-pattern=</b><i>p</i><b>[,</b><i>p</i><b>...]</b></dt> 
<dd>A filename pattern or patterns, <i>p</i>, of files <i>not</i> to extract text from. Case is significant. Multiple <b>-E</b> or <b>--no-pattern</b> options may be specified.</dd> 
<dt><b>-f</b></dt> 
<dd></dd> 
<dt><b>--filter</b></dt> 
<dd>Extract a single file to standard output and exit.</dd> 
<dt><b>-l</b></dt> 
<dd></dd> 
<dt><b>--follow-links</b></dt> 
<dd>Follow symbolic links during extraction. The default is not to follow them. (This option is not available under Microsoft Windows since it doesn't support symbolic links.)</dd> 
<dt><b>-r</b></dt> 
<dd></dd> 
<dt><b>--no-recurse</b></dt> 
<dd>Do not recursively extract the files in subdirectories, that is: when a directory is encountered, all the files in that directory are extracted (modulo the filename patterns specified via the <b>-e</b>, <b>--pattern</b>, <b>-E</b>, or <b>--no-pattern</b> options or the <b>IncludeFile</b> or <b>ExcludeFile</b> variables) but subdirectories encountered are ignored and therefore the files contained in them are not extracted. (This option is most useful when specifying the directories and files to extract via standard input.) The default is to extract the files in subdirectories recursively.</dd> 
<dt><b>-s</b><i>f</i></dt> 
<dd></dd> 
<dt><b>--stop-file=</b><i>f</i></dt> 
<dd>The name of a file, <i>f</i>, containing the set stop-words to use instead of the built-in set. Whitespace, including blank lines, and characters starting with # and continuing to the end of the line (comments) are ignored.</dd> 
<dt><b>-S</b></dt> 
<dd></dd> 
<dt><b>--dump-stop</b></dt> 
<dd>Dump the built-in set of stop-words to standard output and exit.</dd> 
<dt><b>-v</b><i>c</i></dt> 
<dd></dd> 
<dt><b>--verbosity=</b><i>v</i></dt> 
<dd>The verbosity level, <i>v</i>, for printing additional information to standard output during indexing. The verbosity levels, 0-4, are:</dd>
</dl>
 <dl> 
<dt>0</dt> 
<dd>No output is generated (except for errors).</dd> 
<dt>1</dt> 
<dd>Only run statistics (elapsed time, number of files, word count) are printed.</dd> 
<dt>2</dt> 
<dd>Directories are printed as extraction progresses.</dd> 
<dt>3</dt> 
<dd>Directories and files are printed with a word-count for each file.</dd> 
<dt>4</dt> 
<dd>Same as 3 but also prints all files that are not extracted and why.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd></dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>SWISH++</b> and exit.</dd> 
<dt><b>-x</b><i>e</i></dt> 
<dd></dd> 
<dt><b>--extension=</b><i>e</i></dt> 
<dd>The extension to append to filenames during extraction. (It can be specified with or without the dot; default is txt.)</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The following variables can be set in a configuration file. Variables and command-line options can be mixed.</p>
 <dl> 
<dt><b>ExcludeFile</b></dt> 
<dd>Same as <b>-E</b> or <b>--no-pattern</b></dd> 
<dt><b>ExtractExtension</b></dt> 
<dd>Same as <b>-x</b> or <b>--extension</b></dd> 
<dt><b>ExtractFilter</b></dt> 
<dd>Same as <b>-f</b> or <b>--filter</b></dd> 
<dt><b>FilterAttachment</b></dt> 
<dd>(See FILTERS in <b>swish++.conf</b>(5).)</dd> 
<dt><b>FilterFile</b></dt> 
<dd>(See FILTERS in <b>swish++.conf</b>(5).)</dd> 
<dt><b>FollowLinks</b></dt> 
<dd>Same as <b>-l</b> or <b>--follow-links</b></dd> 
<dt><b>IncludeFile</b></dt> 
<dd>Same as <b>-e</b> or <b>--pattern</b></dd> 
<dt><b>RecurseSubdirs</b></dt> 
<dd>Same as <b>-r</b> or <b>--no-recurse</b></dd> 
<dt><b>StopWordFile</b></dt> 
<dd>Same as <b>-s</b> or <b>--stop-file</b></dd> 
<dt><b>Verbosity</b></dt> 
<dd>Same as <b>-v</b> or <b>--verbosity</b></dd>
</dl> <h2>EXAMPLES</h2> <h3>Extraction</h3>
<p>To extract text from all Microsoft Office files on a web server:</p>
 <pre>cd /home/www/htdocs
extract++ -v3 -e '*.doc' -e '*.ppt' -e '*.xls' .
</pre> 
 <h3>Filters</h3>
<p>(See the examples in <b>swish++.conf</b>(5).)</p> <h2>EXIT STATUS</h2>
<p>Exits with one of the values given below:</p>
 <dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>1</dt> 
<dd>Error in configuration file.</dd> 
<dt>2</dt> 
<dd>Error in command-line options.</dd> 
<dt>20</dt> 
<dd>File to extract does not exist.</dd> 
<dt>30</dt> 
<dd>Unable to read stop-word file.</dd>
</dl> <h2>CAVEATS</h2>
<dl> 
<dt>1.</dt> 
<dd>Text extraction is not perfect, nor can be.</dd> 
<dt>2.</dt> 
<dd>As with <b><a href="/docs/linux/man/1-index/">index++</a></b>(1), the word-determination heuristics employed are heavily geared for English. Using SWISH++ as-is to extract files in non-English languages is not recommended.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>swish++.conf</dt> 
<dd>default configuration file name</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-index/">index++</a></b>(1), <b>search++</b>(1), <b><a href="/docs/linux/man/1-strings/">strings</a></b>(1), <b>swish++.conf</b>(5), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)</p>
<p>Adobe Systems Incorporated. <i>PostScript Language Reference Manual, 2nd ed.</i> Addison-Wesley, Reading, MA. pp. 346-359.</p>
<p>International Standards Organization. ``ISO/IEC 9945-2: Information Technology -- Portable Operating System Interface (POSIX) -- Part 2: Shell and Utilities,'' 1993.</p> <h2>AUTHOR</h2>
<p>Paul J. Lucas &lt;<i>pauljlucas@mac.com</i>&gt;</p>

---

title: "localedef(1)"
name: "localedef"
section: "1"
letter: "l"
url: "/docs/linux/man/1-localedef/"
description: "localedef – compile locale definition files"
---

<p>localedef – compile locale definition files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>localedef</code></td> <td>[<i>options</i>] <i>outputpath</i></td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--add-to-archive</b> [<i>options</i>] <i>compiledpath</i></td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--delete-from-archive</b> [<i>options</i>] <i>localename</i> ...</td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--list-archive</b> [<i>options</i>]</td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--usage</b></td> </tr>
</table><table> <tr> <td><code>localedef</code></td> <td><b>--version</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <b>localedef</b> program reads the indicated <i>charmap</i> and <i>input</i> files, compiles them to a binary form quickly usable by the locale functions in the C library (<b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3), etc.), and places the output in <i>outputpath</i>.</p>
<p>The <i>outputpath</i> argument is interpreted as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>outputpath</i> contains a slash character ('/'), it is interpreted as the name of the directory where the output definitions are to be stored. In this case, there is a separate output file for each locale category (<i>LC_TIME</i>, <i>LC_NUMERIC</i>, and so on).</dd> 
<dt>•</dt> 
<dd>If the <b>--no-archive</b> option is used, <i>outputpath</i> is the name of a subdirectory in <i>/usr/lib/locale</i> where per-category compiled files are placed.</dd> 
<dt>•</dt> 
<dd>Otherwise, <i>outputpath</i> is the name of a locale and the compiled locale data is added to the archive file <i>/usr/lib/locale/locale-archive</i>. A locale archive is a memory-mapped file which contains all the system-provided locales; it is used by all localized programs when the environment variable <b>LOCPATH</b> is not set.</dd>
</dl>
<p>In any case, <b>localedef</b> aborts if the directory in which it tries to write locale files has not already been created.</p>
<p>If no <i>charmapfile</i> is given, the value <i>ANSI_X3.4-1968</i> (for ASCII) is used by default. If no <i>inputfile</i> is given, or if it is given as a dash (-), <b>localedef</b> reads from standard input.</p> <h2>OPTIONS</h2> <h3>Operation-selection options</h3>
<p>A few options direct <b>localedef</b> to do something other than compile locale definitions. Only one of these options should be used at a time.</p>
<dl> 
<dt><b>--add-to-archive</b></dt> 
<dd>Add the <i>compiledpath</i> directories to the locale archive file. The directories should have been created by previous runs of <b>localedef</b>, using <b>--no-archive</b>.</dd> 
<dt><b>--delete-from-archive</b></dt> 
<dd>Delete the named locales from the locale archive file.</dd> 
<dt><b>--list-archive</b></dt> 
<dd>List the locales contained in the locale archive file.</dd>
</dl> <h3>Other options</h3>
<p>Some of the following options are sensible only for certain operations; generally, it should be self-evident which ones. Notice that <b>-f</b> and <b>-c</b> are reversed from what you might expect; that is, <b>-f</b> is not the same as <b>--force</b>.</p>
<dl> 
<dt><b>-f </b><i>charmapfile</i></dt> 
 
<dt><b>--charmap=</b><i>charmapfile</i></dt> 
<dd>Specify the file that defines the character set that is used by the input file. If <i>charmapfile</i> contains a slash character ('/'), it is interpreted as the name of the character map. Otherwise, the file is sought in the current directory and the default directory for character maps. If the environment variable <b>I18NPATH</b> is set, <i>$I18NPATH/charmaps/</i> and <i>$I18NPATH/</i> are also searched after the current directory. The default directory for character maps is printed by <b>localedef --help</b>.</dd> 
<dt><b>-i </b><i>inputfile</i></dt> 
 
<dt><b>--inputfile=</b><i>inputfile</i></dt> 
<dd>Specify the locale definition file to compile. The file is sought in the current directory and the default directory for locale definition files. If the environment variable <b>I18NPATH</b> is set, <i>$I18NPATH/locales/</i> and <i>$I18NPATH</i> are also searched after the current directory. The default directory for locale definition files is printed by <b>localedef --help</b>.</dd> 
<dt><b>-u </b><i>repertoirefile</i></dt> 
 
<dt><b>--repertoire-map=</b><i>repertoirefile</i></dt> 
<dd>Read mappings from symbolic names to Unicode code points from <i>repertoirefile</i>. If <i>repertoirefile</i> contains a slash character ('/'), it is interpreted as the pathname of the repertoire map. Otherwise, the file is sought in the current directory and the default directory for repertoire maps. If the environment variable <b>I18NPATH</b> is set, <i>$I18NPATH/repertoiremaps/</i> and <i>$I18NPATH</i> are also searched after the current directory. The default directory for repertoire maps is printed by <b>localedef --help</b>.</dd> 
<dt><b>-A </b><i>aliasfile</i></dt> 
 
<dt><b>--alias-file=</b><i>aliasfile</i></dt> 
<dd>Use <i>aliasfile</i> to look up aliases for locale names. There is no default aliases file.</dd> 
<dt><b>--force</b></dt> 
 
<dt><b>-c</b></dt> 
<dd>Write the output files even if warnings were generated about the input file.</dd> 
<dt><b>--verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Generate extra warnings about errors that are normally ignored.</dd> 
<dt><b>--big-endian</b></dt> 
<dd>Generate big-endian output.</dd> 
<dt><b>--little-endian</b></dt> 
<dd>Generate little-endian output.</dd> 
<dt><b>--no-archive</b></dt> 
<dd>Do not use the locale archive file, instead create <i>outputpath</i> as a subdirectory in the same directory as the locale archive file, and create separate output files for locale categories in it. This is helpful to prevent system locale archive updates from overwriting custom locales created with <b>localedef</b>.</dd> 
<dt><b>--no-hard-links</b></dt> 
<dd>Do not create hard links between installed locales.</dd> 
<dt><b>--no-warnings=</b><i>warnings</i></dt> 
<dd>Comma-separated list of warnings to disable. Supported warnings are <i>ascii</i> and <i>intcurrsym</i>.</dd> 
<dt><b>--posix</b></dt> 
<dd>Conform strictly to POSIX. Implies <b>--verbose</b>. This option currently has no other effect. POSIX conformance is assumed if the environment variable <b>POSIXLY_CORRECT</b> is set.</dd> 
<dt><b>--prefix=</b><i>pathname</i></dt> 
<dd>Set the prefix to be prepended to the full archive pathname. By default, the prefix is empty. Setting the prefix to <i>foo</i>, the archive would be placed in <i>foo/usr/lib/locale/locale-archive</i>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress all notifications and warnings, and report only fatal errors.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace a locale in the locale archive file. Without this option, if the locale is in the archive file already, an error occurs.</dd> 
<dt><b>--warnings=</b><i>warnings</i></dt> 
<dd>Comma-separated list of warnings to enable. Supported warnings are <i>ascii</i> and <i>intcurrsym</i>.</dd> 
<dt><b>--help</b></dt> 
 
<dt><b>-?</b></dt> 
<dd>Print a usage summary and exit. Also prints the default paths used by <b>localedef</b>.</dd> 
<dt><b>--usage</b></dt> 
<dd>Print a short usage summary and exit.</dd> 
<dt><b>--version</b></dt> 
 
<dt><b>-V</b></dt> 
<dd>Print the version number, license, and disclaimer of warranty for <b>localedef</b>.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>One of the following exit values can be returned by <b>localedef</b>:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Command completed successfully.</dd> 
<dt><b>1</b></dt> 
<dd>Warnings or errors occurred, output files were written.</dd> 
<dt><b>4</b></dt> 
<dd>Errors encountered, no output created.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>POSIXLY_CORRECT</b></dt> 
<dd>The <b>--posix</b> flag is assumed if this environment variable is set.</dd> 
<dt><b>I18NPATH</b></dt> 
<dd>A colon-separated list of search directories for files.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/i18n/charmaps</i></dt> 
<dd>Usual default character map path.</dd> 
<dt><i>/usr/share/i18n/locales</i></dt> 
<dd>Usual default path for locale definition files.</dd> 
<dt><i>/usr/share/i18n/repertoiremaps</i></dt> 
<dd>Usual default repertoire map path.</dd> 
<dt><i>/usr/lib/locale/locale-archive</i></dt> 
<dd>Usual default locale archive location.</dd> 
<dt><i>/usr/lib/locale</i></dt> 
<dd>Usual default path for compiled individual locale data files.</dd> 
<dt><i>outputpath/LC_ADDRESS</i></dt> 
<dd>An output file that contains information about formatting of addresses and geography-related items.</dd> 
<dt><i>outputpath/LC_COLLATE</i></dt> 
<dd>An output file that contains information about the rules for comparing strings.</dd> 
<dt><i>outputpath/LC_CTYPE</i></dt> 
<dd>An output file that contains information about character classes.</dd> 
<dt><i>outputpath/LC_IDENTIFICATION</i></dt> 
<dd>An output file that contains metadata about the locale.</dd> 
<dt><i>outputpath/LC_MEASUREMENT</i></dt> 
<dd>An output file that contains information about locale measurements (metric versus US customary).</dd> 
<dt><i>outputpath/LC_MESSAGES/SYS_LC_MESSAGES</i></dt> 
<dd>An output file that contains information about the language messages should be printed in, and what an affirmative or negative answer looks like.</dd> 
<dt><i>outputpath/LC_MONETARY</i></dt> 
<dd>An output file that contains information about formatting of monetary values.</dd> 
<dt><i>outputpath/LC_NAME</i></dt> 
<dd>An output file that contains information about salutations for persons.</dd> 
<dt><i>outputpath/LC_NUMERIC</i></dt> 
<dd>An output file that contains information about formatting of nonmonetary numeric values.</dd> 
<dt><i>outputpath/LC_PAPER</i></dt> 
<dd>An output file that contains information about settings related to standard paper size.</dd> 
<dt><i>outputpath/LC_TELEPHONE</i></dt> 
<dd>An output file that contains information about formats to be used with telephone services.</dd> 
<dt><i>outputpath/LC_TIME</i></dt> 
<dd>An output file that contains information about formatting of data and time values.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>EXAMPLES</h2>
<p>Compile the locale files for Finnish in the UTF-8 character set and add it to the default locale archive with the name <b>fi_FI.UTF-8</b>:</p>

<pre>localedef -f UTF-8 -i fi_FI fi_FI.UTF-8
</pre><p>The next example does the same thing, but generates files into the <i>fi_FI.UTF-8</i> directory which can then be used by programs when the environment variable <b>LOCPATH</b> is set to the current directory (note that the last argument must contain a slash):</p>

<pre>localedef -f UTF-8 -i fi_FI ./fi_FI.UTF-8
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/5-charmap/">charmap</a></b>(5), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/5-repertoiremap/">repertoiremap</a></b>(5), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>

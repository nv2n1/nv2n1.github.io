---
title: "locate.findutils(1)"
name: "locate-findutils"
section: "1"
letter: "l"
url: "/docs/linux/man/1-locate-findutils/"
description: "locate – list files in databases that match a pattern"
---

<p>locate – list files in databases that match a pattern</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>locate</b></dt> 
<dd>[<b>-d </b><i>path</i> | <b>--database=</b><i>path</i>] [<b>-e</b> | <b>-E</b> | <b>--</b>[<b>non-</b>]<b>existing</b>] [<b>-i</b> | <b>--ignore-case</b>] [<b>-0</b> | <b>--null</b>] [<b>-c</b> | <b>--count</b>] [<b>-w</b> | <b>--wholename</b>] [<b>-b</b> | <b>--basename</b>] [<b>-l </b><i>N</i> | <b>--limit=</b><i>N</i>] [<b>-S</b> | <b>--statistics</b>] [<b>-r</b> | <b>--regex</b>] [<b>--regextype </b><i>R</i>] [<b>--max-database-age </b><i>D</i>] [<b>-P</b> | <b>-H</b> | <b>--nofollow</b>] [<b>-L</b> | <b>--follow</b>] [<b>--version</b>] [<b>-A</b> | <b>--all</b>] [<b>-p</b> | <b>--print</b>] [<b>--help</b>] <i>pattern</i>...</dd>
</dl><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>locate</b>. For each given pattern, <b>locate</b> searches one or more databases of file names and displays the file names that contain the pattern. Patterns can contain shell-style metacharacters: `*', `?', and `[]'. The metacharacters do not treat `/' or `.' specially. Therefore, a pattern `foo*bar' can match a file name that contains `foo3/bar', and a pattern `*duck*' can match a file name that contains `lake/.ducky'. Patterns that contain metacharacters should be quoted to protect them from expansion by the shell.</p>
<p>If a pattern is a plain string — it contains no metacharacters — <b>locate</b> displays all file names in the database that contain that string anywhere. If a pattern does contain metacharacters, <b>locate</b> only displays file names that match the pattern exactly. As a result, patterns that contain metacharacters should usually begin with a `*', and will most often end with one as well. The exceptions are patterns that are intended to explicitly match the beginning or end of a file name.</p>
<p>The file name databases contain lists of files that were on the system when the databases were last updated. The system administrator can choose the file name of the default database, the frequency with which the databases are updated, and the directories for which they contain entries; see <b>updatedb</b>(1).</p>
<p>If <b>locate</b>'s output is going to a terminal, unusual characters in the output are escaped in the same way as for the -print action of the <b>find</b> command. If the output is not going to a terminal, file names are printed exactly as-is.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-0, --null</i></dt> 
<dd>Use ASCII NUL as a separator, instead of newline.</dd> 
<dt><i>-A, --all</i></dt> 
<dd>Print only names which match all non-option arguments, not those matching one or more non-option arguments.</dd> 
<dt><i>-b, --basename</i></dt> 
<dd>Results are considered to match if the pattern specified matches the final component of the name of a file as listed in the database. This final component is usually referred to as the `base name'.</dd> 
<dt><i>-c, --count</i></dt> 
<dd>Instead of printing the matched filenames, just print the total number of matches we found, unless --<i>print</i> (-p) is also present.</dd> 
<dt><i>-d <i>path</i>, --database=<i>path</i></i></dt> 
<dd>Instead of searching the default file name database, search the file name databases in <i>path</i>, which is a colon-separated list of database file names. You can also use the environment variable <b>LOCATE_PATH</b> to set the list of database files to search. The option overrides the environment variable if both are used. Empty elements in the path are taken to be synonyms for the file name of the default database. A database can be supplied on standard input, using `-' as an element of <i>path</i>. If more than one element of <i>path</i> is `-', later instances are ignored (and a warning message is printed).</dd>
<dd>The file name database format changed starting with GNU <b>find</b> and <b>locate</b> version 4.0 to allow machines with different byte orderings to share the databases. This version of <b>locate</b> can automatically recognize and read databases produced for older versions of GNU <b>locate</b> or Unix versions of <b>locate</b> or <b>find</b>. Support for the old locate database format will be discontinued in a future release.</dd></dl>
<dl> 
<dt><i>-e, --existing</i></dt> 
<dd>Only print out such names that currently exist (instead of such names that existed when the database was created). Note that this may slow down the program a lot, if there are many matches in the database. If you are using this option within a program, please note that it is possible for the file to be deleted after <b>locate</b> has checked that it exists, but before you use it.</dd> 
<dt><i>-E, --non-existing</i></dt> 
<dd>Only print out such names that currently do not exist (instead of such names that existed when the database was created). Note that this may slow down the program a lot, if there are many matches in the database.</dd> 
<dt><i>--help</i></dt> 
<dd>Print a summary of the options to <b>locate</b> and exit.</dd> 
<dt><i>-i, --ignore-case</i></dt> 
<dd>Ignore case distinctions in both the pattern and the file names.</dd> 
<dt><i>-l N, --limit=N</i></dt> 
<dd>Limit the number of matches to N. If a limit is set via this option, the number of results printed for the -c option will never be larger than this number.</dd> 
<dt><i>-L, --follow</i></dt> 
<dd>If testing for the existence of files (with the -e or -E options), consider broken symbolic links to be non-existing. This is the default.</dd> 
<dt><i>--max-database-age D</i></dt> 
<dd>Normally, <b>locate</b> will issue a warning message when it searches a database which is more than 8 days old. This option changes that value to something other than 8. The effect of specifying a negative value is undefined.</dd> 
<dt><i>-m, --mmap</i></dt> 
<dd>Accepted but does nothing, for compatibility with BSD <b>locate</b>.</dd> 
<dt><i>-P, -H, --nofollow</i></dt> 
<dd>If testing for the existence of files (with the -e or -E options), treat broken symbolic links as if they were existing files. The -H form of this option is provided purely for similarity with <b>find</b>; the use of -P is recommended over -H.</dd> 
<dt><i>-p, --print</i></dt> 
<dd>Print search results when they normally would not, because of the presence of --statistics (-S) or --count (-c).</dd> 
<dt><i>-r, --regex</i></dt> 
<dd>The pattern specified on the command line is understood to be a regular expression, as opposed to a glob pattern. The Regular expressions work in the same was as in <b>emacs</b> except for the fact that &quot;.&quot; will match a newline. GNU <b>find</b> uses the same regular expressions. Filenames whose full paths match the specified regular expression are printed (or, in the case of the -c option, counted). If you wish to anchor your regular expression at the ends of the full path name, then as is usual with regular expressions, you should use the characters ^ and $ to signify this.</dd> 
<dt><i>--regextype R</i></dt> 
<dd>Use regular expression dialect R. Supported dialects include `findutils-default', `posix-awk', `posix-basic', `posix-egrep', `posix-extended', `posix-minimal-basic', `awk', `ed', `egrep', `emacs', `gnu-awk', `grep' and `sed'. See the Texinfo documentation for a detailed explanation of these dialects.</dd> 
<dt><i>-s, --stdio</i></dt> 
<dd>Accepted but does nothing, for compatibility with BSD <b>locate</b>.</dd> 
<dt><i>-S, --statistics</i></dt> 
<dd>Print various statistics about each locate database and then exit without performing a search, unless non-option arguments are given. For compatibility with BSD, -S is accepted as a synonym for --statistics. However, the output of <b>locate -S</b> is different for the GNU and BSD implementations of <b>locate</b>.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the version number of <b>locate</b> and exit.</dd> 
<dt><i>-w, --wholename</i></dt> 
<dd>Match against the whole name of the file as listed in the database. This is the default.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LOCATE_PATH</b></dt> 
<dd>Colon-separated list of databases to search. If the value has a leading or trailing colon, or has two colons in a row, you may get results that vary between different versions of <b>locate</b>.</dd>
</dl> <h2>HISTORY</h2>
<p>The <b>locate</b> program started life as the BSD fast find program, contributed to BSD by James A. Woods. This was described by his paper <i>Finding Files Fast</i> which was published in Usenix <i>;login:</i>, Vol 8, No 1, February/March, 1983, pp. 8-10. When the <b>find</b> program began to assume a default <b>-print</b> action if no action was specified, this changed the interpretation of <b>find</b> <b>pattern</b>. The BSD developers therefore moved the fast find functionality into <b>locate</b>. The GNU implementation of <b>locate</b> appears to be derived from the same code.</p>
<p>Significant changes to <b>locate</b> in reverse order:</p>

<table> <tr> <td>4.3.7</td> <td>Byte-order independent support for old database format</td> </tr> <tr> <td rowspan="2">4.3.3</td> <td>locate <i>-i</i> supports multi-byte characters correctly</td> </tr> <tr> <td>Introduced <i>--max_db_age</i></td> </tr> <tr> <td>4.3.2</td> <td>Support for the slocate database format</td> </tr> <tr> <td>4.2.22</td> <td>Introduced the <i>--all</i> option</td> </tr> <tr> <td>4.2.15</td> <td>Introduced the <i>--regex</i> option</td> </tr> <tr> <td>4.2.14</td> <td>Introduced options <i>-L, -P, -H</i></td> </tr> <tr> <td>4.2.12</td> <td>Empty items in <b>LOCATE_PATH</b> now indicate the default database</td> </tr> <tr> <td>4.2.11</td> <td>Introduced the <i>--statistics</i> option</td> </tr> <tr> <td>4.2.4</td> <td>Introduced <i>--count</i> and <i>--limit</i></td> </tr> <tr> <td>4.2.0</td> <td>Glob characters cause matching against the whole file name</td> </tr> <tr> <td>4.0</td> <td>Introduced the LOCATE02 database format</td> </tr> <tr> <td>3.7</td> <td>Locate can search multiple databases</td> </tr>
</table> <h2>BUGS</h2>
<p>The <b>locate</b> database correctly handles filenames containing newlines, but only if the system's sort command has a working <i>-z</i> option. If you suspect that <b>locate</b> may need to return filenames containing newlines, consider using its <i>--null</i> option.</p> <h2>REPORTING BUGS</h2>
<p>GNU findutils online help: &lt;https://www.gnu.org/software/findutils/#get-help&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p>
<p>Report any other issue via the form at the GNU Savannah bug tracker:</p>
<p>&lt;https://savannah.gnu.org/bugs/?group=findutils&gt;</p><p>General topics about the GNU findutils package are discussed at the <i>bug-findutils</i> mailing list:</p><p>&lt;https://lists.gnu.org/mailman/listinfo/bug-findutils&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994–2026 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b>updatedb</b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3), <b>locatedb</b>(5)</p>
<p>Full documentation &lt;https://www.gnu.org/software/findutils/locate&gt; <br/> or available locally via: <b>info locate</b></p>

---
title: "plocate(1)"
name: "plocate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plocate/"
description: "plocate – find files by name, quickly"
---

<p>plocate – find files by name, quickly</p>
 <h2>SYNOPSIS</h2>
<pre><code>plocate [OPTION]... PATTERN...</code></pre><h2>DESCRIPTION</h2>
<p><b>plocate</b> finds all files on the system matching the given pattern (or all of the patterns if multiple are given). It does this by means of an index made by <b><a href="/docs/linux/man/8-updatedb/">updatedb</a></b>(8) or (less commonly) converted from another index by <b>plocate-build</b>(8).</p>
<p>plocate is largely argument-compatible with <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1), but is significantly faster. In particular, it rarely needs to scan through its entire database, unless the pattern is very short (less than three bytes) or you want to search for a regular expression. It does not try to maintain compatibility with BSD locate, or non-UTF-8 filenames and locales. Most I/O is done asynchronously, but the results are synchronized so that output comes in the same order every time.</p>
<p>When multiple patterns are given, <b>plocate</b> will search for files that match <i>all</i> of them. This is the main incompatibility with <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1), which searches for files that match one or more patterns, unless the -A option is given.</p>
<p>By default, patterns are taken to be substrings to search for. If at least one non-escaped globbing metacharacter (*, ? or []) is given, that pattern is instead taken to be a glob pattern (which means it needs to start and end in * for a substring match). If <b>--regexp</b> is given, patterns are instead taken to be (non-anchored) POSIX basic regular expressions, and if <b>--regex</b> is given, patterns are taken to be POSIX extended regular expressions. All of this matches <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1) behavior.</p>
<p>Like <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1), <b>plocate</b> shows all files visible to the calling user (by virtue of having read and execute permissions on all parent directories), and none that are not, by means of running with the setgid bit set to access the index (which is built as root), but by testing visibility as the calling user.</p>
 <h2>EXIT STATUS</h2>
<p><b>plocate</b> exits with 0 to indicate that a match was found or that <b>--help</b> or <b>--version</b> were passed. Otherwise, <b>plocate</b> exits with status code 1, indicating that an error occurred or that no matches were found.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Ignored for compatibility with <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1).  </dd> 
<dt><b>-b</b>, <b>--basename</b></dt> 
<dd>Match only against the file name portion of the path name, ie., the directory names will be excluded from the match (but still printed). This does not speed up the search, but can suppress uninteresting matches.  </dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Do not print each match. Instead, count them, and print out a total number at the end.  </dd> 
<dt><b>-d</b>, <b>--database</b> <i>DBPATH</i></dt> 
<dd>Find matches in the given database, instead of <b>/var/lib/plocate/plocate.db</b>. This argument can be given multiple times, to search multiple databases. It is also possible to give multiple databases in one argument, separated by <b>:</b>. (Any character, including : and \, can be escaped by prepending a \.)  </dd> 
<dt><b>-e</b>, <b>--existing</b></dt> 
<dd>Print only entries that refer to files existing at the time <b>locate</b> is run. Note that unlike <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1), symlinks are not followed by default (and indeed, there is no option to change this).  </dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>Do a case-insensitive match as given by the current locale (default is case-sensitive, byte-by-byte match). Note that <b>plocate</b> does not support the full range of Unicode case folding rules; in particular, searching for <i>ß</i> will not give you matches on <i>ss</i> even in a German locale. Also note that this option will be somewhat slower than a case-sensitive match, since it needs to generate more candidates for searching the index.  </dd> 
<dt><b>-p</b>, <b>--ignore-spaces</b></dt> 
<dd>Ignore punctuation and spaces when matching patterns.  </dd> 
<dt><b>-l</b>, <b>--limit</b> <i>LIMIT</i></dt> 
<dd>Stop searching after <i>LIMIT</i> matches have been found. If <b>--count</b> is given, the number printed out will be at most <i>LIMIT</i>.  </dd> 
<dt><b>-N</b>, <b>--literal</b></dt> 
<dd>Print entry names without quoting. Normally, <b>plocate</b> will escape special characters in filenames, so that they are safe for consumption by typical shells (similar to the GNU coreutils <i>shell-escape-always</i> quoting style), unless printing to a pipe, but this options will turn off such quoting.  </dd> 
<dt><b>-0</b>, <b>--null</b></dt> 
<dd>Instead of writing a newline after every match, write a NUL (ASCII 0). This is useful for creating unambiguous output when it is to be processed by other tools (like <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1)), as filenames are allowed to contain embedded newlines.  </dd> 
<dt><b>-r</b>, <b>--regexp</b></dt> 
<dd>Patterns are taken to be POSIX basic regular expressions. See <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) for more information. Note that this forces a linear scan through the entire database, which is slow.  </dd> 
<dt><b>--regex</b></dt> 
<dd>Like <b>--regexp</b>, but patterns are instead taken to be POSIX <i>extended</i> regular expressions.  </dd> 
<dt><b>-w</b>, <b>--wholename</b></dt> 
<dd>Match against the entire path name. This is the default, so unless <b>-b</b> is given first (see above), it will not do anything. This option thus exists only as compatibility with <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1).  </dd> 
<dt><b>--help</b></dt> 
<dd>Print out usage information, then exit successfully.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print out version information, then exit successfully.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LOCATE_PATH</b></dt> 
<dd>If given, appended after the list of <b>--database</b> paths (whether an explicit is given or the default is used). Colon-delimiting and character escaping follows the same rules as for <b>--database</b>.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Steinar H. Gunderson &lt;steinar+plocate@gunderson.no&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>plocate-build</b>(8), <b><a href="/docs/linux/man/1-mlocate/">mlocate</a></b>(1), <b><a href="/docs/linux/man/8-updatedb/">updatedb</a></b>(8)</p>

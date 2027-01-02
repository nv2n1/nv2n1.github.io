---
title: "hfst-grep(1)"
name: "hfst-grep"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfst-grep/"
description: "hfst-grep – =Search for PATTERN in each FILE or standard input."
---

<p>hfst-grep – =Search for PATTERN in each FILE or standard input.</p> <h2>SYNOPSIS</h2>
<pre><code>hfst-grep [OPTIONS...] PATTERN [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Search for PATTERN in each FILE or standard input. Pattern is, by default, a Xerox regular expression (XRE). Example: hfst-grep 'h e l l o % w o r l d' menu.h menu.c</p> <h3>Common options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version info</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbosely while processing</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Only print fatal erros and requested output</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Alias of <b>--quiet</b></dd> 
<dt><b>-9</b>, <b>--format</b>=<i>TYPE</i></dt> 
<dd>compile expressions to TYPE automata</dd>
</dl> <h3>Regexp selection and interpretation:</h3>
<dl> 
<dt><b>-E</b>, <b>--extended-regexp</b></dt> 
<dd>PATTERN is an extended regular expression (ERE)</dd> 
<dt><b>-F</b>, <b>--fixed-strings</b></dt> 
<dd>PATTERN is a set of newline-separated fixed strings</dd> 
<dt><b>-G</b>, <b>--basic-regexp</b></dt> 
<dd>PATTERN is a basic regular expression (BRE)</dd> 
<dt><b>-P</b>, <b>--perl-regexp</b></dt> 
<dd>PATTERN is a Perl regular expression</dd> 
<dt><b>-X</b>, <b>--xerox-regexp</b></dt> 
<dd>PATTERN is a Xerox regulare expression</dd> 
<dt><b>-e</b>, <b>--regexp</b>=<i>PATTERN</i></dt> 
<dd>use PATTERN for matching</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>obtain PATTERN from FILE</dd> 
<dt><b>-I</b>, <b>--ignore-case</b></dt> 
<dd>ignore case distinctions</dd> 
<dt><b>-w</b>, <b>--word-regexp</b></dt> 
<dd>force PATTERN to match only whole words</dd> 
<dt><b>-x</b>, <b>--line-regexp</b></dt> 
<dd>force PATTERN to match only whole lines</dd> 
<dt><b>-z</b>, <b>--null-data</b></dt> 
<dd>a data line ends in 0 byte, not newline</dd>
</dl> <h3>Miscellaneous options:</h3>
<dl> 
<dt><b>--no-messages</b></dt> 
<dd>suppress error messages</dd> 
<dt><b>--invert-match</b></dt> 
<dd>select non-matching lines</dd>
</dl> <h3>Output control:</h3>
<dl> 
<dt><b>-m</b>, <b>--max-count</b>=<i>NUM</i></dt> 
<dd>stop after NUM matches\n <b>-b</b>, <b>--byte-offset</b> print the byte offset with output lines</dd> 
<dt><b>-n</b>, <b>--line-number</b></dt> 
<dd>print line number with output lines</dd> 
<dt><b>--line-buffered</b></dt> 
<dd>flush output on every line</dd> 
<dt><b>-H</b>, <b>--with-filename</b></dt> 
<dd>print the filename for each match</dd> 
<dt><b>-h</b>, <b>--no-filename</b></dt> 
<dd>suppress the prefixing filename on output</dd> 
<dt><b>--label</b>=<i>LABEL</i></dt> 
<dd>print LABEL as filename for standard input</dd> 
<dt><b>-o</b>, <b>--only-matching</b></dt> 
<dd>show only the part of a line matching PATTERN</dd> 
<dt><b>--binary-files</b>=<i>TYPE</i></dt> 
<dd>assume that binary files are TYPE; TYPE is `binary', `text', or `without-match'</dd> 
<dt><b>-a</b>, <b>--text</b></dt> 
<dd>equivalent to <b>--binary-files</b>=<i>text</i></dd> 
<dt><b>-d</b>, <b>--directories</b>=<i>ACTION</i></dt> 
<dd>how to handle directories; ACTION is `read', `recurse', or `skip'</dd> 
<dt><b>-D</b>, <b>--devices</b>=<i>ACTION</i></dt> 
<dd>how to handle devices, FIFOs and sockets; ACTION is `read' or `skip'</dd> 
<dt><b>-R</b>, <b>-r</b>, <b>--recursive</b></dt> 
<dd>equivalent to <b>--directories</b>=<i>recurse</i></dd> 
<dt><b>--include</b>=<i>FILE_PATTERN</i></dt> 
<dd>search only files that match FILE_PATTERN</dd> 
<dt><b>--exclude</b>=<i>FILE_PATTERN</i></dt> 
<dd>skip files and directories matching FILE_PATTERN</dd> 
<dt><b>--exclude-from</b>=<i>FILE</i></dt> 
<dd>skip files matching any file pattern from FILE</dd> 
<dt><b>--exclude-dir</b>=<i>PATTERN</i></dt> 
<dd>directories that match PATTERN will be skipped</dd> 
<dt><b>-L</b>, <b>--files-without-match</b></dt> 
<dd>print only names of FILEs containing no match</dd> 
<dt><b>-l</b>, <b>--files-with-matches</b></dt> 
<dd>print only names of FILEs containing matches</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>print only a count of matching lines per FILE</dd> 
<dt><b>-T</b>, <b>--initial-tab</b></dt> 
<dd>make tabs line up (if needed)</dd> 
<dt><b>-Z</b>, <b>--null</b></dt> 
<dd>print 0 byte after FILE name</dd>
</dl> <h3>Context control:</h3>
<dl> 
<dt><b>-B</b>, <b>--before-context</b>=<i>NUM</i></dt> 
<dd>print NUM lines of leading context</dd> 
<dt><b>-A</b>, <b>--after-context</b>=<i>NUM</i></dt> 
<dd>print NUM lines of trailing context</dd> 
<dt><b>-C</b>, <b>--context</b>=<i>NUM</i></dt> 
<dd>print NUM lines of output context</dd>
</dl>
<p><b>--color</b>[=<i>WHEN</i>],</p>
<dl> 
<dt><b>--colour</b>[=<i>WHEN</i>]</dt> 
<dd>use markers to highlight the matching strings; WHEN is `always', `never', or `auto'</dd> 
<dt><b>-U</b>, <b>--binary</b></dt> 
<dd>do not strip CR characters at EOL (MSDOS)</dd> 
<dt><b>-u</b>, <b>--unix-byte-offsets</b></dt> 
<dd>report offsets as if CRs were not there (MSDOS)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hfst-bugs@helsinki.fi&gt; or directly to our bug tracker at: &lt;https://github.com/hfst/hfst/issues&gt; hfst-grep home page: &lt;https://github.com/hfst/hfst/wiki/HfstGrep&gt; <br/> General help using HFST software: &lt;https://github.com/hfst/hfst/wiki&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 University of Helsinki, License GPLv3: GNU GPL version 3 &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>

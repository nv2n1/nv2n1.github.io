---

title: "ssgrep(1)"
name: "ssgrep"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssgrep/"
description: "ssgrep – search spreadsheets for strings"
---

<p>ssgrep – search spreadsheets for strings</p>
 <h2>SYNOPSIS</h2>
<pre><code>ssgrep [OPTIONS] [FILES]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>ssgrep</b> command.</p>
<p><b>ssgrep</b> is a command line utility to search for strings in spreadsheets of any format supported by gnumeric. Without any output modifying options, <b>ssgrep</b> prints one line for each match. A match consists of the matching content of a cell or, if the <b>-R</b> option is given, the matching expression result of a cell.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with single letter options starting with a single dash (`-') and longer options starting with two dashes (`--').</p>
 <h3>Options controlling input file handling</h3>
<dl> 
<dt><b>--recalc</b></dt> 
<dd>Recalculate all cells  </dd>
</dl> <h3>Options controlling patterns and pattern matching</h3>
<dl> 
<dt><b>-f, --keyword-file=<i>FILE</i></b></dt> 
<dd>The path to a text file containing one key per line</dd> 
<dt><b>-i, --ignore-case</b></dt> 
<dd>Ignore differences in letter case</dd> 
<dt><b>-w, --word-regexp</b></dt> 
<dd>Match only whole words</dd> 
<dt><b>-F, --fixed-strings</b></dt> 
<dd>Pattern is a set of fixed strings</dd> 
<dt><b>-R, --search-results</b></dt> 
<dd>Search results of expressions too</dd> 
<dt><b>-v, --invert-match</b></dt> 
<dd>Search for cells that do not match  </dd>
</dl> <h3>Options controlling output in general</h3>
<dl> 
<dt><b>-c, --count</b></dt> 
<dd>Only print a count of matches per file</dd> 
<dt><b>-L, --files-without-matches</b></dt> 
<dd>Print filenames without matches</dd> 
<dt><b>-l, --files-with-matches</b></dt> 
<dd>Print filenames with matches</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress all normal output</dd> 
<dt><b>-H, --with-filename</b></dt> 
<dd>Print the filename for each match</dd> 
<dt><b>-h, --without-filename</b></dt> 
<dd>Do not print the filename for each match</dd> 
<dt><b>-n, --print-locus</b></dt> 
<dd>Print the location of each match</dd> 
<dt><b>-T, --print-type</b></dt> 
<dd>Print the location type of each match  </dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display ssgrep's version</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Display the supported options</dd> 
<dt><b>--usage</b></dt> 
<dd>Display a brief usage message  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To search for the string &quot;SUM&quot; in the file <i>foo.gnumeric</i> :</p>
<p><b>ssgrep</b> <i>SUM</i> <i>foo.gnumeric</i></p>
<p>To search for the strings from the file <i>keywords</i> in the spreadsheet <i>foo.xls</i> :</p>
<p><b>ssgrep</b> <b>--keyword-file=</b><i>keywords</i> <i>foo.xls</i></p>

 <h2>LICENSE</h2>
<p><b>ssgrep</b> is licensed under the terms of the General Public License (GPL), version 2 or 3. For information on this license look at the source code that came with the software or see the GNU project page ⟨URL: http://www.gnu.org ⟩.</p>
 <h2>COPYRIGHT</h2>
<p>The copyright on <b>ssgrep</b> and the <b>gnumeric</b> software and source code is held by the individual authors as is documented in the source code.</p>
 <h2>AUTHOR</h2>
<p><b>ssgrep</b>'s primary author is Jody Goldberg &lt;jody@gnome.org&gt;; <b>ssgrep</b> builds on the <b>gnumeric</b> codebase.</p>
<p>The initial version of this manpage was based on ssindex.1 by J.H.M. Dassen (Ray) &lt;jdassen@debian.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-beagled/">beagled</a></b>(1), <b><a href="/docs/linux/man/1-gnumeric/">gnumeric</a></b>(1), <b><a href="/docs/linux/man/1-ssconvert/">ssconvert</a></b>(1), <b><a href="/docs/linux/man/1-ssdiff/">ssdiff</a></b>(1) <b><a href="/docs/linux/man/1-ssindex/">ssindex</a></b>(1)</p>
<p>The Gnumeric Homepage ⟨URL: http://www.gnome.org/projects/gnumeric/ ⟩.</p>
<p>The GNOME project page ⟨URL: http://www.gnome.org/ ⟩.</p>

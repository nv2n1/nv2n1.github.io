---

title: "wdiff(1)"
name: "wdiff"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdiff/"
description: "wdiff – display word differences between text files"
---

<p>wdiff – display word differences between text files</p> <h2>SYNOPSIS</h2>
<pre><code>wdiff [OPTION]... FILE1 FILE2
  
  wdiff -d [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>wdiff - Compares words in two files and report differences.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-C</b>, <b>--copyright</b></dt> 
<dd>display copyright then exit</dd> 
<dt><b>-1</b>, <b>--no-deleted</b></dt> 
<dd>inhibit output of deleted words</dd> 
<dt><b>-2</b>, <b>--no-inserted</b></dt> 
<dd>inhibit output of inserted words</dd> 
<dt><b>-3</b>, <b>--no-common</b></dt> 
<dd>inhibit output of common words</dd> 
<dt><b>-a</b>, <b>--auto-pager</b></dt> 
<dd>automatically calls a pager</dd> 
<dt><b>-d</b>, <b>--diff-input</b></dt> 
<dd>use single unified diff as input</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help then exit</dd> 
<dt><b>-i</b>, <b>--ignore-case</b></dt> 
<dd>fold character case while comparing</dd> 
<dt><b>-l</b>, <b>--less-mode</b></dt> 
<dd>variation of printer mode for &quot;less&quot;</dd> 
<dt><b>-n</b>, <b>--avoid-wraps</b></dt> 
<dd>do not extend fields through newlines</dd> 
<dt><b>-p</b>, <b>--printer</b></dt> 
<dd>overstrike as for printers</dd> 
<dt><b>-s</b>, <b>--statistics</b></dt> 
<dd>say how many words deleted, inserted etc.</dd> 
<dt><b>-t</b>, <b>--terminal</b></dt> 
<dd>use termcap as for terminal displays</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display program version then exit</dd> 
<dt><b>-w</b>, <b>--start-delete</b>=<i>STRING</i></dt> 
<dd>string to mark beginning of delete region</dd> 
<dt><b>-x</b>, <b>--end-delete</b>=<i>STRING</i></dt> 
<dd>string to mark end of delete region</dd> 
<dt><b>-y</b>, <b>--start-insert</b>=<i>STRING</i></dt> 
<dd>string to mark beginning of insert region</dd> 
<dt><b>-z</b>, <b>--end-insert</b>=<i>STRING</i></dt> 
<dd>string to mark end of insert region</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Some options that used to provide some unique functionality are no longer recommended, but still recognized for the sake of backwards compatibility.</p>
<dl> 
<dt><b>-K</b>, <b>--no-init-term</b></dt> 
<dd>Now synonymous to <i>--terminal</i>, which never initializes the terminal.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Franc,ois Pinard &lt;pinard@iro.umontreal.ca&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;wdiff-bugs@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992, 1997, 1998, 1999, 2009, 2010, 2011, 2012 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>wdiff</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>wdiff</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info wdiff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

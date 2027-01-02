---
title: "dwfilter(1)"
name: "dwfilter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dwfilter/"
description: "dwfilter – reformat text with dwdiff for further processing"
---

<p>dwfilter – reformat text with dwdiff for further processing</p> <h2>SYNOPSIS</h2>
<pre><code>dwfilter [OPTIONS] OLD FILE NEW FILE POST PROCESSOR [POST PROCESSOR OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>dwfilter</b> reformats the text in the old file according to the contents of the new file (or vice versa) and subsequently passes the reformated old file and the new file through a secondary filter. It's main use is to allow visual diff programs such as <b>meld</b> and <b>kdiff3</b> to be used, even though a text file has been reformated after editing. A further use is to allow the creation of small patches even when the new text has been reformated. <b>dwfilter</b> uses <b>dwdiff</b> for reformatting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reformat the new file based on the contents of the old file instead of the default where the old file is reformated based on the contents of the new file.</dd>
</dl>
<p><b>dwfilter</b> accepts the following <b>dwdiff</b> options:</p>

<p><b>-d</b> <i>delimiters</i>, <b>--delimiters</b>=<i>delimiters</i>
<br/>
<b>-P</b>, <b>--punctuation</b>
<br/>
<b>-W</b> <i>whitespace</i>, <b>--white-space</b>=<i>whitespace</i>
<br/>
<b>-i</b>, <b>--ignore-case</b>
<br/>
<b>-I</b>, <b>--ignore-formatting</b>
<br/>
<b>-D</b> <i>option</i>, <b>--diff-option</b>=<i>option</i>
<br/>
<b>-C</b><i>num</i>, <b>--context</b>=<i>num</i>
<br/>
<b>-m</b><i>num</i>, <b>--match-context</b>=<i>num</i>
<br/>
<b>--aggregate-changes</b>
<br/>
<b>--wdiff-output</b>
<br/>
<b>-A</b> <i>algorithm</i>, <b>--algorithm</b>=<i>algorithm</i>
<br/>
<b>--profile</b>=<i>name</i>, <b>--no-profile</b></p>
<p>See the <b>dwdiff</b> manual page for the meaning.</p>
<p>A single dash (-) as a file can be used to denote standard input. Only one file can be read from standard input. To stop <b>dwfilter</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which <b>dwfilter</b> will interpret any following arguments as files to read.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>dwdiff</b> &lt;http://os.ghalkes.nl/dwdiff.html&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;dwdiff@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2010 G.P. Halkes <br/> dwdiff is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/dwdiff-$VERSION$.</p> <h2>SEE ALSO</h2>
<p><b>dwdiff</b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-meld/">meld</a></b>(1), <b>kdiff3</b>(1)</p>

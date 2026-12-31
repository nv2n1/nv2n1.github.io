---

title: "ssdiff(1)"
name: "ssdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssdiff/"
description: "ssdiff – compare two spreadsheets"
---

<p>ssdiff – compare two spreadsheets</p>
 <h2>SYNOPSIS</h2>
<pre><code>ssdiff [OPTIONS] OLDFILE NEWFILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>ssdiff</b> command.</p>
<p><b>ssdiff</b> is a command line utility to compare two spreadsheets and list their differences</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with single letter options starting with a single dash (`-') and longer options starting with two dashes (`--').</p>
 <h3>Output options</h3>
<dl> 
<dt><b>-x, --xml</b></dt> 
<dd>Display differences in xml format  </dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display ssdiff's version</dd> 
<dt><b>-?, --help</b></dt> 
<dd>Display the supported options  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To compare an old version of a file with a newer file, run:</p>
<p><b>ssdiff</b> <i>old.gnumeric</i> <i>new.gnumeric</i></p>
<p>The exit code will be 0 if no differences were found, 1 if differences were found, and 2 in case of trouble.</p>

 <h2>LICENSE</h2>
<p><b>ssdiff</b> is licensed under the terms of the General Public License (GPL), version 2 or 3. For information on this license look at the source code that came with the software or see the GNU project page ⟨URL: http://www.gnu.org ⟩.</p>
 <h2>COPYRIGHT</h2>
<p>The copyright on <b>ssdiff</b> and the <b>gnumeric</b> software and source code is held by the individual authors as is documented in the source code.</p>
 <h2>AUTHOR</h2>
<p><b>ssdiff</b>'s primary author is Morten Welinder &lt;terra@gnome.org&gt;; <b>ssdiff</b> builds on the <b>gnumeric</b> codebase.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnumeric/">gnumeric</a></b>(1), <b><a href="/docs/linux/man/1-ssconvert/">ssconvert</a></b>(1), <b><a href="/docs/linux/man/1-ssindex/">ssindex</a></b>(1) <b><a href="/docs/linux/man/1-ssgrep/">ssgrep</a></b>(1)</p>
<p>The Gnumeric Homepage ⟨URL: http://www.gnome.org/projects/gnumeric/ ⟩.</p>
<p>The GNOME project page ⟨URL: http://www.gnome.org/ ⟩.</p>

---
title: "colordiff-git(1)"
name: "colordiff-git"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colordiff-git/"
description: "colordiff – a tool to colorize diff output"
---

<p>colordiff – a tool to colorize <b>diff</b> output</p> <h2>SYNOPSIS</h2>
<pre><code>colordiff [diff options] [colordiff options] {file1} {file2}</code></pre><h2>DESCRIPTION</h2>
<p>colordiff is a wrapper for <b>diff</b> and produces the same output as <b>diff</b> but with coloured syntax highlighting at the command line to improve readability. The output is similar to how a <b>diff</b>-generated patch might appear in Vim or Emacs with the appropriate syntax highlighting options enabled. The colour schemes can be read from a central configuration file or from a local user ~/.colordiffrc file.</p>
<p>colordiff makes use of ANSI colours and as such will only work when ANSI colours can be used - typical examples are xterms and Eterms, as well as console sessions.</p>
<p>colordiff has been tested on various flavours of Linux and under OpenBSD, but should be broadly portable to other systems.</p> <h2>USAGE</h2>
<p>Use colordiff wherever you would normally use <b>diff</b>, or instead pipe output to colordiff:</p>
<p>For example:</p>
 <pre>$ colordiff file1 file2
$ diff -u file1 file2 | colordiff</pre> <p>You can pipe the output to 'less', using the '-R' option (some systems or terminal types may get better results using '-r' instead), which keeps the colour escape sequences, otherwise displayed incorrectly or discarded by 'less':</p>
 <pre>$ diff -u file1 file2 | colordiff | less -R</pre> <p>If you want to force disable colour escape sequences (for example pipe the output to <b>patch</b>), you can use option '--color=no' to do so:</p>
 <pre>$ diff -u file1 file2 | colordiff --color=no | patch -p0 -d another-working-dir</pre> <p>If you have <b>wdiff</b> installed, colordiff will correctly colourise the added and removed text, provided that the '-n' option is given to <b>wdiff</b>:</p>
 <pre>$ wdiff -n file1 file2 | colordiff</pre> <p>You may find it useful to make <b>diff</b> automatically call <b>colordiff</b>. Add the following line to ~/.bashrc (or equivalent):</p>
 <pre>alias diff=colordiff</pre> <p>Any options passed to colordiff are passed through to <b>diff</b> except for the colordiff-specific option 'difftype', e.g.</p>
 <pre>colordiff --difftype=debdiff file1 file2</pre> <p>Valid values for 'difftype' are: diff, diffc, diffu, diffy, wdiff, debdiff; these correspond to plain diffs, context diffs, unified diffs, side-by-side diffs, wdiff output and debdiff output respectively. Use these overrides when colordiff is not able to determine the diff-type automatically.</p>
<p>Alternatively, a construct such as 'cvs diff SOMETHING | colordiff' can be included in ~/.bashrc as follows:</p>
 <pre>function cvsdiff () { cvs diff $@ | colordiff; }</pre> <p>Or, combining the idea above using 'less':</p>
 <pre>function cvsdiff () { cvs diff $@ | colordiff |less -R; }</pre> <p>Note that the function name, cvsdiff, can be customized.</p>
<p>By default colordiff returns the exit code of the underlying diff invocation (if there is one), but there are some circumstances where it is useful to force colordiff's exit code to be zero: to do this use the option '--fakeexitcode':</p>
 <pre>colordiff --fakeexitcode ...</pre>  <h2>OPTIONS</h2>
<p>colordiff will send most options through to diff, but there are various colordiff-specific options which can be used:</p>
<p>--help</p>
<p>Show these colordiff-specific options</p>
<p>--color=(yes|no)</p>
<p>Force (or suppress) display of colours in output</p>
<p>--color=patches=(yes|no)</p>
<p>Force (or suppress) inclusion of colour codes in patch output</p>
<p>--color-term-output-only</p>
<p>Force colour to only appear in terminal output</p>
<p>--difftype=DIFFTYPE</p>
<p>Force difftype detection to specified format. DIFFTYPE can be: diff, diffc, diffu, diffy, debdiff, wdiff</p>
<p>--(no)banner</p>
<p>Show (or suppress) the colordiff banner</p> <h2>FILES</h2>
<p>/etc/colordiffrc</p>
<p>Central configuration file. User-specific settings can be enabled by copying this file to ~/.colordiffrc and making the appropriate changes.</p>
<p>colordiffrc-lightbg</p>
<p>Alternate configuration template for use with terminals having light backgrounds. Copy this to /etc/colordiffrc or ~/.colordiffrc and customize.</p>
<p>colordiffrc-gitdiff</p>
<p>Alternate configuration template for use with terminals having dark backgrounds, with colour defaults set to match the output of 'git diff'. Copy this to /etc/colordiffrc or ~/.colordiffrc and customize.</p> <h2>BUGS</h2>
<p>Bug reports and suggestions/patches to &lt;davee@sungate.co.uk&gt; please.</p> <h2>AUTHORS</h2>
<p><b>Dave Ewart</b></p>
<p>colordiff author and Debian packager</p>
<p><b>Graham Wilson</b></p>
<p>Manual page and XML source author</p>
<p><b>Colin Tuckley</b></p>
<p>Debian package sponsor</p>

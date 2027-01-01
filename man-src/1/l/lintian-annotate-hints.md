---
title: "lintian-annotate-hints(1)"
name: "lintian-annotate-hints"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lintian-annotate-hints/"
description: "lintian-annotate-hints – give detailed information about Lintian's error tags"
---

<p>lintian-annotate-hints – give detailed information about Lintian's error tags</p> <h2>SYNOPSIS</h2>
<pre><code>lintian-annotate-hints [log-file...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lintian-annotate-hints</b> command parses the EWI output of the <b>lintian</b> command and gives verbose information about the listed Lintian tags, or parses a Lintian override file and gives verbose information about the tags included.</p>
<p>If no log-file is specified on the command line, this command expects its input on stdin. Thus, the output of <b>lintian</b> can either be piped through <b>lintian-annotate-hints</b> or a log file produced by <b>lintian</b> can be processed with this command.</p>
<p>(Note, though, that the <b>lintian</b> command has a command line option <b>-i</b> to display the same results as <b>lintian-annotate-hints</b>, so you normally do not need to pipe the output of <b>lintian</b> through this command to see the extra information.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--annotate</b></dt> 
<dd>Read from standard input or any files specified on the command line and search the input for lines formatted like Lintian override entries. For each one that was found, display verbose information about that tag.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>--include-dir</b> dir</dt> 
<dd>Use dir as an additional &quot;Lintian root&quot;. The directory is expected have a similar layout to the LINTIAN_BASE (if it exists), but does not need to be a full self-contained root. <p>Unlike <b>lintian</b>, <b>lintian-annotate-hints</b> will <i>not</i> load any code from these additional directories.</p> <p>This option may appear more than once; each time adding an additional directory.</p> </dd> 
<dt><b>--profile</b> prof</dt> 
<dd>Use the severities from the vendor profile prof when displaying tags. If the profile name does not contain a slash, the default profile for that vendor is chosen. <p>If not specified, <b>annotate-lintian-hint</b> loads the best profile for the current vendor.</p> <p>Please Refer to the Lintian User Manual for the full documentation of profiles.</p> </dd> 
<dt><b>--user-dirs</b>, <b>--no-user-dirs</b></dt> 
<dd>By default, <b>lintian</b> will check <i>$HOME</i><i></i> and <i>/etc</i> for files supplied by the user or the local sysadmin (e.g. profiles). This default can be disabled (and re-enabled) by using <b>--no-user-dirs</b> (and <b>--user-dirs</b>, respectively). <p>These option can appear multiple times, in which case the of them to appear determines the result.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
<p>Richard Braakman &lt;dark@xs4all.nl&gt;</p>
<p>Christian Schwarz &lt;schwarz@monet.m.isar.de&gt;</p>

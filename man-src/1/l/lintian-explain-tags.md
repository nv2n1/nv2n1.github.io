---
title: "lintian-explain-tags(1)"
name: "lintian-explain-tags"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lintian-explain-tags/"
description: "lintian-explain-tags – offer more information about Lintian's tags"
---

<p>lintian-explain-tags – offer more information about Lintian's tags</p> <h2>SYNOPSIS</h2>
<pre><code>lintian-explain-tags tag ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lintian-explain-tags</b> command explains the named tags given on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--list-tags</b></dt> 
<dd>List all tags Lintian knows about in sorted order.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>--include-dir</b> dir</dt> 
<dd>Use dir as an additional &quot;Lintian root&quot;. The directory is expected have a similar layout to the LINTIAN_BASE (if it exists), but does not need to be a full self-contained root. <p>Unlike <b>lintian</b>, <b>lintian-explain-tags</b> will <i>not</i> load any code from these additional directories.</p> <p>This option may appear more than once; each time adding an additional directory.</p> </dd> 
<dt><b>--profile</b> prof</dt> 
<dd>Use the severities from the vendor profile prof when displaying tags. If the profile name does not contain a slash, the default profile for that vendor is chosen. <p>If not specified, <b>lintian-explain-tags</b> loads the best profile for the current vendor.</p> <p>Please Refer to the Lintian User Manual for the full documentation of profiles.</p> </dd> 
<dt><b>-t</b>, <b>--tag</b>, <b>--tags</b></dt> 
<dd>This option has no effect. It exists for historical reasons.</dd> 
<dt><b>--user-dirs</b>, <b>--no-user-dirs</b></dt> 
<dd>By default, <b>lintian</b> will check <i>$HOME</i><i></i> and <i>/etc</i> for files supplied by the user or the local sysadmin (e.g. profiles). This default can be disabled (and re-enabled) by using <b>--no-user-dirs</b> (and <b>--user-dirs</b>, respectively). <p>These option can appear multiple times, in which case the of them to appear determines the result.</p> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>If any of the tags specified were not found in the specified profile (or in the default profile), this command returns with exit code 1.</p>
<p>When all requested tags were found, it returns with exit code 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
<p>Richard Braakman &lt;dark@xs4all.nl&gt;</p>
<p>Christian Schwarz &lt;schwarz@monet.m.isar.de&gt;</p>

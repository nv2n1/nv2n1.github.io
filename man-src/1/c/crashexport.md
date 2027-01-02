---
title: "crashexport(1)"
name: "crashexport"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashexport/"
description: "crashexport – Export CrashMail configuration"
---

<p>crashexport – Export CrashMail configuration</p> <h2>SYNOPSIS</h2>
<pre><code>crashexport crashmail.prefs outputfile format [GROUP groups]</code></pre><h2>DESCRIPTION</h2>
<p>This command reads a CrashMail configuration file and creates an arealist.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>GROUP group</i></dt> 
<dd>Only areas in the specified groups are included.</dd>
</dl> <h2>FORMATS</h2>
<p>CrashExport can create lists in these formats:</p>
<dl> 
<dt><i>AREASBBS</i></dt> 
<dd>A standard areas.bbs file that can be read by many programs</dd> 
<dt><i>FORWARD</i></dt> 
<dd>A list of areas that can be used for forward-requests on other nodes. The file is a pure ASCII file where each line contains the name of the area and its description.</dd> 
<dt><i>FORWARDNODESC</i></dt> 
<dd>Same as FORWARD but without area descriptions.</dd> 
<dt><i>GOLDED</i></dt> 
<dd>Creates an area configuration file in GoldED format.</dd> 
<dt><i>TIMED</i></dt> 
<dd>Creates an area configuration file in timEd format.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><i>crashexport crashmail/crashmail.prefs golded.areas GOLDED</i></dt> 
<dd>Exports the configuration file <i>crashmail/crashmail.prefs</i> to a GoldEd area configuration in <i>golded.areas</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1)</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>

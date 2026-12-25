---
title: "paperspecs(5)"
name: "paperspecs"
section: "5"
letter: "p"
url: "/docs/linux/man/5-paperspecs/"
description: "paperspecs – paper size specifications"
---

<p><b>paperspecs</b> - paper size specifications</p> <h2>DESCRIPTION</h2>
<p>A CSV format list of the paper size specifications used by paper. Each line contains the following fields:</p>
<dl> 
<dt>NAME,WIDTH,HEIGHT,UNIT</dt> 

</dl>
<p>Valid units are: <b>pt</b> (PostScript points), <b>mm</b>, <b>in</b>.</p>
<p>A size may be defined more than once. Only the first definition is normally used. This means that the user's paperspecs file overrides sizes in the system file (see below).</p>
<p>Multiple definitions are also used to allow inexact definitions to be looked up by size. For example, the <b>LC_PAPER</b> mechanism available on some systems defines paper sizes in whole numbers of millimetres, which results in a definition for Letter size that does not exactly match the definition in inches.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/paperspecs</b></dt> 
<dd>System list of paper sizes.</dd> 
<dt><b>$XDG_CONFIG_HOME/paperspecs</b></dt> 
<dd>User's list of paper sizes. This is prepended to the system list.</dd>
</dl> <h2>BUGS</h2>
<p>The CSV format is restricted: quotes are not allowed; hence, fields cannot be escaped.</p> <h2>CREDITS</h2>
<p>The original list of paper names came from Ghostscript 3.68's gs_stadt.ps.</p> <h2>AUTHOR</h2>
<p>Reuben Thomas &lt;rrt@sc3d.org&gt;</p> <h2>SEE ALSO</h2>
<p>paper(1)</p>

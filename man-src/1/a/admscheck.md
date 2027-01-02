---
title: "admsCheck(1)"
name: "admscheck"
section: "1"
letter: "a"
url: "/docs/linux/man/1-admscheck/"
description: "admsCheck – Test Program for admsXml"
---

<p>admsCheck – Test Program for admsXml</p> <h2>SYNOPSIS</h2>
<pre><code>admsCheck</code></pre><h2>DESCRIPTION</h2>
<p>admsCheck creates two files: dummy.va dummy.xml. These two files illustrate how program admsXml works. dummy.va is an example of Verilog-AMS file. dummy.xml is a control file used by admsXml to convert file dummy.va into file dummy.net. More specifically running 'admsXml -e dummy.xml dummy.va' creates file dummy.net. The contents of file dummy.net is entirely controlled by the instructions provided in file dummy.xml.</p> <h2>FILES</h2>
<p>dummy.va: dummy Verilog-AMS file created by admsCheck. dummy.xml: dummy xml file created by admsCheck. dummy.net: file created by admsXml.</p> <h2>OPTIONS</h2>
<p>There is no options for this program.</p> <h2>AVAILABILITY</h2>
<p>The latest version of admsCheck can always be obtained from <b>mot-adms.sourceforge.net</b></p> <h2>REPORTING BUGS</h2>
<p>Known bugs are documented within the BUGS file. Report bugs to &lt;r29173@users.sourceforge.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>AUTHORS</h2>
<p>Written by Laurent Lemaitre &lt;r29173@users.sourceforge.net&gt;.</p>

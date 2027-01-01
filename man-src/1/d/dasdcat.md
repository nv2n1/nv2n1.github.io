---
title: "dasdcat(1)"
name: "dasdcat"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dasdcat/"
description: "DASDCAT – display pds datasets and members from a DASD image file"
---

<p>DASDCAT – display pds datasets and members from a DASD image file</p> <h2>SYNOPSIS</h2>
<pre><code>dasdcat [-i dasd_image [sf=shadowfile] pdsname/spec:flags]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the dasdcat program.</p>
<p>The dasdcat utility displays pds datasets and members from a DASD image file.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>dasd_image</b></dt> 
<dd>input DASD filename</dd> 
<dt><b>shadowfile</b></dt> 
<dd>associated shadow DASD filename (optional)</dd> 
<dt><b>pdsname</b></dt> 
<dd>name of the partitioned dataset from which information will be extracted</dd> 
<dt><b>spec</b></dt> 
<dd><b>spec</b> can be one of the following :</dd>
</dl> <dl> 
<dt>• <b>name</b></dt> 
<dd>list PDS member <b>name</b></dd> 
<dt>• <b>*</b></dt> 
<dd>list all PDS members</dd> 
<dt>• <b>?</b></dt> 
<dd>list the membernames of the PDS</dd>
</dl> <dl> 
<dt><b>flags</b></dt> 
<dd><b>flags</b> can be one of the following :</dd>
</dl> <dl> 
<dt>• <b>c</b></dt> 
<dd>list members as cards</dd> 
<dt>• <b>a</b></dt> 
<dd>list members in ASCII</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>The Hercules</i> <i>System/370, ESA/390, and z/Architecture Emulator</i> available in <b>/usr/share/doc/hercules/html</b>.</p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>

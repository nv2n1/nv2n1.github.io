---
title: "bts-retitle(1)"
name: "bts-retitle"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bts-retitle/"
description: "bts-retitle – note your intention to package a RFP/adopt a RFA"
---

<p>bts-retitle -- note your intention to package a RFP/adopt a RFA</p> <h2>SYNOPSIS</h2>
<p>bts-retitle bug-number ITP</p><p>bts-retitle bug-number ITA</p><h2>DESCRIPTION</h2>
<p><b>bts-retitle</b> is a small wrapper around the <b><a href="/docs/linux/man/1-bts/">bts</a></b>(1) command for easy changing the &quot;RFP&quot;/&quot;RFA&quot; prefix of a bug report in the Debian bug tracking system to &quot;ITP&quot;/&quot;ITA&quot;.</p>
<p><b>bts-retitle</b> also sets the owner of the bug report to the current user, after asking for confirmation.</p> <h2>CAVEATS</h2>
<dl> 
<dt>Working local mail setup required</dt> 
<dd>Since <b>bts-retitle</b> uses <b><a href="/docs/linux/man/1-bts/">bts</a></b>(1), it requires that the local machine has a working mail setup and is able to send mails to the Debian bug tracking system.</dd>
</dl> <h2>INVENTORY</h2>
<dl> 
<dt>RFP</dt> 
<dd>Request for a package</dd> 
<dt>RFA</dt> 
<dd>Request for adoption of a package</dd> 
<dt>ITP</dt> 
<dd>Intent to package</dd> 
<dt>ITA</dt> 
<dd>Intent to adopt a package</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 gregor herrmann &lt;gregoa@debian.org&gt; Copyright 2013 Damyan Ivanov &lt;dmn@debian.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

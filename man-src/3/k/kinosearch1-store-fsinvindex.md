---
title: "KinoSearch1::Store::FSInvIndex(3)"
name: "kinosearch1-store-fsinvindex"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-store-fsinvindex/"
description: "KinoSearch1::Store::FSInvIndex – file system InvIndex"
---

<p>KinoSearch1::Store::FSInvIndex – file system InvIndex</p> <h2>SYNOPSIS</h2>
<pre><code>    my $invindex = KinoSearch1::Store::FSInvIndex-&gt;new(
        path   =&gt; '/path/to/invindex',
        create =&gt; 1,
    );</code></pre><h2>DESCRIPTION</h2>
<p>Implementation of KinoSearch1::Store::InvIndex using a single file system directory and multiple files.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>&quot;new&quot; takes two parameters:</p>
<ul> <li><b>path</b> - the location of the invindex.</li> <li><b>create</b> - if set to 1, create a fresh invindex, clobbering an existing one if necessary. Default value is 0, indicating that an existing invindex should be opened.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>

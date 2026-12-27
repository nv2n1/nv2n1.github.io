---
title: "Dpkg::Archive::Ar(3)"
name: "dpkg-archive-ar"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-archive-ar/"
description: "Dpkg::Archive::Ar – Unix ar archive support"
---

<p>Dpkg::Archive::Ar – Unix ar archive support</p> <h2>DESCRIPTION</h2>
<p>This module provides a class to handle Unix ar archives. It support the common format, with no GNU or BSD extensions.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>METHODS</h2>
<dl> 
<dt>$ar = Dpkg::Archive::Ar-&gt;new(%opts)</dt> 
<dd>Create a new object to handle Unix ar archives. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>The filename for the archive to open or create.</dd> 
<dt><b>create</b></dt> 
<dd>A boolean denoting whether the archive should be created, otherwise if it does not exist the constructor will not open, create or scan it.</dd>
</dl> 
<dl> 
<dt>$ar-&gt;create_archive($filename)</dt> 
<dd>Create the archive.</dd> 
<dt>$ar-&gt;open_archive($filename)</dt> 
<dd>Open the archive.</dd> 
<dt>$ar-&gt;<b>parse_magic()</b></dt> 
<dd>Reads and parses the archive magic string, and validates it.</dd> 
<dt>$ar-&gt;<b>parse_member()</b></dt> 
<dd>Reads and parses the archive member and tracks it for later handling.</dd> 
<dt>$ar-&gt;skip_member($member)</dt> 
<dd>Skip this member to the next one. Get the value of a given substitution.</dd> 
<dt>$ar-&gt;<b>scan_archive()</b></dt> 
<dd>Scan the archive for all its member files and metadata.</dd> 
<dt>$ar-&gt;<b>get_members()</b></dt> 
<dd>Get the list of members in the archive.</dd> 
<dt>$ar-&gt;extract_member($member)</dt> 
<dd>Extract the specified member to the current directory.</dd> 
<dt>$ar-&gt;write_member($member)</dt> 
<dd>Write the provided $member into the archive.</dd> 
<dt>$ar-&gt;add_file($filename)</dt> 
<dd>Append the specified $filename into the archive.</dd> 
<dt>$ar-&gt;<b>close_archive()</b></dt> 
<dd>Close the archive and release any allocated resource.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>

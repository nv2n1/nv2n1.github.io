---
title: "Debian::Javahelper::Manifest(3)"
name: "debian-javahelper-manifest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-javahelper-manifest/"
description: "Debian::Javahelper::Manifest – Javahelper representation of a Jar Manifest"
---

<p>Debian::Javahelper::Manifest – Javahelper representation of a Jar Manifest</p> <h2>SYNOPSIS</h2>
<pre><code> use Debian::Javahelper::Java;
 
 my $manifest = ...;
 my $main_sec = $manifest-&gt;get_section(MAIN_SECTION);
 # Create if it does not exist.
 my $file_sec = $manifest-&gt;get_section("java/lang/Object.class", 1);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to represent a Java Manifest.</p> <h3>Constants</h3>
<dl> 
<dt>MAIN_SECTION</dt> 
<dd>A constant denoting the main section of the manifest. <p>Exported by default.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>Debian::Javahelper::Manifest-&gt;<b>new()</b></dt> 
<dd>Creates a new manifest. It will only contain the main section with the Manifest-Version attribute.</dd> 
<dt>$manifest-&gt;get_section($name[, $create])</dt> 
<dd>Returns the section denoted by <b>$name</b><b></b>. If this section does not exist, then it will either return <b>undef</b> or (if <b></b><b>$create</b><b></b> is a truth-value) create a new empty section with that name. <p>Use the MAIN_SECTION constant to access the main section of the manifest.</p> </dd> 
<dt>$manifest-&gt;<b>get_sections()</b></dt> 
<dd>Returns a list of all sections in <b>$manifest</b><b></b>. The main section will always be the first in the list, and the remaining sections will be sorted in name order. <p>Modifying the list will not change which sections are present in <b>$manifest</b><b></b>, but modifying a section in this list will also update the section in the manifest.</p> </dd> 
<dt>$manifest-&gt;merge($other)</dt> 
<dd>Merge all entries in <b>$other</b><b></b> into <b></b><b>$manifest</b><b></b>. All sections in <b></b><b>$other</b><b></b> will be added to <b></b><b>$manifest</b><b></b> if they are not already present. <p>If an attribute in a given section is only present in one of the two manifests, then that attribute and its value will be in <b>$manifest</b><b></b> after merge returns.</p> <p>If the attribute in a given section is present in both manifests, then the value from <b>$other</b><b></b> will be used.</p> <p>This can be used to make a deep copy a manifest:</p>  <pre> my $copy = Debian::Javahelper::Manifest-&gt;new();
 $copy-&gt;merge($orig);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Debian::Javahelper::Java</b>(3) - had parse/write methods for manifests. <b>Debian::Javahelper::ManifestSection</b>(3) - for how sections are handled.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This module is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>

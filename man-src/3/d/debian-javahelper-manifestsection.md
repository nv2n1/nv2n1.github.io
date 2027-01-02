---
title: "Debian::Javahelper::ManifestSection(3)"
name: "debian-javahelper-manifestsection"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-javahelper-manifestsection/"
description: "Debian::Javahelper::ManifestSection – Javahelper representation of a section in a Jar Manifest"
---

<p>Debian::Javahelper::ManifestSection – Javahelper representation of a section in a Jar Manifest</p> <h2>SYNOPSIS</h2>
<pre><code> use Debian::Javahelper::Manifest;
 
 my $main_sec = $manifest-&gt;get_section(MAIN_SECTION, 1);
 # set the Main-Class attribute
 $main_sec-&gt;set_value('Main-Class', 'org.site.app.AppStarter');
 # read the classpath entry - may return undef if the attribute does not exist.
 my $cp = $main_sec-&gt;get_value('Class-Path');
 # same as above except $cp will be '' if the attribute does not exist.
 $cp = $main_sec-&gt;get_value('Class-Path',  1);
 # returns a list of [$name, $value] pairs - note $name will be in the original
 # case.
 my @att = $main_sec-&gt;get_values();</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to represent a Section in a Java Manifest.</p> <h3>Constants</h3>
<dl> 
<dt>MAIN_SECTION</dt> 
<dd>A constant denoting the main section of the manifest. <p>Exported by default.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>Debian::Javahelper::ManifestSection-&gt;new($name)</dt> 
<dd>Creates a new section - if <b>$name</b><b></b> is MAIN_SECTION, then it will set &quot;Manifest-Version&quot; otherwise it will set &quot;Name&quot; to <b></b><b>$name</b><b></b>. <p>Generally you should not need to use this directly! The Debian::Javahelper::Manifest will create sections as they are needed. There is no support for creating a section and then adding it to a manifest after wards.</p> </dd> 
<dt>$section-&gt;set_value($attr, $value)</dt> 
<dd>Sets the value of <b>$attr</b><b></b> to <b></b><b>$value</b><b></b>. If <b></b><b>$attr</b><b></b> did not exist in this section then it will be created. <b></b><b>$value</b><b></b> may not contain newlines. <p>Note: <b>$attr</b><b></b> exists if an attribute matches <b></b><b>$attr</b><b></b> ignoring the case of the two. When <b></b><b>$attr</b><b></b> is created, the original case will be stored for later (for writing). Later updates to <b></b><b>$attr</b><b></b> will not affect the original case.</p> </dd> 
<dt>$section-&gt;get_value($attr[, $empty])</dt> 
<dd>Returns the value of <b>$attr</b><b></b>, long values are merged into a single line. <b></b><b>$attr</b><b></b> is looked up case-insensitively. <p>Returns <b>undef</b> if <b>$attr</b><b></b> is not present in the section, unless <b></b><b>$empty</b><b></b> is a truth-value. In this case it will return ''.</p> </dd> 
<dt>$section-&gt;<b>get_values()</b></dt> 
<dd>Returns all the values in the section in a list of [$attr, $value] pairs. &quot;Manifest-Version&quot; and &quot;Name&quot; will appear first in this list if they appear in this section, the remaining attributes appears in any order and this order may change. <p>Modifying the list or the pairs will <i>not</i> affect the attributes in the section.</p> <p>Note: The <b>$attr</b><b></b> part will be the original case of the attribute.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Debian::Javahelper::Manifest</b>(3) - for how to obtain a section.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This module is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>

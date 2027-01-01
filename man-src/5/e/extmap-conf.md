---
title: "extmap.conf(5)"
name: "extmap-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-extmap-conf/"
description: "extmap.conf – Configuration file used by afpd to specify file name extension mappings"
---

<p>extmap.conf – Configuration file used by afpd to specify file name extension mappings</p> <h2>Description</h2>
<p><b>extmap.conf</b> is the configuration file used by <b>afpd</b> to specify file name extension mappings.</p>
<p>The configuration lines are composed like:</p>
<dl> 
 
<dd> <pre>.extension [ type [ creator ] ]
</pre> </dd>
</dl>
<p>Any line beginning with a hash (“#”) character is ignored. The leading-dot lines specify file name extension mappings. The extension ‘.’ sets the default creator and type for otherwise untyped Unix files.</p> <h2>Examples</h2> <h3>Example: Extension is jpg, type is “JPEG”, creator is “ogle”</h3>
<dl> 
 
<dd> <pre>.jpg &quot;JPEG&quot; &quot;ogle&quot;
</pre> </dd>
</dl> <h3>Example: Extension is lzh, type is “LHA”, creator is not defined</h3>
<dl> 
 
<dd> <pre>.lzh &quot;LHA&quot;
</pre> </dd>
</dl> <h2>See Also</h2>
<p>afp.conf(5), <a href="/docs/linux/man/8-afpd/">afpd</a>(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>

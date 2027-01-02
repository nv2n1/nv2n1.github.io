---
title: "wml::all(3)"
name: "wml-all"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-all/"
description: "wml::all – WML Include Files Of All Categories"
---

<p>wml::all – WML Include Files Of All Categories</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::all</code></pre><h2>DESCRIPTION</h2>
<p>This includes all existing standard WML include files of all categories. Use it only when you are a really lazy webmaster which just wants all features WML can provide ;-) It is always better to include one of the &quot;wml::xxx::all&quot; include files.</p>
<p>The following categories currently exists:</p>
<dl> 
<dt><b>Standard</b> (std)</dt> 
<dd>Here you can find all standard tagsets which everybody usually uses all the time.</dd> 
<dt><b>Webdesign</b> (des)</dt> 
<dd>These are tagsets which help webdesigners of the 3rd generation fighting against the puristic plain HTML. Use with care.</dd> 
<dt><b>Formatting</b> (fmt)</dt> 
<dd>Here you can find formatting environments, i.e. usually container tags which do special formatting.</dd> 
<dt><b>Import</b> (imp)</dt> 
<dd>Here you can find import tags, i.e. usually tags which import external data and converts them to HTML.</dd> 
<dt><b>Support</b> (sup)</dt> 
<dd>Some support stuff which is used in other include files.</dd> 
<dt><b>System</b> (sys)</dt> 
<dd>All system related stuff.</dd> 
<dt><b>User</b> (usr)</dt> 
<dd>The user specific include files. Should be extended by the webmaster for his users.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml::des::all</b>(3), <b>wml::fmt::all</b>(3), <b>wml::imp::all</b>(3), <b>wml::std::all</b>(3), <b>wml::sup::all</b>(3), <b>wml::sys::all</b>(3), <b>wml::usr::all</b>(3).</p>

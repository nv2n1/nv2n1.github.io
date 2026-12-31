---

title: "osinfo-detect(1)"
name: "osinfo-detect"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-detect/"
description: "osinfo-detect – Detect the operating system on installable media or trees"
---

<p>osinfo-detect – Detect the operating system on installable media or trees</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-detect [OPTIONS...] PATH|URI</code></pre><h2>DESCRIPTION</h2>
<p>Examine the &quot;PATH&quot; or &quot;URI&quot; to determine what (if any) operating system it is for, and whether it is installable or is a Live image. By default &quot;PATH&quot; or &quot;URI&quot; will be interpreted as pointing to ISO media. To request examination of an install tree instead, the option <b>--type=tree</b> should be given.</p>
<p>The output information is formatted for humans;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format=plain</b></dt> 
 
<dt><b>--type=media|tree</b></dt> 
<dd>Switch between looking for CD/DVD ISO media (<b>media</b>, the default) or install trees (<b>tree</b>)</dd> 
<dt><b>--all</b></dt> 
<dd>Report all operating systems with matching media, instead of only the first match.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if an operating system was detected, or 1 if none was found.</p> <h2>AUTHORS</h2>
<p>Zeeshan Ali (Khattak) &lt;zeeshanak@gnome.org&gt;, Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2012 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-detect&quot; is distributed under the termsof the GNU LGPL v2 license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>

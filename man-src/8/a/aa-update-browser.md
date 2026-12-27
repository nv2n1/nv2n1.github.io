---
title: "aa-update-browser(8)"
name: "aa-update-browser"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aa-update-browser/"
description: "aa-update-browser – update browser profiles with browser abstractions"
---

<p>aa-update-browser – update browser profiles with browser abstractions</p> <h2>SYNOPSIS</h2>
<pre><code>aa-update-browser [option] &lt;profile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>aa-update-browser</b> will list current browser abstractions in /etc/apparmor.d/abstractions/ubuntu-browsers.d as well as update browser profiles to use those abstractions.</p> <h2>OPTIONS</h2>
<p><b>aa-update-browser</b> accepts the following arguments:</p>
<dl> 
<dt>-d</dt> 
<dd>dry-run. Only show what would be done.</dd> 
<dt>-u ABSTRACTIONS</dt> 
<dd>update the specified profile with the comma-separated list of ABSTRACTIONS. Specifying '' will remove all ABSTRACTIONS.</dd> 
<dt>-l</dt> 
<dd>show supported browser abstractions</dd> 
<dt>-h</dt> 
<dd>show help</dd>
</dl> <h2>BUGS</h2>
<p><b>aa-update-browser</b> will always add the plugins-common abstraction if the list of abstractions ABSTRACTIONS is not empty.</p>
<p>If you find any additional bugs, please report them to Launchpad at &lt;https://bugs.launchpad.net/ubuntu/apparmor/+filebug&gt;.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-apparmor/">apparmor</a></i>(7)</p>

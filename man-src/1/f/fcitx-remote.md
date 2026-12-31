---

title: "fcitx-remote(1)"
name: "fcitx-remote"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcitx-remote/"
description: "fcitx-remote – Tool for control fcitx state via console"
---

<p>fcitx-remote – Tool for control fcitx state via console</p> <h2>SYNOPSIS</h2>
<pre><code>fcitx-remote [OPTION]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>inactivate input method</dd> 
<dt><b>-o</b></dt> 
<dd>activate input method</dd> 
<dt><b>-r</b></dt> 
<dd>reload fcitx config</dd> 
<dt><b>-t</b></dt> 
<dd>switch between active/inactive</dd> 
<dt><b>-s</b><i> imname</i></dt> 
<dd>switch to the input method uniquely identified by <i>imname</i></dd> 
<dt>[<i>no option</i>]</dt> 
<dd>display fcitx state, 0 for close, 1 for inactive, 2 for active</dd> 
<dt><b>-h</b></dt> 
<dd>display help and exit</dd>
</dl> <h2>FILES</h2>
<p>fcitx will create socket at <i>/tmp/fcitx-socket-&lt;displayname&gt;</i>, so user must have permission to access <i>/tmp</i> folder.</p> <h2>SEE ALSO</h2>
<p>Please see the homepage at <b>https://fcitx-im.org/</b></p>

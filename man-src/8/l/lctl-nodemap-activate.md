---
title: "lctl-nodemap-activate(8)"
name: "lctl-nodemap-activate"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-activate/"
description: "lctl-nodemap_activate – activate or deactivate the nodemap feature"
---

<p>lctl-nodemap_activate – activate or deactivate the nodemap feature</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_activate</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap activate</code></td> <td>{<b>&lt;0,off,false,f,no,n&gt;</b>|<b>&lt;1,on,true,t,yes,y&gt;</b>}</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_activate</b> is used to globally activate or deactivate the nodemap feature. When nodemap is active, all client IDs are mapped based on rules specified by the administrator, and filesystem operations may be restricted or prevented.</p> <h2>OPTIONS</h2>
<p>Passing <b>0</b> , <b>off</b> , <b>false</b> , <b>f</b> , <b>no</b> , or <b>n</b> disables the nodemap feature, while <b>1</b> , <b>on</b> , <b>true</b> , <b>t</b> , <b>yes</b> , or <b>y</b> activates the feature.</p> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_activate 1</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_activate</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>

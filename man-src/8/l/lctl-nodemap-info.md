---
title: "lctl-nodemap-info(8)"
name: "lctl-nodemap-info"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-info/"
description: "lctl-nodemap_info – present information about nodemaps"
---

<p>lctl-nodemap_info – present information about nodemaps</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_info</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap info</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--property</b><i> PROPERTY_NAME</i> <b>--list</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_info</b> presents information about the defined nodemaps. This includes whether nodemaps are active, a list of the defined nodemaps, and the values of specific nodemap parameters. If no options are specified, all nodemaps and their properties are presented.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>Specifies the name of the nodemap to present information about. If not specified, all nodemaps are presented. This option can be used in conjunction with the <b>--property</b> option to present the value of a specific property for a specific nodemap.</dd> 
<dt><b>--property</b><i> PROPERTY_NAME</i></dt> 
<dd>Specifies the name of the property to present the value of. If not specified, all properties are presented. This option can be used in conjunction with the <b>--name</b> option to present the value of a specific property for a specific nodemap.</dd> 
<dt><b>--list</b></dt> 
<dd>Presents the global nodemap state and Lists all defined nodemaps and available nodemap properties.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List general nodemap information:</p>
<pre><b># lctl nodemap_info --list</b>
</pre>
<p>List the values of all properties for all nodemaps:</p>
<pre><b># lctl nodemap_info</b>
</pre>
<p>List the values for all properties for the &quot;remote&quot; nodemap:</p>
<pre><b># lctl nodemap_info --name remote</b>
</pre>
<p>List the value of the specific &quot;ranges&quot; property for the &quot;remote&quot; nodemap:</p>
<pre><b># lctl nodemap_info --name remote --property ranges</b>
</pre>
<p>List the value of the specific &quot;ranges&quot; property for all nodemaps:</p>
<pre><b># lctl nodemap_info --property ranges</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_info</b> is part of the <b>lustre</b>(7) filesystem package since release 2.16.52</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8), <b>lctl-nodemap-new</b>(8), <b>lctl-nodemap-set-fileset</b>(8)</p>

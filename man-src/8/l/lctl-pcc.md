---
title: "lctl-pcc(8)"
name: "lctl-pcc"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-pcc/"
description: "lctl-pcc – commands used to interact with PCC features"
---

<p>lctl-pcc – commands used to interact with PCC features</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl pcc add</code></td> <td><i>MNTPATH</i> <i>PCCPATH</i> [<b>--param</b>|<b>-p</b> <i>PARAM</i>]</td> </tr>
</table><table> <tr> <td><code>lctl pcc del</code></td> <td>[<b>--keep</b>|<b>-k</b>] <i>MNTPATH</i> <i>PCCPATH</i></td> </tr>
</table><table> <tr> <td><code>lctl pcc clear [ --keep | -k ]</code></td> <td><i>MNTPATH</i></td> </tr>
</table><table> <tr> <td><code>lctl pcc list</code></td> <td><i>MNTPATH</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><b>lctl pcc add </b><i>MNTPATH PCCPATH</i><b><i> </i></b><i>[</i><b><i>--param</i></b><i>|</i><b><i>-p</i></b><i> </i><b><i></i><i>PARAM</i></b><i>]</i></dt> 
<dd>Add a PCC backend specified by HSM root path <i>PCCPATH</i> on a Lustre filesystem client instances with the mount point referenced by <i>MNTPATH</i>. The parameter <i>PARAM</i> is a string in the form of name-value pairs to config the PCC backend such as read-write attach id (archive ID) or read-only attach id and auto caching rule. i.e. for the string &quot;projid={500}&amp;fname={*.h5} rwid=2&quot;, the first substring of the config parameter is the auto caching rule. Where &quot;&amp;&quot; represents the logical conjunction operator while &quot;,&quot; represents the logical disjunction operator. The example rule means that new files are only auto cached if the project ID is 500 and the suffix of the file name is &quot;h5&quot;. &quot;rwid&quot; represents the read-write attach id (2) which value is same as the archive ID of the copytool agent running on this PCC node. In addition to the equal (=) operator, it also supports greater than (&gt;) and less than (&lt;) comparison operators. The following rule expressions are supported: <pre>- &quot;projid={100}&amp;size&gt;{1M}&amp;size&lt;{500G}&quot;
- &quot;projid&gt;{100}&amp;projid&lt;{110}&quot;
- &quot;uid&lt;{1500}&amp;uid&gt;{1000}&quot;
    </pre> Currently each PCC backend only has one rule which is configured when setup PCC backend on a client. If a user wants to change the rule, the PCC backend needs to be removed first and then added back with a new rule.</dd> 
<dt><b>lctl pcc del </b>[<b>--keep</b>|<b>-k</b>]<b> <i>MNTPATH PCCPATH</i></b></dt> 
<dd>Delete a PCC backend specified by path <i>pccpath</i> on a Lustre client referenced by the mount point of <i>mntpath</i>.</dd> 
<dt><b>lctl pcc clear </b>[<b>--keep</b>|<b>-k</b>]<b> <i>MNTPATH</i></b></dt> 
<dd>Remove all PCC backend on a Lustre client referenced by the mount point of <i>mntpath</i>.</dd> 
<dt><b>lctl pcc list <i>MNTPATH</i></b></dt> 
<dd>List all PCC backends on a Lustre client referenced by the mount point of <i>mntpath</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--param</b></dt> 
<dd>Specifies the configuration parameters for a PCC backend.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>By default, when remove a PCC backend from a client, the action is to scan the PCC backend fs, and then uncache (detach and remove) all scanned PCC copies from PCC by FIDs. With the option &quot;--keep|-k&quot;, the &quot;lctl pcc del|clear&quot; command just removes the PCC backend from the Lustre client, and retains the data on the cache. In this way, the PCC-RW backend falls back as a tranditional HSM storage solution since the copytool is still running at this client.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>lctl pcc</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lfs/">lfs</a></b>(1), <b><a href="/docs/linux/man/1-lfs-hsm/">lfs-hsm</a></b>(1), <b><a href="/docs/linux/man/1-lfs-pcc/">lfs-pcc</a></b>(1)</p>

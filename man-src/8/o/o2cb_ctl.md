---
title: "o2cb_ctl(8)"
name: "o2cb_ctl"
section: "8"
letter: "o"
url: "/docs/linux/man/8-o2cb_ctl/"
description: "o2cb_ctl – Control program for the O2CB cluster service."
---

<p>o2cb_ctl – Control program for the <i>O2CB</i> cluster service.</p> <h2>SYNOPSIS</h2>
<pre><code>o2cb_ctl -C -n object -t type [-i] [-a attribute ]
o2cb_ctl -D -n object [-u]
o2cb_ctl -I [-o-z] -l manager&gt; [-n object&gt;] [-t type] [-a attribute]
o2cb_ctl -H [-n object] [-t type&gt;] [-a attribute&gt;]
o2cb_ctl -h
o2cb_ctl -V</code></pre><h2>DESCRIPTION</h2>
<p><b>o2cb_ctl</b> is the control program for the <i>O2CB</i> cluster service. Users are not advised to use this program directly but instead use the <i>O2CB</i> init service and/or <i>ocfs2console</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Create an object in the OCFS2 Cluster Configuration.  </dd> 
<dt><b>-D</b></dt> 
<dd>Delete an object from the existing OCFS2 Cluster Configuration.  </dd> 
<dt><b>-I</b></dt> 
<dd>Print information about the OCFS2 Cluster Configuration.  </dd> 
<dt><b>-H</b></dt> 
<dd>Change an object or objects in the existing OCFS2 Cluster Configuration.  </dd> 
<dt><b>-h</b></dt> 
<dd>Displays help and exit.  </dd> 
<dt><b>-V</b></dt> 
<dd>Print version and exit.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>&lt;attribute&gt;</i></dt> 
<dd>With <b>-C</b>, <i>&lt;attribute&gt;</i> is in format &quot;parameter=value&quot;, where the parameter is a valid parameter that can be set in the file <i>/etc/ocfs2/cluster.conf</i>. With <b>-I</b>, <i>&lt;attribute&gt;</i> may be &quot;parameter&quot;, indicating an attribute to be listed in the output, or it may be &quot;parameter==value&quot;, indicating that only objects matching &quot;parameter=value&quot; are to be displayed.  </dd> 
<dt><b>-i</b></dt> 
<dd>Valid only with <b>-C</b>. When creating something (<i>node</i> or <i>cluster</i>), it will also install it in the live cluster. If the parameter is not specified, then only update the <i>/etc/ocfs2/cluster.conf</i>.  </dd> 
<dt><b>-n</b> <i>object</i></dt> 
<dd><i>object</i> is usually the node name or cluster name. In the <i>/etc/ocfs2/cluster.conf</i> file, it would be the value of the name parameter for any of the sections (<i>cluster</i> or <i>node</i>).  </dd> 
<dt><b>-o</b></dt> 
<dd>Valid only with <b>-I</b>. Using this parameter, if one asks o2cb_ctl to list all nodes, it will output it in a format suitable for shell parsing.  </dd> 
<dt><b>-t</b> <i>type</i></dt> 
<dd><i>type</i> can be cluster, node or heartbeat.  </dd> 
<dt><b>-u</b></dt> 
<dd>Valid only with <b>-D</b>. When deleting something (<i>node</i> or <i>cluster</i>), it will also remove it from the live cluster. If the parameter is not specified, then only update the <i>/etc/ocfs2/cluster.conf</i>.  </dd> 
<dt><b>-z</b></dt> 
<dd>Valid only with <b>-I</b>. This is the default. If one asks o2cb_ctl to list all nodes, it will give a verbose listing.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Add node5 to an offline cluster:</p>
<p>$ o2cb_ctl -C -n node5 -t node -a number=5 <br/> -a ip_address=192.168.0.5 -a ip_port=7777 <br/> -a cluster=mycluster</p>

<dl> 
<dt>Add node10 to an online cluster:</dt> 
<dd> <p>$ o2cb_ctl -C -i -n node10 -t node -a number=10 <br/> -a ip_address=192.168.1.10 -a ip_port=7777 <br/> -a cluster=mycluster</p> <p>Note the -i argument.</p>  </dd> 
<dt>Query the IP address of node5:</dt> 
<dd> <p>$ o2cb_ctl -I -n node5 -a ip_address</p>  </dd> 
<dt>Change the IP address of node5:</dt> 
<dd> <p>$ o2cb_ctl -H -n node5 -a ip_address=192.168.1.5</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>tunefs.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2010 Oracle. All rights reserved.</p>

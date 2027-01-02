---
title: "ovn-debug(8)"
name: "ovn-debug"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovn-debug/"
description: "ovn-debug – Open Virtual Network debug tool"
---

<p>ovn-debug – Open Virtual Network debug tool</p> <h2>SYNOPSIS</h2>
<pre><code>ovn-debug COMMAND [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovn-debug</b>, OVN debug tool, is a tool to help with debugging of OVN setup.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>lflow-stage-to-ltable </b><i>STAGE_NAME</i><b></b></dt> 
<dd>Convert the logical flow stage name e.g. <b>ls_in_lb</b> into the logical flow table number e.g. <b>13</b>.</dd> 
<dt><b>lflow-stage-to-oftable </b><i>STAGE_NAME</i><b></b></dt> 
<dd>Convert the logical flow stage name e.g. <b>ls_in_lb</b> into the OpenFlow table number e.g. <b>21</b>.</dd> 
<dt><b>lflow-pipeline-oftable-start-list</b></dt> 
<dd>Print the starting OpenFlow table number of the <b>ingress</b> and <b>egress</b> pipelines.</dd>
</dl>

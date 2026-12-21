---
title: "tc-actions(8)"
name: "tc-actions"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-actions/"
description: "actions – independently defined actions in tc"
---

<p>actions – independently defined actions in tc</p> <h2>SYNOPSIS</h2>
<p>tc [ TC_OPTIONS ] actions add | change | replace ACTSPEC</p><p>tc [ TC_OPTIONS ] actions get | delete ACTISPEC</p><p>tc [ TC_OPTIONS ] actions flush ACTNAMESPEC</p><p>tc [ TC_OPTIONS ] actions ls | list ACTNAMESPEC [ ACTFILTER ]</p><p>ACTSPEC := action ACTDETAIL [ INDEXSPEC ] [ COOKIESPEC ] [ FLAGS ] [ HWSTATSSPEC ] [ CONTROL ] [ SKIPSPEC ]</p><p>ACTISPEC := ACTNAMESPEC INDEXSPEC</p><p>ACTNAMESPEC := action ACTNAME</p><p>INDEXSPEC := index INDEX</p><p>ACTFILTER := since MSTIME</p><p>COOKIESPEC := cookie COOKIE</p><p>FLAGS := no_percpu</p><p>HWSTATSSPEC := hw_stats { immediate | delayed | disabled }</p><p>ACTDETAIL := ACTNAME ACTPARAMS</p><p>ACTNAME may be any valid action type: gact, mirred, bpf, connmark, csum, police, etc.</p><p>MSTIME Time since last update.</p><p>CONTROL := { reclassify | pipe | drop | continue | ok }</p><p>SKIPSPEC := { skip_sw | skip_hw }</p><p>TC_OPTIONS These are the options that are specific to tc and not only the options. Refer to <a href="/docs/linux/man/8-tc/">tc</a>(8) for more information.</p><h2>DESCRIPTION</h2>
<p>The <b>actions</b> object in <b>tc</b> allows a user to define actions independently of a classifier (filter). These actions can then be assigned to one or more filters, with any packets matching the classifier's criteria having that action performed on them.</p>
<p>Each action type (mirred, police, etc.) will have its own table to store all created actions.</p>
 <h2>OPERATIONS</h2>
<dl> 
<dt><b>add</b></dt> 
<dd>Create a new action in that action's table.  </dd> 
<dt><b>change</b></dt> 
 
<dt><b>replace</b></dt> 
<dd>Make modifications to an existing action.</dd> 
<dt><b>get</b></dt> 
<dd>Display the action with the specified index value. When combined with the <b>-s</b> option for <b>tc</b>, display the statistics for that action.</dd> 
<dt><b>delete</b></dt> 
<dd>Delete the action with the specified index value. If the action is already associated with a classifier, it does not delete the classifier.</dd> 
<dt><b>ls</b></dt> 
 
<dt><b>list</b></dt> 
<dd>List all the actions in the specified table. When combined with the <b>-s</b> option for <b>tc</b>, display the statistics for all actions in the specified table. When combined with the option <b>since</b> allows doing a millisecond time-filter since the last time an action was used in the datapath.</dd> 
<dt><b>flush</b></dt> 
<dd>Delete all actions stored in the specified table.  </dd>
</dl> <h2>ACTION OPTIONS</h2>
<p>Note that these options are available to all action types.</p>
<dl> 
<dt><b>index</b><i> INDEX</i></dt> 
<dd>Specify the table index value of an action. <i>INDEX</i> is a 32-bit value that is unique to the specific type of action referenced.  </dd>
</dl>
<p>For <b>add</b>, <b>change</b>, and <b>replace</b> operations, the index is <b>optional.</b> When adding a new action, specifying an index value will assign the action to that index unless that index value has already been assigned. Omitting the index value for an add operation will cause the kernel to assign a value to the new action.</p>

<p>For <b>get</b> and <b>delete</b> operations, the index is <b>required</b> to identify the specific action to be displayed or deleted.</p>

<dl> 
<dt><b>cookie</b><i> COOKIE</i></dt> 
<dd>In addition to the specific action, mark the matching packet with the value specified by <i>COOKIE</i>. The <i>COOKIE</i> is a 128-bit value that will not be interpreted by the kernel whatsoever. As such, it can be used as a correlating value for maintaining user state. The value to be stored is completely arbitrary and does not require a specific format. It is stored inside the action structure itself.  </dd> 
<dt><i>FLAGS</i></dt> 
<dd>Action-specific flags. Currently, the only supported flag is <i>no_percpu</i> which indicates that action is expected to have minimal software data-path traffic and doesn't need to allocate stat counters with percpu allocator. This option is intended to be used by hardware-offloaded actions.  </dd> 
<dt><b>hw_stats</b><i> HW_STATS</i></dt> 
<dd>Specifies the type of HW stats of new action. If omitted, any stats counter type is going to be used, according to driver and its resources. The <i>HW_STATS</i> indicates the type. Any of the following are valid:</dd>
</dl> <dl> 
<dt><b>immediate</b></dt> 
<dd>Means that in dump, user gets the current HW stats state from the device queried at the dump time.</dd> 
<dt><b>delayed</b></dt> 
<dd>Means that in dump, user gets HW stats that might be out of date for some time, maybe couple of seconds. This is the case when driver polls stats updates periodically or when it gets async stats update from the device.</dd> 
<dt><b>disabled</b></dt> 
<dd>No HW stats are going to be available in dump.</dd>
</dl> 
<dl> 
<dt><b>since</b><i> MSTIME</i></dt> 
<dd>When dumping large number of actions, a millisecond time-filter can be specified <i>MSTIME</i>. The <i>MSTIME</i> is a millisecond count since last time a packet hit the action. As an example specifying &quot;since 20000&quot; implies to dump all actions that have seen packets in the last 20 seconds. This option is useful when the kernel has a large number of actions and you are only interested in recently used actions.  </dd> 
<dt><i>CONTROL</i></dt> 
<dd>The <i>CONTROL</i> indicates how <b>tc</b> should proceed after executing the action. Any of the following are valid:</dd>
</dl> <dl> 
<dt><b>reclassify</b></dt> 
<dd>Restart the classifiction by jumping back to the first filter attached to the action's parent.</dd> 
<dt><b>pipe</b></dt> 
<dd>Continue with the next action. This is the default control.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop the packet without running any further actions.</dd> 
<dt><b>continue</b></dt> 
<dd>Continue the classification with the next filter.</dd> 
<dt><b>pass</b></dt> 
<dd>Return to the calling qdisc for packet processing, and end classification of this packet.</dd>
</dl> 
<dl> 
<dt><i>SKIPSPEC</i></dt> 
<dd>The <i>SKIPSPEC</i> indicates how <b>tc</b> should proceed when executing the action. Any of the following are valid:</dd>
</dl> <dl> 
<dt><b>skip_sw</b></dt> 
<dd>Do not process action by software. If hardware has no offload support for this action, operation will fail.</dd> 
<dt><b>skip_hw</b></dt> 
<dd>Do not process action by hardware.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-bpf/">tc-bpf</a></b>(8), <b><a href="/docs/linux/man/8-tc-connmark/">tc-connmark</a></b>(8), <b><a href="/docs/linux/man/8-tc-csum/">tc-csum</a></b>(8), <b><a href="/docs/linux/man/8-tc-ife/">tc-ife</a></b>(8), <b><a href="/docs/linux/man/8-tc-mirred/">tc-mirred</a></b>(8), <b><a href="/docs/linux/man/8-tc-nat/">tc-nat</a></b>(8), <b><a href="/docs/linux/man/8-tc-pedit/">tc-pedit</a></b>(8), <b><a href="/docs/linux/man/8-tc-police/">tc-police</a></b>(8), <b><a href="/docs/linux/man/8-tc-simple/">tc-simple</a></b>(8), <b><a href="/docs/linux/man/8-tc-skbedit/">tc-skbedit</a></b>(8), <b><a href="/docs/linux/man/8-tc-skbmod/">tc-skbmod</a></b>(8), <b><a href="/docs/linux/man/8-tc-tunnel_key/">tc-tunnel_key</a></b>(8), <b><a href="/docs/linux/man/8-tc-vlan/">tc-vlan</a></b>(8), <b><a href="/docs/linux/man/8-tc-xt/">tc-xt</a></b>(8)</p>

---
title: "btrfs-qgroup(8)"
name: "btrfs-qgroup"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-qgroup/"
description: "btrfs-qgroup – control the quota group of a btrfs filesystem"
---

<p>btrfs-qgroup – control the quota group of a btrfs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs qgroup &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs qgroup</b> is used to control quota group (qgroup) of a btrfs filesystem.</p>
<p><b>Note:</b></p> <p>To use qgroup you need to enable quota first using <b>btrfs quota enable</b> command, see <a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8) &lt;&gt;.</p><h2>QGROUP</h2>
<p>Quota groups or qgroup in btrfs make a tree hierarchy, the leaf qgroups are attached to subvolumes. The size limits are set per qgroup and apply when any limit is reached in tree that contains a given subvolume.</p>
<p>The limits are separated between <i>shared</i> and <i>exclusive</i> and reflect the extent ownership. For example a fresh snapshot shares almost all the blocks with the original subvolume, new writes to either subvolume will raise towards the exclusive limit. Extent sharing is also result of <i>reflink</i> or <i>deduplication</i>.</p>
<p><b>Note:</b></p> <p>Qgroup limit only works when qgroup is in a consistent state. If some workload marks qgroup inconsistent (like assigning a qgroup to another qgroup), the limit will no longer work until the inconsistent flag is cleared by <b>btrfs quota rescan</b>.</p><p>The qgroup identifiers conform to <i>level/id</i> where level 0 is reserved to the qgroups associated with subvolumes. Such qgroups are created automatically.</p>
<p>The qgroup hierarchy is built by commands <b>btrfs qgroup create</b> and <b>btrfs qgroup assign</b>.</p>
<p><b>Note:</b></p> <p>If the qgroup of a subvolume is destroyed, quota related to the subvolume will not be functional until qgroup <i>0/&lt;subvolume id&gt;</i> is created again.</p><h2>SUBCOMMAND</h2> <dl> 
<dt><b>assign [options] &lt;src&gt; &lt;dst&gt; &lt;path&gt;</b></dt> 
<dd>Assign qgroup <i>src</i> as the child qgroup of <i>dst</i> in the btrfs filesystem identified by <i>path</i>. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>--rescan</b></dt> 
<dd>(default since: 4.19) Automatically schedule quota rescan if the new qgroup assignment would lead to quota inconsistency. See <i>QUOTA RESCAN</i> for more information.</dd> 
<dt><b>--no-rescan</b></dt> 
<dd>Explicitly ask not to do a rescan, even if the assignment will make the quotas inconsistent. This may be useful for repeated calls where the rescan would add unnecessary overhead.</dd>
</dl>
<dl> 
<dt><b>create &lt;qgroupid&gt; &lt;path&gt;</b></dt> 
<dd>Create a subvolume quota group. <p>For the <i>0/&lt;subvolume id&gt;</i> qgroup, a qgroup can be created even before the subvolume is created.</p> </dd> 
<dt><b>destroy &lt;qgroupid&gt; &lt;path&gt;</b></dt> 
<dd>Destroy a qgroup. <p>If a qgroup is not isolated, meaning it is a parent or child qgroup, then it can only be destroyed after the relationship is removed.</p> </dd> 
<dt><b>clear-stale &lt;path&gt;</b></dt> 
<dd>Clear all stale qgroups whose subvolume does not exist anymore, this is the level 0 qgroup like <i>0/subvolid</i>. Higher level qgroups are not deleted even if they don't have any child qgroups as they are always created by the user and their deletion should be verified first.</dd> 
<dt><b>limit [options] &lt;size&gt;|none [&lt;qgroupid&gt;] &lt;path&gt;</b></dt> 
<dd>Limit the size of a qgroup to <i>size</i> or no limit in the btrfs filesystem identified by <i>path</i>. <p>If <i>qgroupid</i> is not given, qgroup of the subvolume identified by <i>path</i> is used if possible.</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-c</b></dt> 
<dd>limit amount of data after compression. This is the default, it is currently not possible to turn off this option.</dd> 
<dt><b>-e</b></dt> 
<dd>limit space exclusively assigned to this qgroup.</dd>
</dl>
<dl> 
<dt><b>remove &lt;src&gt; &lt;dst&gt; &lt;path&gt;</b></dt> 
<dd>Remove the relationship between child qgroup <i>src</i> and parent qgroup <i>dst</i> in the btrfs filesystem identified by <i>path</i>. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>--rescan</b></dt> 
<dd>(default since: 4.19) Automatically schedule quota rescan if the removed qgroup relation would lead to quota inconsistency. See <i>QUOTA RESCAN</i> for more information.</dd> 
<dt><b>--no-rescan</b></dt> 
<dd>Explicitly ask not to do a rescan, even if the removal will make the quotas inconsistent. This may be useful for repeated calls where the rescan would add unnecessary overhead.</dd>
</dl>
<dl> 
<dt><b>show [options] &lt;path&gt;</b></dt> 
<dd>Show all qgroups in the btrfs filesystem identified by &lt;path&gt;. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-p</b></dt> 
<dd>print parent qgroup id.</dd> 
<dt><b>-c</b></dt> 
<dd>print child qgroup id.</dd> 
<dt><b>-r</b></dt> 
<dd>print limit of referenced size of qgroup.</dd> 
<dt><b>-e</b></dt> 
<dd>print limit of exclusive size of qgroup.</dd> 
<dt><b>-F</b></dt> 
<dd>list all qgroups which impact the given path(include ancestral qgroups)</dd> 
<dt><b>-f</b></dt> 
<dd>list all qgroups which impact the given path(exclude ancestral qgroups)</dd> 
<dt><b>--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix.</dd> 
<dt><b>--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard.</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard.</dd> 
<dt><b>--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si.</dd> 
<dt><b>--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si.</dd> 
<dt><b>--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si.</dd> 
<dt><b>--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si.</dd>
</dl>

<dl> 
<dt><b>--sort=[+/-]&lt;attr&gt;[,[+/-]&lt;attr&gt;]...</b></dt> 
<dd>list qgroups in order of &lt;attr&gt;. <p>&lt;attr&gt; can be one or more of qgroupid,rfer,excl,max_rfer,max_excl.</p> <p>Prefix <i>+</i> means ascending order and <i>-</i> means descending order of <i>attr</i>. If no prefix is given, use ascending order by default.</p> <p>If multiple <i>attr</i> values are given, use comma to separate.</p> </dd>
</dl>

<dl> 
<dt><b>--sync</b></dt> 
<dd>To retrieve information after updating the state of qgroups, force sync of the filesystem identified by <i>path</i> before getting information.</dd>
</dl>
<h2>SPECIAL PATHS</h2>
<p>For <b>btrfs qgroup show</b> command, the <b>path</b> column can print special values:</p> <dl> 
<dt><b><i>&lt;toplevel&gt;</i></b></dt> 
<dd>The toplevel subvolume.</dd> 
<dt><b><i>&lt;under deletion&gt;</i></b></dt> 
<dd>The subvolume has been deleted (its directory removed), but the subvolume metadata not not yet fully cleaned.</dd> 
<dt><b><i>&lt;squota space holder&gt;</i></b></dt> 
<dd>For <i>simple quota</i> mode only. By its design, a fully deleted subvolume may still have accounting on it, so even if the subvolume is gone, the numbers are still here for future accounting.</dd> 
<dt><b><i>&lt;stale&gt;</i></b></dt> 
<dd>The qgroup has no corresponding subvolume anymore, and the qgroup can be cleaned up under most cases. The only exception is that, if the qgroup numbers are inconsistent and the qgroup numbers are not all zeros, some older kernels may refuse to delete such qgroups until a full rescan.</dd>
</dl><h2>QUOTA RESCAN</h2>
<p>The rescan reads all extent sharing metadata and updates the respective qgroups accordingly.</p>
<p>The information consists of bytes owned exclusively (<i>excl</i>) or shared/referenced to (<i>rfer</i>). There's no explicit information about which extents are shared or owned exclusively. This means when qgroup relationship changes, extent owners change and qgroup numbers are no longer consistent unless we do a full rescan.</p>
<p>However there are cases where we can avoid a full rescan, if a subvolume whose <i>rfer</i> number equals its <i>excl</i> number, which means all bytes are exclusively owned, then assigning/removing this subvolume only needs to add/subtract <i>rfer</i> number from its parent qgroup. This can speed up the rescan.</p> <h2>EXAMPLES</h2> <h3>Make a parent group that has two quota group children</h3>
<p>Given the following filesystem mounted at <b>/mnt/my-vault</b></p> 
<pre>Label: none  uuid: 60d2ab3b-941a-4f22-8d1a-315f329797b2
       Total devices 1 FS bytes used 128.00KiB
       devid    1 size 5.00GiB used 536.00MiB path /dev/vdb
</pre>
<p>Enable quota and create subvolumes. Check subvolume ids.</p> 
<pre>$ cd /mnt/my-vault
$ btrfs quota enable .
$ btrfs subvolume create a
$ btrfs subvolume create b
$ btrfs subvolume list .
ID 261 gen 61 top level 5 path a
ID 262 gen 62 top level 5 path b
</pre>
<p>Create qgroup and set limit to 10MiB.</p> 
<pre>$ btrfs qgroup create 1/100 .
$ btrfs qgroup limit 10M 1/100 .
$ btrfs qgroup assign 0/261 1/100 .
$ btrfs qgroup assign 0/262 1/100 .
</pre>
<p>And check qgroups.</p> 
<pre>$ btrfs qgroup show .
qgroupid         rfer         excl
--------         ----         ----
0/5          16.00KiB     16.00KiB
0/261        16.00KiB     16.00KiB
0/262        16.00KiB     16.00KiB
1/100        32.00KiB     32.00KiB
</pre>
<h2>EXIT STATUS</h2>
<p><b>btrfs qgroup</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-quota/">btrfs-quota</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>

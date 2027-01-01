---
title: "lfs-changelog_clear(1)"
name: "lfs-changelog_clear"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-changelog_clear/"
description: "lfs-changelog, lfs-changelog_clear – client utility to read and clear Lustre changelogs"
---

<p>lfs-changelog, lfs-changelog_clear – client utility to read and clear Lustre changelogs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs changelog</code></td> <td>[<b>--follow</b>] [<b>--user</b> <i>USERNAME</i>] [<b>--mask</b> <i>MASK</i>] <i>MDTNAME</i> [<i>STARTREC</i> [<i>ENDREC</i>]]</td> </tr>
</table><table> <tr> <td><code>lfs changelog_clear</code></td> <td><i>MDTNAME</i> <i>ID</i> <i>ENDREC</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs changelog</b> displays the metadata changes on an MDT. Start point <i>STARTREC</i> and end point <i>ENDREC</i> are optional.</p>
<p><b>lfs changelog_clear</b> indicates that changelog records previous to <i>ENDREC</i> are no longer of interest to a particular consumer <i>ID</i>, potentially allowing the MDT to free up disk space. An <i>ENDREC</i> of 0 indicates the current last record.</p>
<p>Changelog consumers must be registered on the MDT node using <b>lctl-changelog_register</b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--follow</b></dt> 
<dd>Block and wait for new changelog records to arrive.</dd> 
<dt><b>--user </b><i>USERNAME</i></dt> 
<dd>Specify a registered changelog username for filtering. The format of <i>USERNAME</i> can be a username or numeric ID, e.g., &quot;cl1&quot;, &quot;cl1-user&quot;, &quot;1&quot;, or &quot;user&quot;.</dd> 
<dt><b>--mask </b><i>MASK</i></dt> 
<dd>Specify a changelog event filtering mask in the same format as <b>lctl-changelog_register</b>(8), e.g., &quot;creat,unlnk,+open,-hsm&quot;. If <i>MASK</i> is not specified, the user's <i>MASK</i> specified to <b>lctl-changelog_register</b>(8) will be used.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Return 0 on success or a errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>MDT's changelog char device or changelog user not found.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Not enough permissions to open the changelog char device. By default, the device is only accessible to the root user.</dd> 
<dt><b>EIO</b></dt> 
<dd>Failed to read the changelog record on the MDT.</dd>
</dl> <h2>NOTES</h2>
<p>Certain userspace tools might rely on past Lustre behavior of displaying the shard's parent FID instead of the real parent FID, in changelog records related to striped directories or filesystem objects contained within them; if this behavior is needed for compatibility, please set mdd.*.enable_shard_pfid=1. This tunable might be deprecated in a future Lustre release.</p> <h2>EXAMPLES</h2>
<p>Register 2 changelog consumers on MDT0000:</p> <pre><b>mds# lctl --device lfs1-MDT0000 changelog_register</b>
lfs1-MDT0000: Registered changelog userid 'cl1'
<b>mds# lctl --device lfs1-MDT0000 changelog_register -u dirs -m mkdir+rmdir</b>
lfs1-MDT0000: Registered changelog userid 'cl2-dirs'</pre> <pre>Set changelog mask to generate changelogs for file creations:</pre> <pre><b>mds# lctl set_param mdd.lfs1-MDT0000.changelog_mask=CREAT</b>
mdd.lfs1-MDT0000.changelog_mask=CREAT</pre> <pre>Generate changelogs by creating some files on the fs:</pre> <pre><b>client# touch /mnt/lfs1/test{1..101}</b></pre> <pre>Read changelog from number 0 to 99 on MDT0000:</pre> <pre><b>client# lfs changelog lfs1-MDT0000 0 99</b>
0 01CREAT 11:03:54.129724442 2022.11.22 ... p=[0x200000007:0x1:0x0] test1
 ....
99 01CREAT 11:03:54.129724465 2022.11.22 ... p=[0x200000007:0x1:0x0] test100</pre> <pre>Read changelog records using registered user cl1:</pre> <pre><b>client# lfs changelog --user cl1 lfs1-MDT0000</b>
100 01CREAT 11:03:54.129724492 2022.11.22 ... p=[0x200000007:0x1:0x0] test101</pre> <pre>Read changelog records for registered user cl2-dirs with an extra filter mask:</pre> <pre><b>client# lfs changelog --user cl2-dirs --mask unlnk lfs1-MDT0000</b>
No record found.</pre> <pre>Inform MDT0000 that changelogs lower than 100 are not needed for user
<b>cl1</b>:</pre> <pre><b>client# lfs changelog_clear lfs1-MDT0000 cl1 99</b></pre> <pre>Inform MDT0000 that changelogs lower than 200 are not needed for user
<b>cl2-dirs</b>:</pre> <pre><b>client# lfs changelog_clear lfs1-MDT0000 cl2-dirs 199</b></pre> <pre>The changelogs from 0 to 99 are cleared by the MDT:</pre> <pre><b>client# lfs changelog lfs1-MDT0000 0</b>
100 01CREAT 11:03:54.129724492 2022.11.22 ... p=[0x200000007:0x1:0x0] test101
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs changelog</b> and <b>lfs changelog_clear</b> are part of the <b>lustre</b>(7) filesystem package since release 2.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>llapi_changelog_clear</b>(3), <b>llapi_changelog_recv</b>(3), <b>llapi_changelog_start</b>(3), <b>llapi_changelog_start_user</b>(3), <b>lctl-changelog_deregister</b>(8), <b>lctl-changelog_register</b>(8)</p>

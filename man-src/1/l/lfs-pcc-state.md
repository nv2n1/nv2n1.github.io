---
title: "lfs-pcc-state(1)"
name: "lfs-pcc-state"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-pcc-state/"
description: "lfs-pcc-state – display current PCC state of file"
---

<p>lfs-pcc-state – display current PCC state of file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs pcc state</code></td> <td><i>FILE</i> [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Display the current PCC cache state of <i>FILE</i> on the local client. This shows several fields for each file. The cache attach <b>type</b> is one of <b>none</b>, <b>readonly</b>, or <b>readwrite</b>. The <b>PCC_file</b> shows relative pathname of the file within the local cache filesystem. The <b>open_count</b> is the number of processes that have the local cache file open, and <b>flags</b> shows additional file states, including <b>attaching</b> for files that are not fully copied into cache,</p> <h2>EXAMPLES</h2>
<p>Show the PCC cache state of <b>file</b>:</p> <pre><b>$ lfs pcc state /mnt/lustre/file</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lfs pcc state</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-pcc</b>(1), <b>lfs-pcc-detach</b>(1), <b>lfs-pcc-state</b>(1), <b>llapi_pcc_attach</b>(3), <b>lctl-pcc</b>(8)</p>

---
title: "lfs-hsm_action(1)"
name: "lfs-hsm_action"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-hsm_action/"
description: "hsm_state, hsm_action, hsm_set, hsm_clear – lfs commands used to interact with HSM features"
---

<p>hsm_state, hsm_action, hsm_set, hsm_clear – lfs commands used to interact with HSM features</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs hsm_state</code></td> <td>[<i>FILE</i>] ...</td> </tr>
</table><table> <tr> <td><code>lfs hsm_action</code></td> <td>[<i>FILE</i>] ...</td> </tr>
</table><table> <tr> <td><code>lfs hsm_set</code></td> <td>[<b>--help</b>] [<b>--norelease</b>] [<b>--noarchive</b>] [<b>--dirty</b>] [<b>--exists</b>] [<b>--archived</b>] [<b>--lost</b>] [<b>--archive-id</b> <i>NUM</i>] [<i>FILE</i>] ...</td> </tr>
</table><table> <tr> <td><code>lfs hsm_clear</code></td> <td>[<b>--help</b>] [<b>--norelease</b>] [<b>--noarchive</b>] [<b>--dirty</b>] [<b>--exists</b>] [<b>--archived</b>] [<b>--lost</b>] [<i>FILE</i>] ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>These are a set of lfs commands used to interact with Lustre/HSM binding feature.</p>
<dl> 
<dt><b>lfs hsm_state </b>[<b>,</b><i>FILE</i><b><i>/</i></b><i>]...</i></dt> 
<dd>Display the current HSM flags and archive ID for provided files.</dd> 
<dt><b>lfs hsm_action </b>[<b>,</b><i>FILE</i><b><i>/</i></b><i>]...</i></dt> 
<dd>Display the in-progress HSM actions for provided files.</dd> 
<dt><b>lfs hsm_set </b>[<b>,</b><i>OPTION</i><b><i>/</i></b><i>]... [</i><b><i>,</i></b><i></i><i>FILE</i><b><i>/</i></b><i>]...</i></dt> 
<dd>Set provided HSM flags on file list.</dd> 
<dt><b>lfs hsm_clear </b>[<b>,</b><i>OPTION</i><b><i>/</i></b><i>]... [</i><b><i>,</i></b><i></i><i>FILE</i><b><i>/</i></b><i>]...</i></dt> 
<dd>Clear the HSM related flags on file list.</dd>
</dl>
<p>Non-privileged user can only change the following flags: <b>norelease</b>, <b>noarchive</b> and <b>dirty</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>--norelease</b></dt> 
<dd>File should never be released. File data will stay in Lustre even if a copy exists in HSM backend.</dd> 
<dt><b>--noarchive</b></dt> 
<dd>File should never be archived. Useful if this is a temporary file, for example.</dd> 
<dt><b>--dirty</b></dt> 
<dd>File content is not in sync with HSM backend. File should be archived again. (root only)</dd> 
<dt><b>--exists</b></dt> 
<dd>A file copy exists in HSM backend. Useful mostly for debugging. (root only)</dd> 
<dt><b>--archived</b></dt> 
<dd>An up-to-date file copy exists in HSM backend. Useful mostly for debugging. (root only)</dd> 
<dt><b>--lost</b></dt> 
<dd>File copy in HSM backend is not usable anymore and file could not be restored. It should be archived again. (root only)</dd> 
<dt><b>--archive-id</b><i> NUM</i></dt> 
<dd>Set archive number identifier to value <i>NUM</i>. If archive-id is 0 or option is not provided, then default identifier 0 is used and means no identifier change.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display current HSM flag for foo:</p> <pre><b># lfs hsm_state /mnt/lustre/foo</b>
/mnt/lustre/foo: (0x0000000b) exists dirty archived, archive_id: 1
</pre> <p>Force a file to be considered as modified in lustre (dirty):</p> <pre><b># lfs hsm_set --dirty /mnt/lustre/motd</b>
</pre> <h2>AUTHORS</h2>
<p>Written by Aurelien Degremont.</p> <h2>AVAILABILITY</h2>
<p><b>lfs hsm_action</b>, <b>lfs hsm_clear</b>, <b>lfs hsm_set</b> and <b>lfs hsm_state</b> are part of the <b>lustre</b>(7) filesystem package. <b>lfs hsm_action</b> was added in release 1.7.0. <b>lfs hsm_clear</b> was added in release 2.4.0. <b>lfs hsm_set</b> and <b>lfs hsm_state</b> were added in release 2.0.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1)</p>

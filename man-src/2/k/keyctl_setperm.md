---
title: "KEYCTL_SETPERM(2)"
name: "keyctl_setperm"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_setperm/"
description: "keyctl_setperm – change the permissions mask on a key"
---

<p>KEYCTL_SETPERM – change the permissions mask on a key</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_SETPERM, key_serial_t key,
             key_perm_t perms);</code></pre><h2>DESCRIPTION</h2>
<p>Change the permissions of the key with the ID provided in the <i>key</i> argument to the permissions provided in the <i>perms</i> argument.</p>
<p>If the caller doesn't have the <b>CAP_SYS_ADMIN</b> capability, it can change permissions only for the keys it owns. (More precisely: the caller's filesystem UID must match the UID of the key.)</p>
<p>The key must grant <i>setattr</i> permission to the caller <i>regardless</i> of the caller's capabilities.</p>
<p>The permissions in <i>perms</i> specify masks of available operations for each of the following user categories:</p>
<dl> 
<dt><i>possessor</i> (since Linux 2.6.14)</dt> 
<dd>This is the permission granted to a process that possesses the key (has it attached searchably to one of the process's keyrings); see <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7).</dd> 
<dt><i>user</i></dt> 
<dd>This is the permission granted to a process whose filesystem UID matches the UID of the key.</dd> 
<dt><i>group</i></dt> 
<dd>This is the permission granted to a process whose filesystem GID or any of its supplementary GIDs matches the GID of the key.</dd> 
<dt><i>other</i></dt> 
<dd>This is the permission granted to other processes that do not match the <i>user</i> and <i>group</i> categories.</dd>
</dl>
<p>The <i>user</i>, <i>group</i>, and <i>other</i> categories are exclusive: if a process matches the <i>user</i> category, it will not receive permissions granted in the <i>group</i> category; if a process matches the <i>user</i> or <i>group</i> category, then it will not receive permissions granted in the <i>other</i> category.</p>
<p>The <i>possessor</i> category grants permissions that are cumulative with the grants from the <i>user</i>, <i>group</i>, or <i>other</i> category.</p>
<p>Each permission mask is eight bits in size, with only six bits currently used. The available permissions are:</p>
<dl> 
<dt><i>view</i></dt> 
<dd>This permission allows reading attributes of a key.</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_describe/">KEYCTL_DESCRIBE</a></b>(2const) operation.</dd></dl>
<p>The permission bits for each category are:</p> <dl> 
<dt><b>KEY_POS_VIEW</b></dt> 
 
<dt><b>KEY_USR_VIEW</b></dt> 
 
<dt><b>KEY_GRP_VIEW</b></dt> 
 
<dt><b>KEY_OTH_VIEW</b></dt> 

</dl> <dl> 
<dt><i>read</i></dt> 
<dd>This permission allows reading a key's payload.</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_read/">KEYCTL_READ</a></b>(2const) operation.</dd> 
 
<dd>The permission bits for each category are</dd></dl> <dl> 
<dt><b>KEY_POS_READ</b></dt> 
 
<dt><b>KEY_USR_READ</b></dt> 
 
<dt><b>KEY_GRP_READ</b></dt> 
 
<dt><b>KEY_OTH_READ</b></dt> 

</dl> <dl> 
<dt><i>write</i></dt> 
<dd>This permission allows update or instantiation of a key's payload. For a keyring, it allows keys to be linked and unlinked from the keyring,</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_update/">KEYCTL_UPDATE</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_revoke/">KEYCTL_REVOKE</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_clear/">KEYCTL_CLEAR</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const), and <b><a href="/docs/linux/man/2-keyctl_unlink/">KEYCTL_UNLINK</a></b>(2const) operations.</dd> 
 
<dd>The permission bits for each category are:</dd></dl> <dl> 
<dt><b>KEY_POS_WRITE</b></dt> 
 
<dt><b>KEY_USR_WRITE</b></dt> 
 
<dt><b>KEY_GRP_WRITE</b></dt> 
 
<dt><b>KEY_OTH_WRITE</b></dt> 

</dl> <dl> 
<dt><i>search</i></dt> 
<dd>This permission allows keyrings to be searched and keys to be found. Searches can recurse only into nested keyrings that have <i>search</i> permission set.</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_get_keyring_id/">KEYCTL_GET_KEYRING_ID</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_join_session_keyring/">KEYCTL_JOIN_SESSION_KEYRING</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_search/">KEYCTL_SEARCH</a></b>(2const), and <b>KEYCTL_INVALIDATE (2const)</b> operations.</dd> 
 
<dd>The permission bits for each category are:</dd></dl> <dl> 
<dt><b>KEY_POS_SEARCH</b></dt> 
 
<dt><b>KEY_USR_SEARCH</b></dt> 
 
<dt><b>KEY_GRP_SEARCH</b></dt> 
 
<dt><b>KEY_OTH_SEARCH</b></dt> 

</dl> <dl> 
<dt><i>link</i></dt> 
<dd>This permission allows a key or keyring to be linked to.</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const) and <b><a href="/docs/linux/man/2-keyctl_session_to_parent/">KEYCTL_SESSION_TO_PARENT</a></b>(2const) operations.</dd> 
 
<dd>The permission bits for each category are:</dd></dl> <dl> 
<dt><b>KEY_POS_LINK</b></dt> 
 
<dt><b>KEY_USR_LINK</b></dt> 
 
<dt><b>KEY_GRP_LINK</b></dt> 
 
<dt><b>KEY_OTH_LINK</b></dt> 

</dl> <dl> 
<dt><i>setattr</i> (since Linux 2.6.15)</dt> 
<dd>This permission allows a key's UID, GID, and permissions mask to be changed.</dd>
<dd>This permission is required for the <b><a href="/docs/linux/man/2-keyctl_revoke/">KEYCTL_REVOKE</a></b>(2const), <b><a href="/docs/linux/man/2-keyctl_chown/">KEYCTL_CHOWN</a></b>(2const), and <b>KEYCTL_SETPERM (2const)</b> operations.</dd> 
 
<dd>The permission bits for each category are:</dd></dl> <dl> 
<dt><b>KEY_POS_SETATTR</b></dt> 
 
<dt><b>KEY_USR_SETATTR</b></dt> 
 
<dt><b>KEY_GRP_SETATTR</b></dt> 
 
<dt><b>KEY_OTH_SETATTR</b></dt> 

</dl> <p>As a convenience, the following macros are defined as masks for all of the permission bits in each of the user categories:</p> <dl> 
<dt><b>KEY_POS_ALL</b></dt> 
 
<dt><b>KEY_USR_ALL</b></dt> 
 
<dt><b>KEY_GRP_ALL</b></dt> 
 
<dt><b>KEY_OTH_ALL</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>operation</i> was <b>KEYCTL_SETPERM</b> and an invalid permission bit was specified in <i>perms</i>.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b><a href="/docs/linux/man/3-keyctl_setperm/">keyctl_setperm</a></b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl_setperm/">keyctl_setperm</a></b>(3)</p>

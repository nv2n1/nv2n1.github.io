---
title: "keyctl_watch_key(3)"
name: "keyctl_watch_key"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_watch_key/"
description: "keyctl_watch_key – Watch for changes to a key"
---

<p>keyctl_watch_key – Watch for changes to a key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_watch_key(key_serial_t key,
                      int watch_queue_fd
                      int watch_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_watch_key</b>() sets or removes a watch on <i>key</i>.</p>
<p><i>watch_id</i> specifies the ID for a watch that will be included in notification messages. It can be between 0 and 255 to add a key; it should be -1 to remove a key.</p>
<p><i>watch_queue_fd</i> is a file descriptor attached to a watch_queue device instance. Multiple openings of a device provide separate instances. Each device instance can only have one watch on any particular key.</p> <h3>Notification Record</h3>
<p>Key-specific notification messages that the kernel emits into the buffer have the following format:</p>

<pre>struct key_notification {
	struct watch_notification watch;
	__u32	key_id;
	__u32	aux;
};
</pre><p>The <i>watch.type</i> field will be set to <b>WATCH_TYPE_KEY_NOTIFY</b> and the <i>watch.subtype</i> field will contain one of the following constants, indicating the event that occurred and the watch_id passed to keyctl_watch_key() will be placed in <i>watch.info</i> in the ID field. The following events are defined:</p>
<dl> 
<dt><b>NOTIFY_KEY_INSTANTIATED</b></dt> 
<dd>This indicates that a watched key got instantiated or negatively instantiated. <i>key_id</i> indicates the key that was instantiated and <i>aux</i> is unused.</dd> 
<dt><b>NOTIFY_KEY_UPDATED</b></dt> 
<dd>This indicates that a watched key got updated or instantiated by update. <i>key_id</i> indicates the key that was updated and <i>aux</i> is unused.</dd> 
<dt><b>NOTIFY_KEY_LINKED</b></dt> 
<dd>This indicates that a key got linked into a watched keyring. <i>key_id</i> indicates the keyring that was modified <i>aux</i> indicates the key that was added.</dd> 
<dt><b>NOTIFY_KEY_UNLINKED</b></dt> 
<dd>This indicates that a key got unlinked from a watched keyring. <i>key_id</i> indicates the keyring that was modified <i>aux</i> indicates the key that was removed.</dd> 
<dt><b>NOTIFY_KEY_CLEARED</b></dt> 
<dd>This indicates that a watched keyring got cleared. <i>key_id</i> indicates the keyring that was cleared and <i>aux</i> is unused.</dd> 
<dt><b>NOTIFY_KEY_REVOKED</b></dt> 
<dd>This indicates that a watched key got revoked. <i>key_id</i> indicates the key that was revoked and <i>aux</i> is unused.</dd> 
<dt><b>NOTIFY_KEY_INVALIDATED</b></dt> 
<dd>This indicates that a watched key got invalidated. <i>key_id</i> indicates the key that was invalidated and <i>aux</i> is unused.</dd> 
<dt><b>NOTIFY_KEY_SETATTR</b></dt> 
<dd>This indicates that a watched key had its attributes (owner, group, permissions, timeout) modified. <i>key_id</i> indicates the key that was modified and <i>aux</i> is unused.</dd>
</dl> <h3>Removal Notification</h3>
<p>When a watched key is garbage collected, all of its watches are automatically destroyed and a notification is delivered to each watcher. This will normally be an extended notification of the form:</p>

<pre>struct watch_notification_removal {
	struct watch_notification watch;
	__u64	id;
};
</pre><p>The <i>watch.type</i> field will be set to <b>WATCH_TYPE_META</b> and the <i>watch.subtype</i> field will contain <b>WATCH_META_REMOVAL_NOTIFICATION</b>. If the extended notification is given, then the length will be 2 units, otherwise it will be 1 and only the header will be present.</p>
<p>The watch_id passed to <i>keyctl_watch_key</i>() will be placed in <i>watch.info</i> in the ID field.</p>
<p>If the extension is present, <i>id</i> will be set to the ID of the destroyed key.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_watch_key</b>() returns <b>0 .</b> On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd>The specified key does not exist.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The specified key has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The specified key has been revoked.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The named key exists, but does not grant <b>view</b> permission to the calling process.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The specified key already has a watch on it for that device instance (add only).</dd> 
<dt><b>EBADSLT</b></dt> 
<dd>The specified key doesn't have a watch on it (removal only).</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>

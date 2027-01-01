---
title: "nvme_read_key(2)"
name: "nvme_read_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_read_key/"
description: "nvme_read_key – Read key raw data"
---

<p>nvme_read_key – Read key raw data</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned char * nvme_read_key (long keyring_id , long key_id , int *len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring_id</dt> 
<dd>Id of the keyring holding key_id</dd> 
<dt>key_id</dt> 
<dd>Key id</dd> 
<dt>len</dt> 
<dd>Length of the returned data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Links the keyring specified by <i>keyring_id</i> into the session keyring and reads the payload of the key specified by <i>key_id</i>. <i>len</i> holds the size of the returned buffer. If <i>keyring</i> is 0 the default keyring '.nvme' is used.</p> <h2>RETURN</h2>
<p>Pointer to the payload on success, or NULL with errno set otherwise.</p>

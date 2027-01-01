---
title: "nvme_update_key(2)"
name: "nvme_update_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_update_key/"
description: "nvme_update_key – Update key raw data"
---

<p>nvme_update_key – Update key raw data</p> <h2>SYNOPSIS</h2>
<pre><code>long nvme_update_key (long keyring_id , const char *key_type , const char *identity , unsigned char *key_data , int key_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring_id</dt> 
<dd>Id of the keyring holding key_id</dd> 
<dt>key_type</dt> 
<dd>Type of the key to insert</dd> 
<dt>identity</dt> 
<dd>Key identity string</dd> 
<dt>key_data</dt> 
<dd>Raw data of the key</dd> 
<dt>key_len</dt> 
<dd>Length of <i>key_data</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Links the keyring specified by <i>keyring_id</i> into the session keyring and updates the key reference by <i>identity</i> with <i>key_data</i>. The old key with identity <i>identity</i> will be revoked to make it inaccessible.</p> <h2>RETURN</h2>
<p>Key id of the new key or 0 with errno set otherwise.</p>

---
title: "vfs_ceph_new(8)"
name: "vfs_ceph_new"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_ceph_new/"
description: "vfs_ceph_new – Utilize features provided by libcephfs low-level APIs"
---

<p>vfs_ceph_new – Utilize features provided by libcephfs low-level APIs</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = ceph_new</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/8-samba/">samba</a></b>(8) suite.</p>
<p>The vfs_ceph_new VFS module exposes CephFS specific features for use by Samba.</p>
<p>Ceph is a distributed network file system designed to provide excellent performance, reliability, and scalability. This is a shared library allowing applications to access a Ceph distributed file system via a POSIX-like interface.</p>
<p>This module can be combined with other modules, but it should be the last module in the vfs objects list. Modules added to this list to the right of the ceph entry may not have any effect at all.</p>
<p>vfs_ceph_new performs mapping between Windows and POSIX Access Control Lists (ACLs). To ensure correct processing and enforcement of POSIX ACLs, the following Ceph configuration parameters are automatically applied:</p>
 <pre>		client acl type = posix_acl
		fuse default permissions = false</pre> <p><b>NOTE</b>: This is a second implementation of a ceph module which uses libcephfs low-level APIs (compared to the original <b>vfs_ceph</b>(8) module which uses path-based APIs). Using the low-level API allows more optimized and fine-grained access to the Ceph storage layer.</p> <h2>CONFIGURATION</h2>
<p>vfs_ceph_new requires that the underlying share path is a Ceph filesystem.</p>
 <pre>		<i>[share]</i>
		<b>vfs objects = ceph_new</b>
		<b>path = /non-mounted/cephfs/path</b>
		<b>kernel share modes = no</b></pre> <p>Since vfs_ceph_new does not require a filesystem mount, the share path is treated differently: it is interpreted as an absolute path within the Ceph filesystem on the attached Ceph cluster. In a ctdb cluster environment where ctdb manages Samba, CTDB_SAMBA_SKIP_SHARE_CHECK=yes must be configured to disable local share path checks, otherwise ctdb will not reach a healthy state.</p>
<p>Note that currently kernel share modes have to be disabled in a share running with the CephFS vfs module for file serving to work properly.</p> <h2>OPTIONS</h2>
<p>ceph_new:config_file = path</p>
<p>Allows one to define a ceph configfile to use. Empty by default.</p><p>Example: ceph_new:config_file = /etc/ceph/ceph.conf</p> <p>ceph_new:user_id = name</p>
<p>Allows one to explicitly set the client ID used for the CephFS mount handle. Empty by default (use the libcephfs client default).</p><p>Example: ceph_new:user_id = samba</p> <p>ceph_new:filesystem = fs_name</p>
<p>Allows one to explicitly select the CephFS file system to use when the Ceph cluster supports more than one file system. Empty by default (use the default file system of the Ceph cluster).</p><p>Example: ceph_new:filesystem = myfs2</p> <p>ceph_new:proxy = [ yes | no | auto ]</p>
<p>Allows one to indicate use of the libcephfs proxy library for optimized resource utilization, allowing more simultaneous client connections. Prerequisites include the presence of <i>libcephfs_proxy.so.X</i> shared library file under loadable locations for dynamic linker and an active(running) <i>libcephfsd</i> daemon.</p>

<p>•<b>no</b> (default) - Do not use the proxy library but regular connection through <i>libcephfs.so.X</i>.</p>

<p>•<b>yes</b> - Always use the proxy library and fail the client connection request if prerequisites are unmet.</p>

<p>•<b>auto</b> - Attempt to use the proxy library but fall back to the regular cephfs connection if prerequisites are unmet.</p>
 <p>ceph_new:fscrypt = [ disabled | none | keybridge ]</p>
<p>Configures the CephFS client to enable FSCrypt-style encrypted (sub-)volume support. If enabled, encryption is applied automatically to empty shares and future connections to said share will require FSCrypt with the same key material.</p>

<p>•<b>disabled</b> (default) - FSCrypt support is disabled.</p>

<p>•<b>none</b> - An alias for <b>disabled</b>.</p>

<p>•<b>keybridge</b> - Enable CephFS FSCrypt support using the keybridge RPC API for fetching key material. Setting this option requires that the options <b>ceph_new:keybridge socket</b>, <b>ceph_new:keybridge scope</b>, and <b>ceph_new:keybridge name</b> be specified.</p>
 <p>ceph_new:keybridge socket = type:path</p>
<p>Configures the CephFS FSCrypt support to communicate with a KeyBridge server listening to the provided socket. The KeyBridge server uses the varlink KeyBridge protocol to fetch key material from one or more key distribution services, such as KMIP for example.</p><p>The only permitted type is <b>unix</b>. The path value is a path to a unix domain socket for a keybridge server. For example: unix:/run/keybridge/keybridge.sock</p>
<p>If specified, this option requires the options <b>ceph_new:keybridge scope</b> and <b>ceph_new:keybridge name</b> to be specified.</p> <p>ceph_new:keybridge scope = scope</p>
<p>Set the scope value for KeyBridge API requests. The scope identifies a context for keys, typically mapping to a particular backend. The available scope values depend on the configuration of the KeyBridge server. For example: &quot;kmip.testing&quot;.</p><p>If specified, this option requires the options <b>ceph_new:keybridge socket</b> and <b>ceph_new:keybridge name</b> to be specified.</p> <p>ceph_new:keybridge name = name</p>
<p>Set the name value for KeyBridge API requests. The name or identifier for a key, within a scope, that the KeyBridge server will be use to &quot;unlock&quot; the encryption for this share. For example: &quot;volume1&quot;.</p><p>If specified, this option requires the options <b>ceph_new:keybridge socket</b> and <b>ceph_new:keybridge scope</b> to be specified.</p> <p>ceph_new:keybridge kind = [ B64 | VALUE ]</p>
<p>Set the kind of the data field for KeyBridge API requests. A KeyBridge server is capable of data exchange using either Base64 encoded strings (B64) or plain text (VALUE). Depending on the scope, a server may be able to fetch key material in one form or the other. Use this option to manually select the data kind.</p><p>If unspecified, B64 will be used.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>

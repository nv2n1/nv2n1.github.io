---
title: "shib-seckeygen(8)"
name: "shib-seckeygen"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shib-seckeygen/"
description: "shib-seckeygen – Rotate the keys of a Versioned DataSealer"
---

<p>shib-seckeygen – Rotate the keys of a Versioned DataSealer</p> <h2>SYNOPSIS</h2>
<pre><code>shib-seckeygen [-o output-dir] [-f filename]
[-h history-length] [-b key-size]
[-u user] [-g group]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Versioned</i> &lt;DataSealer&gt; type is designed for production use and obtains its key material from a simple flat file that allows a history of several keys to be kept to decrypt older data and continuously rotate the encryption key on a regular basis, usually daily.</p>
<p>The flat file format consists of lines of the form &lt;name&gt;:&lt;key&gt;, where the name is typically a number for record keeping but can be any label, and the key is base64-encoded. The key length dictates which AES-GCM algorithm is used, among the supported key sizes (128,192,256). The &quot;default&quot; key used for new operations is the last line in the file.</p>
<p>This script provides a simple means of rotating the key, and the Service Provider software will typically detect when the file changes and reload it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>key-size</i></dt> 
<dd>Number of random bits in the newly generated key. See above for the supported sizes. The default is 128.</dd> 
<dt><b>-g</b> <i>group</i></dt> 
<dd>Change the group ownership of the key file to this group. The default is &quot;_shibd&quot;.</dd> 
<dt><b>-h</b> <i>history-length</i></dt> 
<dd>The maximum number of keys to keep in the file. The default is 14.</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>The name of the file containing the keys in <i>output-dir</i>. The default is &quot;sealer.keys&quot;.</dd> 
<dt><b>-o</b> <i>output-dir</i></dt> 
<dd>The key file and a temporary key file are created in this directory. The default is &quot;/etc/shibboleth&quot;.</dd> 
<dt><b>-u</b> <i>user</i></dt> 
<dd>Change the ownership of the key file to this user. The default is &quot;_shibd&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/shibboleth/sealer.keys</i></dt> 
<dd>The default key file rotated by this script.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ferenc Wágner for Debian GNU/Linux using the text on https://wiki.shibboleth.net/confluence/display/SP3/VersionedDataSealer.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018 Shibboleth Project. License: Creative Commons Attribution-ShareAlike 3.0.</p>

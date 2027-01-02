---
title: "buildbox-fuse(1)"
name: "buildbox-fuse"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildbox-fuse/"
description: "buildbox-fuse – buildbox-fuse"
---

<p>buildbox-fuse – buildbox-fuse</p> <h2>DESCRIPTION</h2>
<p>usage: debian/buildbox/usr/bin/buildbox-fuse [OPTIONS] MOUNTPOINT</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information and exit</dd> 
<dt><b>--local</b>=<i>PATH</i></dt> 
<dd>Local CAS cache directory</dd> 
<dt><b>--input-digest</b>=<i>PATH</i></dt> 
<dd>Path to input directory digest</dd> 
<dt><b>--input-digest-value</b>=<i>DIGEST</i></dt> 
<dd>Input directory digest with DIGEST specified as &lt;hash&gt;/&lt;size&gt;</dd> 
<dt><b>--output-digest</b>=<i>PATH</i></dt> 
<dd>Path to output directory digest</dd> 
<dt><b>--digest-function</b>=<i>FUNCTION</i></dt> 
<dd>Digest function (default: SHA256, optionsSHA512, SHA384, SHA256, SHA1, MD5)</dd> 
<dt><b>--remote</b>=<i>URL</i></dt> 
<dd>URL for remote CAS server</dd> 
<dt><b>--server-cert</b>=<i>PATH</i></dt> 
<dd>Public server certificate for TLS (PEM-encoded)</dd> 
<dt><b>--client-key</b>=<i>PATH</i></dt> 
<dd>Private client key for TLS (PEM-encoded)</dd> 
<dt><b>--client-cert</b>=<i>PATH</i></dt> 
<dd>Public client certificate for TLS (PEM-encoded)</dd> 
<dt><b>--prefetch</b></dt> 
<dd>Prefetch input directory from CAS server</dd> 
<dt><b>--output-times</b>=<i>PATH</i></dt> 
<dd>Path for timestamp output file</dd> 
<dt><b>--capture-mtime</b></dt> 
<dd>Capture last modification timestamps</dd> 
<dt><b>--capture-mode</b></dt> 
<dd>Capture file modes</dd>
</dl>

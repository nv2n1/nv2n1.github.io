---
title: "bst-artifact-server(1)"
name: "bst-artifact-server"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bst-artifact-server/"
description: "bst-artifact-server – CAS Artifact Server"
---

<p>bst-artifact-server – CAS Artifact Server</p> <h2>SYNOPSIS</h2>
<pre><code>bst-artifact-server [OPTIONS] REPO</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-p,</b> --port INTEGER</dt> 
<dd>Port number [required]</dd> 
<dt><b>--server-key</b> TEXT</dt> 
<dd>Private server key for TLS (PEM-encoded)</dd> 
<dt><b>--server-cert</b> TEXT</dt> 
<dd>Public server certificate for TLS (PEM-encoded)</dd> 
<dt><b>--client-certs</b> TEXT</dt> 
<dd>Public client certificates for TLS (PEM-encoded)</dd> 
<dt><b>--enable-push</b></dt> 
<dd>Allow clients to upload blobs and update artifact cache</dd> 
<dt><b>--quota</b> INTEGER</dt> 
<dd>Maximum disk usage in bytes [default: 10000000000.0]</dd> 
<dt><b>--index-only</b></dt> 
<dd>Only provide the BuildStream artifact and source services (&quot;index&quot;), not the CAS (&quot;storage&quot;)</dd> 
<dt><b>--log-level</b> [warning|info|trace]</dt> 
<dd>The log level to launch with</dd>
</dl>

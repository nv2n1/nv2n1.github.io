---
title: "upki(1)"
name: "upki"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upki/"
description: "upki – manual page for upki 1.0.0-beta.3"
---

<p>upki – manual page for upki 1.0.0-beta.3</p> <h2>SYNOPSIS</h2>
<pre><code>upki [OPTIONS] &lt;COMMAND&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Platform-independent browser-grade certificate infrastructure</p> <h3>Commands:</h3>
<dl> 
<dt>fetch</dt> 
<dd>Update the local cache of crlite filters, downloading them as needed</dd> 
<dt>verify</dt> 
<dd>Verifies the local cache of crlite filters</dd> 
<dt>revocation</dt> 
<dd>Checks the revocation status of a certificate</dd> 
<dt>show-config-path</dt> 
<dd>Print the location of the configuration file</dd> 
<dt>show-config</dt> 
<dd>Print the configuration that will be used</dd> 
<dt>help</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--config-file</b> &lt;CONFIG_FILE&gt;</p>
<dl> 
<dt>Use this specific configuration file.</dt> 
<dd>This must exist.</dd>
<dd>If not specified, this tool looks for its configuration file in a platform-standard local directory.</dd></dl>
<p><b>--verbose</b></p>
<dl> 
 
<dd>Emit logging output</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>

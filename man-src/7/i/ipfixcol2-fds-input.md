---
title: "ipfixcol2-fds-input(7)"
name: "ipfixcol2-fds-input"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-fds-input/"
description: "ipfixcol2-fds-input – FDS File (input plugin)"
---

<p>ipfixcol2-fds-input - FDS File (input plugin)</p> <h2>Description</h2>
<p>The plugin reads flow data from one or more files in FDS File format. It is possible to use it to load flow records previously stored using FDS output plugin.</p>
<p>Unlike UDP and TCP input plugins which infinitely waits for data from NetFlow/IPFIX exporters, the plugin will terminate the collector after all files are processed.</p> <h2>Example configuration</h2> 
<pre>&lt;input&gt;
    &lt;name&gt;FDS File&lt;/name&gt;
    &lt;plugin&gt;fds&lt;/plugin&gt;
    &lt;params&gt;
        &lt;path&gt;/tmp/flow/file.ipfix&lt;/path&gt;
    &lt;/params&gt;
&lt;/input&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>Path to file(s) in IPFIX File format. It is possible to use asterisk instead of a filename/directory, tilde character (i.e. &quot;~&quot;) instead of the home directory of the user, and brace expressions (i.e. &quot;/tmp/{source1,source2}/file.ipfix&quot;). Directories and non-IPFIX Files that match the file pattern are skipped/ignored.</dd> 
<dt><b><b>msgSize</b></b></dt> 
<dd>Maximum size of the internally generated IPFIX Messages to which the content of the file is inserted. [default: 32768, min: 512]</dd> 
<dt><b><b>asyncIO</b></b></dt> 
<dd>Allows to use asynchronous I/O for reading the file. Usually when parts of the file are being read, the process is blocked on synchronous I/O and waits for the operation to complete. However, asynchronous I/O allows the plugin to simultaneously read the file and process flow records, which significantly improves overall performance. (Note: a pool of service threads shared among instances of FDS plugin might be created). [values: true/false, default: true]</dd>
</dl><h2>Author</h2>
<p>Lukas Hutak (lukas.hutak@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2020 CESNET, z.s.p.o.</p>

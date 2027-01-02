---
title: "ipfixcol2-ipfix-input(7)"
name: "ipfixcol2-ipfix-input"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-ipfix-input/"
description: "ipfixcol2-ipfix-input – IPFIX File (input plugin)"
---

<p>ipfixcol2-ipfix-input - IPFIX File (input plugin)</p> <h2>Description</h2>
<p>The plugin reads flow data from one or more files in IPFIX File format. It is possible to use it to load flow records previously stored using IPFIX output plugin.</p>
<p>Unlike UDP and TCP input plugins which infinitely waits for data from NetFlow/IPFIX exporters, the plugin will terminate the collector after all files are processed.</p> <h2>Example configuration</h2> 
<pre>&lt;input&gt;
    &lt;name&gt;IPFIX File&lt;/name&gt;
    &lt;plugin&gt;ipfix&lt;/plugin&gt;
    &lt;params&gt;
        &lt;path&gt;/tmp/flow/file.ipfix&lt;/path&gt;
    &lt;/params&gt;
&lt;/input&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>path</b></b></dt> 
<dd>Path to file(s) in IPFIX File format. It is possible to use asterisk instead of a filename/directory, tilde character (i.e. &quot;~&quot;) instead of the home directory of the user, and brace expressions (i.e. &quot;/tmp/{source1,source2}/file.ipfix&quot;). Directories and non-IPFIX Files that match the file pattern are skipped/ignored.</dd> 
<dt><b><b>bufferSize</b></b></dt> 
<dd>Optional size of the internal buffer to which the content of the file is partly preloaded. [default: 1048576, min: 131072]</dd>
</dl><h2>Author</h2>
<p>Lukas Hutak (lukas.hutak@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2020 CESNET, z.s.p.o.</p>

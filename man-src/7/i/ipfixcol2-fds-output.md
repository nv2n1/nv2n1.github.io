---
title: "ipfixcol2-fds-output(7)"
name: "ipfixcol2-fds-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-fds-output/"
description: "ipfixcol2-fds-output – Flow Data Storage (output plugin)"
---

<p>ipfixcol2-fds-output - Flow Data Storage (output plugin)</p> <h2>Description</h2>
<p>The plugin converts and stores IPFIX Data Records into FDS file format. The file is based on IPFIX, therefore, it provides highly-effective way for long-term storage and stores complete flow records (including all Enterprise-specific fields, biflow, etc.) together with identification of the flow exporters who exported these records.</p>
<p>All data are stored into flat files, which are automatically rotated and renamed every N minutes (by default 5 minutes).</p> <pre><b>Warning</b>: The plugin is still under development and some incompatible
changes in file format may be introduced!</pre>

<h2>Example configuration</h2> 
<pre>&lt;output&gt;
    &lt;name&gt;FDS output&lt;/name&gt;
    &lt;plugin&gt;fds&lt;/plugin&gt;
    &lt;params&gt;
        &lt;storagePath&gt;/tmp/ipfixcol2/fds/&lt;/storagePath&gt;
        &lt;compression&gt;none&lt;/compression&gt;
        &lt;dumpInterval&gt;
            &lt;timeWindow&gt;300&lt;/timeWindow&gt;
            &lt;align&gt;yes&lt;/align&gt;
        &lt;/dumpInterval&gt;
        &lt;outputSelection&gt;
            &lt;element&gt;iana:octetDeltaCount&lt;/element&gt;
            &lt;element&gt;iana@reverse:octetDeltaCount@reverse&lt;/element&gt;
            &lt;element&gt;iana:packetDeltaCount&lt;/element&gt;
            &lt;element&gt;iana@reverse:packetDeltaCount@reverse&lt;/element&gt;
            &lt;element&gt;iana:destinationIPv4Address&lt;/element&gt;
            &lt;element&gt;iana:destinationIPv6Address&lt;/element&gt;
            &lt;element&gt;iana:sourceIPv4Address&lt;/element&gt;
            &lt;element&gt;iana:sourceIPv6Address&lt;/element&gt;
            &lt;element&gt;iana:destinationTransportPort&lt;/element&gt;
            &lt;element&gt;iana:sourceTransportPort&lt;/element&gt;
            &lt;element&gt;iana:protocolIdentifier&lt;/element&gt;
            &lt;element&gt;cesnet:quicSNI&lt;/element&gt;
            &lt;element&gt;cesnet:TLSSNI&lt;/element&gt;
        &lt;/outputSelection&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>storagePath</b></b></dt> 
<dd>The path element specifies the storage directory for data files. Keep on mind that the path must exist in your system. Otherwise, no files are stored. All files will be stored based on the configuration using the following template: <b>&lt;storagePath&gt;/YYYY/MM/DD/flows.&lt;ts&gt;.fds</b> where <b>YYYY/MM/DD</b> means year/month/day and <b>&lt;ts&gt;</b> represents a UTC timestamp in format <b>YYMMDDhhmmss</b>.</dd> 
<dt><b><b>compression</b></b></dt> 
<dd>Data compression helps to significantly reduce size of output files. Following compression algorithms are available:</dd>
</dl> <dl> 
<dt><b><b>none</b></b></dt> 
<dd>Compression disabled [default]</dd> 
<dt><b><b>lz4</b></b></dt> 
<dd>LZ4 compression (very fast, slightly worse compression ration)</dd> 
<dt><b><b>zstd</b></b></dt> 
<dd>ZSTD compression (slightly slower, good compression ration)</dd>
</dl>
<dl> 
<dt><b><b>dumpInterval</b></b></dt> 
<dd>Configuration of output files rotation.</dd>
</dl> <dl> 
<dt><b><b>timeWindow</b></b></dt> 
<dd>Specifies time interval in seconds to rotate files i.e. close the current file and create a new one. [default: 300]</dd> 
<dt><b><b>align</b></b></dt> 
<dd>Align file rotation with next N minute interval. For example, if enabled and window size is 5 minutes long, files will be created at 0, 5, 10, etc. [values: yes/no, default: yes]</dd>
</dl>
<dl> 
<dt><b><b>outputSelection</b></b></dt> 
<dd>Select only a subset of fields that will be saved in output. A list of IPFIX elements is provided. Any fields of an element that are not a part of this list will be skipped and not included in the resulting FDS output file. Note that when [default: all fields]</dd>
</dl> <dl> 
<dt><b><b>element</b></b></dt> 
<dd>The identifier of the IPFIX element in the form of <b>SCOPE_NAME:ELEMENT_NAME</b>, for example <b>iana:sourceIPv4Address</b>. <b>SCOPE_NAME:</b> prefix can be omitted in case of &quot;iana:&quot;. Note: Reverse elements use the following naming pattern <b>iana@reverse:sourceIPv4Address@reverse</b></dd>
</dl>
<dl> 
<dt><b><b>asyncIO</b></b></dt> 
<dd>Allows to use asynchronous I/O for writing to the file. Usually when parts of the file are being written, the process is blocked on synchronous I/O and waits for the operation to complete. However, asynchronous I/O allows the plugin to simultaneously write to file and process flow records, which significantly improves overall performance. (Note: a pool of service threads shared among instances of FDS plugin might be created). [values: true/false, default: true]</dd>
</dl><h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2019 CESNET, z.s.p.o.</p>

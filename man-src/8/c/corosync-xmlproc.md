---
title: "corosync-xmlproc(8)"
name: "corosync-xmlproc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-xmlproc/"
description: "corosync-xmlproc – Converts corosync.xml to the Corosync configuration file."
---

<p>corosync-xmlproc – Converts corosync.xml to the Corosync configuration file.</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-xmlproc input_xml [output_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-xmlproc</b> Converts valid corosync.xml file to the Corosync configuration file format. Command internally uses <b>xsltproc</b> for XML conversion.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>input_xml</b></dt> 
<dd>Valid XML file to convert.</dd> 
<dt><b>output_file</b></dt> 
<dd>Destination file name. If parameter is - or omitted, output is written to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-corosync-xml/">corosync.xml</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>

---
title: "ova-compose(1)"
name: "ova-compose"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ova-compose/"
description: "ova-compose – Create an Open Virtual Appliance (OVA) or OVF from a YAML configuration file"
---

<p>ova-compose – Create an Open Virtual Appliance (OVA) or OVF from a YAML configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>ova-compose -i input_file -o output_file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ova-compose</b> command generates an Open Virtual Appliance (OVA) or OVF package from a YAML configuration file. It is part of the open-vmdk suite and can produce either a single OVA file, just the OVF, or a directory containing the OVF, manifest, and associated virtual disk files.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i, --input_file</b> <i>input_file</i></dt> 
<dd>Specify the YAML configuration file to use.  </dd> 
<dt><b>-o, --output_file</b> <i>output_file</i></dt> 
<dd>Specify the output file or directory.  </dd> 
<dt><b>--format</b> <i>format</i></dt> 
<dd>Specify the output format: - <b>ova</b> → create an OVA file - <b>ovf</b> → create only an OVF file - <b>dir</b> → create a directory containing OVF, manifest, and device files If not provided, the format is guessed from the output file extension (`.ova` or `.ovf`).  </dd> 
<dt><b>--param</b> <i>key=value</i></dt> 
<dd>Set a parameter for the configuration. Multiple parameters can be specified.  </dd> 
<dt><b>--checksum-type</b> <i>sha256|sha512</i></dt> 
<dd>Set the checksum type for the manifest file. Default is <b>sha256</b>.   </dd>
</dl> <h2>EXAMPLES</h2> <h3>Generate an OVA from a minimal configuration:</h3>
<p>An example YAML file for <b>ova-compose</b> is installed in:</p>
<p>/usr/share/doc/open-vmdk/examples/example.yaml</p>

<pre>$ ova-compose  -i example.yaml -o example.ova --param rootdisk=example.vmdk</pre>
 <h2>SEE ALSO</h2>
<p><b>mkova (1),</b> <b>vmdk-convert (1),</b> <b>ovfenv (1)</b></p>
 <h2>AUTHOR</h2>
<p>Written by Mégane Vilain &lt;megane.vilain@gmail.com&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/vmware/open-vmdk/issues&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Mégane Vilain Licensed under the Apache License, Version 2.0.</p>

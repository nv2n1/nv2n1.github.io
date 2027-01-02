---
title: "ovfenv(1)"
name: "ovfenv"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovfenv/"
description: "ovfenv – Show or modify OVF properties for a virtual machine"
---

<p>ovfenv – Show or modify OVF properties for a virtual machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>ovfenv [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ovfenv</b> displays or modifies OVF properties of a virtual machine (VM). Properties may be sourced from guestinfo, a CD-ROM, or Studio's default configuration file. You can optionally modify a property value, which updates both the guestinfo structure and Studio's default file.</p>

<dl> 
<dt>If no arguments are passed, show all the properties in id[key]=value format</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dump</b></dt> 
<dd>Prints the raw OVF XML to stdout.  </dd> 
<dt><b>--key vm.name</b></dt> 
<dd>Show the value of the property named vm.name for the local VM's Equivalent to specifying the property in brackets: <pre>ovfenv --key [vm.name]
    </pre>  </dd> 
<dt><b>--key vm.PROPERTY --id ubuntu8084</b></dt> 
<dd>Show the value of a property for a specific VM named <i>ubbuntu8084</i>. Equivalent to: <pre>ovfenv --key ubuntu8084[vm.PROPERTY]
    </pre>  </dd> 
<dt><b>--key vm.PROPERTY --value= VALUE</b></dt> 
<dd>Set the value of a property for the local VM. Equivalent to: <pre>ovfenv --key [vm.PROPERTY]=VALUE
    </pre>  </dd> 
<dt><b>--key PROPERTY --value=''</b></dt> 
<dd>Clear the value of the specified property for the local VM. Equivalent <pre>ovfenv --key [vm.PROPERTY]=
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>mkova (1),</b> <b>vmdk-convert (1),</b> <b>ova-compose (1)</b></p>
 <h2>AUTHOR</h2>
<p>Written by Mégane Vilain &lt;megane.vilain@gmail.com&gt;</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/vmware/open-vmdk/issues&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Mégane Vilain Licensed under the Apache License, Version 2.0.</p>

---
title: "umad_get_issm_path(3)"
name: "umad_get_issm_path"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umad_get_issm_path/"
description: "umad_get_issm_path – get path of issm device"
---

<p>umad_get_issm_path – get path of issm device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;infiniband/umad.h&gt;
int umad_get_issm_path(char *ca_name, int portnum,char*path,intmax);</code></pre><h2>DESCRIPTION</h2>
<p><b>umad_get_issm_path()</b> resolves path to issm device (which used for setting/clearing PortInfo:CapMask IsSM bit) for <i>portnum</i> of the IB device <i>ca_name</i> , it stores resolved path in <i>path</i> array which cannot exceed <i>max</i> bytes in length (including NULL terminator). <br/> Opening issm device sets PortInfo:CapMask IsSM bit and closing clears it. <br/>
</p> <h2>RETURN VALUE</h2>
<p><b>umad_open_port()</b> returns 0 on success and a negative value on error as follows: <br/> -ENODEV IB device can't be resolved <br/> -EINVAL port is not valid (bad <i>portnum</i> or no umad device)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-umad_open_port/">umad_open_port</a></b>(3), <b><a href="/docs/linux/man/3-umad_get_port/">umad_get_port</a></b>(3)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Sasha Khapyorsky &lt;sashak@voltaire.com&gt;</dt> 

</dl>

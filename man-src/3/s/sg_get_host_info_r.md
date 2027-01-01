---
title: "sg_get_host_info_r(3)"
name: "sg_get_host_info_r"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sg_get_host_info_r/"
description: "sg_get_host_info, sg_get_host_info_r, sg_free_host_info – get general operating system statistics"
---

<p>sg_get_host_info, sg_get_host_info_r, sg_free_host_info – get general operating system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;statgrab.h&gt;
sg_host_info *sg_get_host_info
(size_t *entries);
sg_host_info *sg_get_host_info_r
(size_t *entries);
sg_error sg_free_host_info
(sg_host_info *data);</code></pre><h2>DESCRIPTION</h2>
<p>These calls return details on the operating system and the machine it's running on.</p>
<p><b>API Shortcut</b></p>
<table border="1" style="border-style: solid;"> <tr> <td style="border-right-style: solid;">function</td> <td style="border-right-style: solid;">returns</td> <td>data owner</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_host_info</td> <td style="border-right-style: solid;">sg_host_info *</td> <td>libstatgrab (thread local)</td> </tr> <tr> <td style="border-right-style: solid;">sg_get_host_info_r</td> <td style="border-right-style: solid;">sg_host_info *</td> <td>caller</td> </tr>
</table>
<p>The sg_host_info buffer received from <b>sg_get_host_info_r</b>() must be freed using <b>sg_free_host_info</b>() when not needed any more. The caller is responsible for doing it.</p> <h2>RETURN VALUES</h2>
<p>The structure returned is of type sg_host_info.</p>

<pre>typedef enum {
        sg_unknown_configuration = 0,
        sg_physical_host,
        sg_virtual_machine,
        sg_paravirtual_machine,
        sg_hardware_virtualized
} sg_host_state;
    </pre>

<pre>typedef struct{
        char *os_name;
        char *os_release;
        char *os_version;
        char *platform;
        char *hostname;
        unsigned bitwidth;
        sg_host_state host_state;
        unsigned ncpus;
        unsigned maxcpus;
        time_t uptime;
        time_t systime;
}sg_host_info;
    </pre>
<dl> 
<dt>os_name</dt> 
<dd>The operating system name. (eg. SunOS or Linux)</dd> 
<dt>os_release</dt> 
<dd>The operating system release. (eg. 5.8 or 5.9 or Solaris)</dd> 
<dt>os_version</dt> 
<dd>The version level of the OS.</dd> 
<dt>platform</dt> 
<dd>The hardware platform (architecture) the OS runs on.</dd> 
<dt>hostname</dt> 
<dd>The name of the machine.</dd> 
<dt>uptime</dt> 
<dd>The uptime of the machine in seconds.</dd> 
<dt>systime</dt> 
<dd>The timestamp when the above stats where collected in seconds since epoch</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>

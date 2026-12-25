---
title: "nvme-list-subsys(1)"
name: "nvme-list-subsys"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-list-subsys/"
description: "nvme-list-subsys – List all NVMe subsystems"
---

<p>nvme-list-subsys – List all NVMe subsystems</p> <h2>SYNOPSIS</h2>
<pre><code>nvme list-subsys &lt;device&gt; [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Scan the sysfs tree for NVM Express subsystems and return the controllers for those subsystems as well as some pertinent information about them. If a device is given, print out only the values for the controllers and subsystems leading to the device.</p> <h2>OPTIONS</h2>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2> <pre><b>root@host</b>[1]# nvme list-subsys
nvme-subsys0 - NQN=nvmf-test
\
 +- nvme0 rdma traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.1
 +- nvme1 rdma traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.2
nvme-subsys1 - NQN=nvmf-test2
\
 +- nvme2 rdma traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.2
 +- nvme3 rdma traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.1</pre>  <pre><b>root@host</b>[1]# nvme list-subsys -o json
{
  &quot;Subsystems&quot; : [
    {
      &quot;Name&quot; : &quot;nvme-subsys0&quot;,
      &quot;NQN&quot; : &quot;nvmf-test&quot;
    },
    {
      &quot;Paths&quot; : [
        {
          &quot;Name&quot; : &quot;nvme0&quot;,
          &quot;Transport&quot; : &quot;rdma&quot;,
          &quot;Address&quot; : &quot;traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.1&quot;
        },
        {
          &quot;Name&quot; : &quot;nvme1&quot;,
          &quot;Transport&quot; : &quot;rdma&quot;,
          &quot;Address&quot; : &quot;traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.2&quot;
        }
      ]
    },
    {
      &quot;Name&quot; : &quot;nvme-subsys1&quot;,
      &quot;NQN&quot; : &quot;nvmf-test2&quot;
    },
    {
      &quot;Paths&quot; : [
        {
          &quot;Name&quot; : &quot;nvme2&quot;,
          &quot;Transport&quot; : &quot;rdma&quot;,
          &quot;Address&quot; : &quot;traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.2&quot;
        },
        {
          &quot;Name&quot; : &quot;nvme3&quot;,
          &quot;Transport&quot; : &quot;rdma&quot;,
          &quot;Address&quot; : &quot;traddr=1.1.1.3,trsvcid=4420,host_traddr=1.1.1.1&quot;
        }
      ]
    }
  ]
}</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>root@host</dd>
</dl>
<p>mailto:root@host</p>

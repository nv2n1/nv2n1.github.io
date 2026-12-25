---
title: "nvme-zns-set-zone-desc(1)"
name: "nvme-zns-set-zone-desc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-set-zone-desc/"
description: "nvme-zns-set-zone-desc – Set extended descriptor data for a zone"
---

<p>nvme-zns-set-zone-desc – Set extended descriptor data for a zone</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns set-zone-desc &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--start-lba=&lt;IONUM&gt;, -s &lt;IONUM&gt;]
                        [--zrwaa | -r]
                        [--data=&lt;FILE&gt;, -d &lt;FILE&gt;]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, issues the Zone Management Send command with the Set Zone Descriptor Extensions action. The input will default to stdin. Alternatively, the data may come from a file that can be specified. The data length will automatically be calculated from the zns identify namespace.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;lba&gt;, --start-lba=&lt;lba&gt;</p>
<p>The starting LBA of the zone to manage send.</p>
<p>-r, --zrwaa</p>
<p>Allocate Zone Random Write Area to zone.</p>
<p>-d &lt;FILE&gt;, --data=&lt;FILE&gt;</p>
<p>Optional file for data (default stdin)</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Write &quot;hello world&quot; into the zone descriptor for namespace 1’s first zone (requires device supports a large enough zone extended data)</p> <pre># echo &quot;hello world&quot; | nvme zns set-zone-desc /dev/nvme0 -n 1 -s 0</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>

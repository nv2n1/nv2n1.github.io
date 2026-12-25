---
title: "nvme-zns-zone-mgmt-send(1)"
name: "nvme-zns-zone-mgmt-send"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-zone-mgmt-send/"
description: "nvme-zns-zone-mgmt-send – Zone Management Send command"
---

<p>nvme-zns-zone-mgmt-send – Zone Management Send command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns zone-mgmt-send &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--start-lba=&lt;IONUM&gt;, -s &lt;IONUM&gt;] [--zsaso, -o]
                        [--select-all, -a] [--zsa=&lt;NUM&gt;, -z &lt;NUM&gt;]
                        [--data-len=&lt;IONUM&gt;, -l &lt;IONUM&gt;]
                        [--data=&lt;FILE&gt;, -d &lt;FILE&gt;]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, issues the Zone Management Send command with the requested send action. If the send requires additional data, you may specify the data length. If data is required, the input will default to stdin. Alternatively, the data may come from a file that can be specified.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;lba&gt;, --start-lba=&lt;lba&gt;</p>
<p>The starting LBA of the zone to manage send.</p>
<p>-l &lt;NUM&gt;, --data-len=&lt;NUM&gt;</p>
<p>Send data buffer length</p>
<p>-o, --zsaso</p>
<p>Zone Send Action Specific Option</p>
<p>-a, --select-all</p>
<p>Send command to all zones</p>
<p>-z &lt;NUM&gt;, --zsa=&lt;NUM&gt;</p>
<p>Zone send action.</p>
<p>-l &lt;IONUM&gt;, --data-len=&lt;IONUM&gt;</p>
<p>Buffer length if data required</p>
<p>-d &lt;FILE&gt;, --data=&lt;FILE&gt;</p>
<p>Optional file for data (default stdin)</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Send a zone management command with action set to 1 (close zone) to namespace 1’s first zone:</p> <pre># nvme zns zone-mgmt-send /dev/nvme0 -n 1 -s 0 -z 1</pre> 
<p>•Write &quot;hello world&quot; into the zone descriptor for namespace 1’s first zone (requires device supports a large enough zone extended data)</p> <pre># echo &quot;hello world&quot; | nvme zns zone-mgmt-send /dev/nvme0 -n 1 -s 0 -z 0x10</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>

---
title: "nvme-zns-zone-mgmt-recv(1)"
name: "nvme-zns-zone-mgmt-recv"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-zone-mgmt-recv/"
description: "nvme-zns-zone-mgmt-recv – Zone Management Receive command"
---

<p>nvme-zns-zone-mgmt-recv – Zone Management Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>nvme zns zone-mgmt-recv &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                        [--start-lba=&lt;LBA&gt; | -s &lt;LBA&gt;]
                        [--data-len=&lt;IONUM&gt;, -l &lt;IONUM&gt;]
                        [--zra=&lt;NUM&gt;, -z &lt;NUM&gt;] [--zrasf=&lt;NUM&gt;, -a &lt;NUM&gt;]
                        [--zra-spec-feat, -f] [--output-format=&lt;fmt&gt;, -o &lt;fmt&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, issues the Zone Management Receive command with the requested receive action and additional action specific parameters. This is the generic interface provided for forward compatibility as new actions are created that this program isn’t aware of at the time of its development. As such, this is a generic command that does not do any additional decoding for specific types of data received. This will only report the data as a hex dump, or binary.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;lba&gt;, --start-lba=&lt;lba&gt;</p>
<p>The starting LBA of the zone to manage receive.</p>
<p>-l &lt;NUM&gt; --data-len=&lt;NUM&gt; Received data buffer length</p>
<p>-z &lt;NUM&gt;, --zra=&lt;NUM&gt;</p>
<p>Zone Receive Action</p>
<p>-a &lt;NUM&gt; --zrasf=&lt;NUM&gt; Zone Receive Action Specific field</p>
<p>-f, --zra-spec-feat</p>
<p>Enable Zone Receive Action Specific features</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Output format: normal|json|binary</p> <h2>EXAMPLES</h2>
<p>•Hex dump of a report all zones</p> <pre># nvme zns zone-mgmt-recv /dev/nvme0 -n 1 -s 0 -z 0 -a 0 -l 4k</pre> 
<p>•Binary dump of a report all zones</p> <pre># nvme zns zone-mgmt-recv /dev/nvme0 -n 1 -s 0 -z 0 -a 0 -o -l 4k binary &gt; report.out</pre> <h2>NVME</h2>
<p>Part of nvme-cli</p>

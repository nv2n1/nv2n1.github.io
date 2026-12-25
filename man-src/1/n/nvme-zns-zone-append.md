---
title: "nvme-zns-zone-append(1)"
name: "nvme-zns-zone-append"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-zns-zone-append/"
description: "nvme-zns-zone-append – Send an NVMe write command, provide results"
---

<p>nvme-zns-zone-append – Send an NVMe write command, provide results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-zns-zone-append &lt;device&gt; [--namespace-id=&lt;NUM&gt; | -n &lt;NUM&gt;]
                                [--zslba=&lt;IONUM&gt; | -s &lt;IONUM&gt;]
                                [--data-size=&lt;IONUM&gt; | -z &lt;IONUM&gt;]
                                [--metadata-size=&lt;IONUM&gt; | -y &lt;IONUM&gt;]
                                [--data=&lt;FILE&gt; | -d &lt;FILE&gt;]
                                [--metadata=&lt;FILE&gt; | -M &lt;FILE&gt;]
                                [--limited-retry | -l]
                                [--force-unit-access | -f]
                                [--ref-tag=&lt;NUM&gt; | -r &lt;NUM&gt;]
                                [--app-tag-mask=&lt;NUM&gt; | -m &lt;NUM&gt;]
                                [--app-tag=&lt;NUM&gt; | -a &lt;NUM&gt;]
                                [--prinfo=&lt;NUM&gt; | -p &lt;NUM&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The zone append command writes the logical blocks specified by the command to the medium from the data data buffer provided. Will use stdin by default if you don’t provide a file.</p>
<p>On success, the program will report the LBA that was assigned to the data for the append operation.</p> <h2>OPTIONS</h2>
<p>-n &lt;NUM&gt;, --namespace-id=&lt;NUM&gt;</p>
<p>Use the provided namespace id for the command. If not provided, the namespace id of the block device will be used. If the command is issued to a non-block device, the parameter is required.</p>
<p>-s &lt;IONUM&gt;, --zslba=&lt;IONUM&gt;, -z &lt;IONUM&gt;, --data-size=&lt;IONUM&gt;</p>
<p>Size of data, in bytes.</p>
<p>-y &lt;IONUM&gt;, --metadata-size=&lt;IONUM&gt;</p>
<p>Size of metadata in bytes.</p>
<p>-d &lt;FILE&gt;, --data=&lt;FILE&gt;</p>
<p>Data file providing the data to write. If none provided, contents are sent from STDIN.</p>
<p>-M &lt;FILE&gt;, --metadata=&lt;FILE&gt;</p>
<p>Metadata file, if necessary.</p>
<p>-l, --limited-retry</p>
<p>Sets the limited retry flag.</p>
<p>-f, --force-unit-access</p>
<p>Set the force-unit access flag.</p>
<p>-r &lt;NUM&gt;, --ref-tag=&lt;NUM&gt;</p>
<p>Optional reftag when used with protection information.</p>
<p>-m &lt;NUM&gt;, --app-tag-mask=&lt;NUM&gt;</p>
<p>Optional application tag mask when used with protection information.</p>
<p>-a &lt;NUM&gt;, --app-tag=&lt;NUM&gt;</p>
<p>Optional application tag when used with protection information.</p>
<p>-p &lt;NUM&gt;, --prinfo=&lt;NUM&gt;</p>
<p>Protection Information field definition.</p> <h2>EXAMPLES</h2>
<p>•Append the data &quot;hello world&quot; into 4k worth of blocks into the zone starting at block 0 for namespace 1:</p> <pre># echo &quot;hello world&quot; | nvme zns zone-append /dev/nvme0 -n 1 -s 0 -z 4k</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

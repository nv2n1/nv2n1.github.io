---
title: "nvme-mangoboost-id-ctrl(1)"
name: "nvme-mangoboost-id-ctrl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-mangoboost-id-ctrl/"
description: "nvme-mangoboost-id-ctrl – Send NVMe Identify Controller, return result and structure"
---

<p>nvme-mangoboost-id-ctrl – Send NVMe Identify Controller, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme mangoboost id-ctrl &lt;device&gt; [--vendor-specific | -V] [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify controller command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p>
<p>If having the program decode the output for readability, this version will decode MangoBoost vendor unique portions of the structure.</p> <h2>OPTIONS</h2>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program. This overrides the vendor specific and human readable options.</p>
<p>-V, --vendor-specific</p>
<p>In addition to parsing known fields, this option will dump the vendor specific region of the structure in hex with ascii interpretation.</p>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme mangoboost id-ctrl /dev/nvme0</pre> 
<p>•In addition to showing the known fields, has the program to display the vendor unique field:</p> <pre># nvme mangoboost id-ctrl /dev/nvme0 --vendor-specific
# nvme mangoboost id-ctrl /dev/nvme0 -V</pre> <p>The above will dump the <i>vs</i> buffer in hex since it doesn’t know how to interpret it.</p> 
<p>•Have the program return the raw structure in binary:</p> <pre># nvme mangoboost id-ctrl /dev/nvme0 --raw-binary &gt; id_ctrl.raw
# nvme mangoboost id-ctrl /dev/nvme0 -b &gt; id_ctrl.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> 
<p>•Alternatively you may want to send the data to another program that can parse the raw buffer.</p> <pre># nvme mangoboost id-ctrl /dev/nvme0 --raw-binary | nvme_parse_id_ctrl</pre> <p>The parse program in the above example can be a program that shows the structure in a way you like. The following program is such an example that will parse it and can accept the output through a pipe, '|', as shown in the above example, or you can 'cat' a saved output buffer to it.</p>  <pre>/* File: nvme_parse_id_ctrl.c */
#include &lt;linux/nvme.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
int main(int argc, char **argv)
{
        unsigned char buf[sizeof(struct nvme_id_ctrl)];
        struct nvme_id_ctrl *ctrl = (struct nvme_id_ctrl *)buf;
        if (read(STDIN_FILENO, buf, sizeof(buf)))
                return 1;
        printf(&quot;vid   : %#x\n&quot;, ctrl-&gt;vid);
        printf(&quot;ssvid : %#x\n&quot;, ctrl-&gt;ssvid);
        return 0;
}</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

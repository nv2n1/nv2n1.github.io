---

title: "nvme-id-ns(1)"
name: "nvme-id-ns"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-id-ns/"
description: "nvme-id-ns – Send NVMe Identify Namespace, return result and structure"
---

<p>nvme-id-ns – Send NVMe Identify Namespace, return result and structure</p> <h2>SYNOPSIS</h2>
<pre><code>nvme id-ns &lt;device&gt; [--vendor-specific | -v] [--raw-binary | -b]
                        [--namespace-id=&lt;nsid&gt; | -n &lt;nsid&gt;] [--force]
                        [--human-readable | -H]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends an identify namespace command and provides the result and returned structure.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1). If the character device is given, the '--namespace-id' option is mandatory, otherwise it will use the ns-id of the namespace for the block device you opened. For block devices, the ns-id used can be overridden with the same option.</p>
<p>On success, the structure may be returned in one of several ways depending on the option flags; the structure may be parsed by the program or the raw buffer may be printed to stdout.</p> <h2>OPTIONS</h2>
<p>-n &lt;nsid&gt;, --namespace-id=&lt;nsid&gt;</p>
<p>Retrieve the identify namespace structure for the given nsid. This is required for the character devices, or overrides the block nsid if given. If the controller supports namespace management capability and 0xFFFFFFFF is given, then the controller returns the identify namespace structure that specifies common capabilities across namespaces for the controller.</p>
<p>--force</p>
<p>Request controller return the identify namespace structure even if the namespace is not attached to the controller. This is valid only for controllers at or newer than revision 1.2. Controllers at revision lower than this may interpret the command incorrectly.</p>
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
<p>•Has the program interpret the returned buffer and display the known fields in a human readable format:</p> <pre># nvme id-ns /dev/nvme0n1</pre> 
<p>•If using the character device or overriding namespace id:</p> <pre># nvme id-ns /dev/nvme0 -n 1
# nvme id-ns /dev/nvme0n1 -n 1
# nvme id-ns /dev/nvme0 --namespace-id=1</pre> 
<p>•In addition to showing the known fields, have the program to display the vendor unique field:</p> <pre># nvme id-ns /dev/nvme0n1 --vendor-specific
# nvme id-ns /dev/nvme0n1 -V</pre> <p>The above will dump the 'vs' buffer in hex since it doesn’t know how to interpret it.</p> 
<p>•Have the program return the raw structure in binary:</p> <pre># nvme id-ns /dev/nvme0n1 --raw-binary &gt; id_ns.raw
# nvme id-ns /dev/nvme0n1 -b &gt; id_ns.raw</pre> <p>It is probably a bad idea to not redirect stdout when using this mode.</p> 
<p>•Alternatively you may want to send the data to another program that can parse the raw buffer.</p> <pre># nvme id-ns /dev/nvme0n1 --raw-binary | nvme_parse_id_ns</pre> <p>The parse program in the above example can be a program that shows the structure in a way you like. The following program is such an example that will parse it and can accept the output through a pipe, '|', as shown in the above example, or you can 'cat' a saved output buffer to it.</p>  <pre>/* File: nvme_parse_id_ns.c */
#include &lt;linux/nvme.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
int main(int argc, char **argv)
{
        unsigned char buf[sizeof(struct nvme_id_ns)];
        struct nvme_id_ns *ns = (struct nvme_id_ns *)buf;
        if (read(STDIN_FILENO, buf, sizeof(buf)))
                return 1;
        printf(&quot;nsze : %#llx\n&quot;, ns-&gt;nsze);
        printf(&quot;ncap : %#llx\n&quot;, ns-&gt;ncap);
        return 0;
}</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

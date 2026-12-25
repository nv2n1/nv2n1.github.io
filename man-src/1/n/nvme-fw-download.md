---

title: "nvme-fw-download(1)"
name: "nvme-fw-download"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-fw-download/"
description: "nvme-fw-download – Download all or a portion of an nvme firmware image."
---

<p>nvme-fw-download – Download all or a portion of an nvme firmware image.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme fw-download &lt;device&gt; [--fw=&lt;firmware-file&gt; | -f &lt;firmware-file&gt;]
                        [--xfer=&lt;transfer-size&gt; | -x &lt;transfer-size&gt;]
                        [--offset=&lt;offset&gt; | -O &lt;offset&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Firmware Image Download command is used to download all or a portion of the firmware image for a future update to the controller. The Firmware Image Download command may be submitted while other commands on the Admin Submission Queue or I/O Submission Queues are outstanding. The Firmware Image Download command copies the new firmware image (in whole or in part) to the controller.</p>
<p>The firmware image may be constructed of multiple pieces that are individually downloaded with separate Firmware Image Download commands. Each Firmware Image Download command includes a Dword Offset and Number of Dwords that specify a Dword range. The host software shall ensure that firmware pieces do not have Dword ranges that overlap. Firmware portions may be submitted out of order to the controller.</p>
<p>The new firmware image is not applied as part of the Firmware Image Download command. It is applied following a reset, where the image to apply and the firmware slot it should be committed to is specified with the Firmware Commit command (nvme fw-commit &lt;args&gt;).</p>
<p>Note: nvme-cli must allocate a contiguous (linear) memory buffer and map the firmware binary into it. To do this, nvme-cli first attempts to allocate the buffer using huge TLB pages. If allocation using huge pages fails, it falls back to using posix_memalign() combined with madvise(), though this is also likely to fail.</p>
<p>To increase the likelihood of success, you may want to pre-allocate a number of huge pages before initiating the firmware download:</p>
 <pre>echo 20 &gt; /proc/sys/vm/nr_hugepages</pre> <p>For more details, refer to: <b>https://www.kernel.org/doc/Documentation/vm/hugetlbpage.txt</b></p> <h2>OPTIONS</h2>
<p>-f &lt;firmware-file&gt;, --fw=&lt;firmware-file&gt;</p>
<p>Required argument. This specifies the path to the device’s firmware file on your system that will be read by the program and sent to the device.</p>
<p>-x &lt;transfer-size&gt;, --xfer=&lt;transfer-size&gt;</p>
<p>This specifies the size to split each transfer. This is useful if the device has a max transfer size requirement for firmware. It defaults to 4k.</p>
<p>-O &lt;offset&gt;, --offset=&lt;offset&gt;</p>
<p>This specifies the starting offset in dwords. This is really only useful if your firmware is split in multiple files; otherwise the offset starts at zero and automatically adjusts based on the <i>xfer</i> size given.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>•Transfer a firmware size 128KiB at a time:</p> <pre># nvme fw-download /dev/nvme0 --fw=/path/to/nvme.fw --xfer=0x20000</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

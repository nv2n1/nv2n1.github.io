---
title: "nvme-copy(1)"
name: "nvme-copy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-copy/"
description: "nvme-copy – Send an NVMe Simple Copy command, provide results"
---

<p>nvme-copy – Send an NVMe Simple Copy command, provide results</p> <h2>SYNOPSIS</h2>
<pre><code>nvme-copy &lt;device&gt; [--sdlba=&lt;sdlba&gt; | -d &lt;sdlba&gt;]
                        [--blocks=&lt;nlb-list,&gt; | -b &lt;nlb-list,&gt;]
                        [--slbs=&lt;slbas,&gt; | -s &lt;slbas,&gt;]
                        [--snsids=&lt;snsids,&gt; | -N &lt;snsids,&gt;]
                        [--sopts=&lt;sopts,&gt; | -O &lt;sopts,&gt;]
                        [--limited-retry | -l]
                        [--force-unit-access | -f]
                        [--prinfow=&lt;prinfow&gt; | -p &lt;prinfow&gt;]
                        [--prinfor=&lt;prinfor&gt; | -P &lt;prinfor&gt;]
                        [--ref-tag=&lt;reftag&gt; | -r &lt;reftag&gt;]
                        [--expected-ref-tags=&lt;reftag,&gt; | -R &lt;reftag,&gt;]
                        [--app-tag=&lt;apptag&gt; | -a &lt;apptag&gt;]
                        [--expected-app-tags=&lt;apptag,&gt; | -A &lt;apptag,&gt;]
                        [--app-mask=&lt;appmask&gt; | -m &lt;appmask&gt;]
                        [--expected-app-masks=&lt;appmask,&gt; | -M &lt;appmask,&gt;]
                        [--dir-type=&lt;type&gt; | -T &lt;type&gt;]
                        [--dir-spec=&lt;spec&gt; | -S &lt;spec&gt;]
                        [--format=&lt;entry-format&gt; | -F &lt;entry-format&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]
                        [--timeout=&lt;timeout&gt; | -t &lt;timeout&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The Copy command is used by the host to copy data from one or more source logical block ranges to a single consecutive destination logical block range.</p> <h2>OPTIONS</h2>
<p>-d &lt;sdlba&gt;, --sdlba=&lt;sdlba&gt;</p>
<p>64-bit addr of first destination logical block</p>
<p>-b &lt;nlb-list,&gt;, --blocks=&lt;nlb-list,&gt;</p>
<p>Comma separated list of the number of blocks in each range</p>
<p>-s &lt;slbas,&gt;, --slbs=&lt;slbas,&gt;</p>
<p>Comma separated list of the starting blocks in each range</p>
<p>--snsids=&lt;snsids,&gt;, -N &lt;snsids,&gt;</p>
<p>Comma separated list of the source namespace identifiers in each range</p>
<p>--sopts=&lt;sopts,&gt;, -O &lt;sopts,&gt;</p>
<p>Comma separated list of the source options in each range</p>
<p>-l, --limited-retry</p>
<p>Sets the limited retry flag.</p>
<p>-f, --force-unit-access</p>
<p>Set the force-unit access flag.</p>
<p>-p &lt;prinfow&gt;, --prinfow=&lt;prinfow&gt;</p>
<p>Protection Information field write definition.</p>
<p>-P &lt;prinfor&gt;, --prinfor=&lt;prinfor&gt;</p>
<p>Protection Information field read definition.</p>
<p>-r &lt;reftag&gt;, --ref-tag=&lt;reftag&gt;</p>
<p>initial lba reference tag.</p>
<p>-R &lt;reftag,&gt;, --expected-ref-tags=&lt;reftag,&gt;</p>
<p>expected lba reference tags (comma-separated list).</p>
<p>-a &lt;apptag&gt;, --app-tag=&lt;apptag&gt;</p>
<p>lba app tag</p>
<p>-A &lt;apptag,&gt;, --expected-app-tags=&lt;apptag,&gt;</p>
<p>expected lba app tags (comma-separated list)</p>
<p>-m &lt;appmask&gt;, --app-mask=&lt;appmask&gt;</p>
<p>lba tag mask</p>
<p>-M &lt;appmask,&gt;, --expected-app-masks=&lt;appmask,&gt;</p>
<p>expected lba tag masks (comma-separated list)</p>
<p>-T &lt;type&gt;, --dir-type=&lt;type&gt;</p>
<p>Optional directive type. The nvme-cli only enforces the value be in the defined range for the directive type, though the NVMe specification (1.3a) defines only one directive, 01h, for write stream identifiers.</p>
<p>-S &lt;spec&gt;, --dir-spec=&lt;spec&gt;</p>
<p>Optional field for directive specifics. When used with write streams, this value is defined to be the write stream identifier. The nvme-cli will not validate the stream requested is within the controller’s capabilities.</p>
<p>-F &lt;entry-format&gt;, --format=&lt;entry-format&gt;</p>
<p>source range entry format</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p>
<p>-t &lt;timeout&gt;, --timeout=&lt;timeout&gt;</p>
<p>Override default timeout value. In milliseconds.</p> <h2>EXAMPLES</h2>
<p>No examples yet.</p> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

---
title: "grcli(1)"
name: "grcli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grcli/"
description: "grcli – grout command line interface"
---

<p>grcli – grout command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>grcli [-h] [-s &lt;file&gt;] [-e] [-j] [-p] [-x] [-f &lt;file&gt;] [-V] [-c] [-d]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Show usage help and exit.</p>
<p><b>-s</b> <i>&lt;file&gt;</i>, <b>--socket</b> <i>&lt;file&gt;</i></p>
<p>Path to the control plane API socket.</p>
<p><b>-e</b>, <b>--err-exit</b></p>
<p>Abort on first error.</p>
<p><b>-j</b>, <b>--json</b></p>
<p>Output tables and objects in JSON format.</p>
<p><b>-p</b>, <b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-x</b>, <b>--trace-commands</b></p>
<p>Print executed commands.</p>
<p><b>-f</b> <i>&lt;file&gt;</i>, <b>--file</b> <i>&lt;file&gt;</i></p>
<p>Read commands from <i>PATH</i> instead of standard input.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit.</p>
<p><b>-c</b>, <b>--bash-complete</b></p>
<p>For use in bash completion.</p>
<p><b>-d</b>, <b>--dump-commands</b></p>
<p>Dump the command tree in JSON format.</p> <h2>ENVIRONMENT</h2>
<p><i>GROUT_SOCK_PATH</i></p>
<p>Path to the control plane API socket. If not set, defaults to <i>/run/grout.sock</i>.</p>
<p><i>GROUT_PAGER</i></p>
<p>Pager program used to display command output. Takes precedence over <i>PAGER</i>. Set to an empty string to disable paging. Default: <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p>
<p><i>PAGER</i></p>
<p>Fallback pager program if <i>GROUT_PAGER</i> is not set.</p>
<p><i>DPRC</i></p>
<p>Set the DPRC - Datapath Resource Container: This value should match the one used by DPDK during the scan of the fslmc bus. It is recommended to set this on any NXP QorIQ targets. This serves as the entry point for grcli to enable autocompletion of fslmc devices manageable by grout. While grcli can configure grout without this environment setting, autocompletion of the devargs will not be available.</p> <h2>SEE ALSO</h2>
<p><b>grcli-address</b>(1) <b>grcli-affinity</b>(1) <b>grcli-conntrack</b>(1) <b>grcli-dhcp</b>(1) <b>grcli-dnat44</b>(1) <b>grcli-events</b>(1) <b>grcli-fdb</b>(1) <b>grcli-flood</b>(1) <b>grcli-graph</b>(1) <b>grcli-interface</b>(1) <b>grcli-json</b>(1) <b>grcli-log</b>(1) <b>grcli-mac</b>(1) <b>grcli-nexthop</b>(1) <b>grcli-ping</b>(1) <b>grcli-route</b>(1) <b>grcli-router-advert</b>(1) <b>grcli-snat44</b>(1) <b>grcli-stats</b>(1) <b>grcli-trace</b>(1) <b>grcli-traceroute</b>(1) <b>grcli-tunsrc</b>(1) <b>grout</b>(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the grout project issue tracker at &lt;https://github.com/DPDK/grout/issues&gt;.</p>

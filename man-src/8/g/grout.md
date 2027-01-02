---
title: "grout(8)"
name: "grout"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grout/"
description: "grout – graph router daemon"
---

<p>grout – graph router daemon</p> <h2>DESCRIPTION</h2>
<p>Grout is a software router based on DPDK <i>rte_graph</i>.</p> <h2>SYNOPSIS</h2>
<pre><code>grout [-M ADDR:PORT] [-S] [-V] [-h] [-m PERMISSIONS] [-o USER:GROUP] [-p] [-s PATH] [-t] [-u MTU] [-v] [-x] [-- EAL ARGS...]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display usage help.</p>
<p><b>-M</b>, <b>--metrics</b> [tcp:]<i>ADDR</i>:<i>PORT</i> | unix:<i>PATH</i></p>
<p>Set the listen address and port or unix socket where openmetrics will be exported via HTTP GET in a dedicated thread. To disable, use <b>-M</b> <i>:0</i>.</p><p>Default: <i>[::]:9111</i></p> <p><b>-m</b>, <b>--socket-mode</b> <i>PERMISSIONS</i></p>
<p>Change the API socket file permissions after creating it. Only octal values are supported.</p><p>Default: <i>0660</i>.</p> <p><b>-o</b>, <b>--socket-owner</b> <i>USER</i>:<i>GROUP</i></p>
<p>Change the owner of the API socket file after creating it. Symbolic names and numeric IDs are supported.</p><p>Default: current user and current group.</p> <p><b>-p</b>, <b>--poll-mode</b></p>
<p>Disable automatic micro-sleep.</p>
<p><b>-a</b>, <b>--adaptive-irq</b></p>
<p>Make idle workers block on their RX queue interrupts instead of busy-polling, so the CPU can idle during quiet periods. An incoming packet raises the interrupt and the worker resumes polling. It requires PMD support for RX queue interrupts; without it a worker falls back to the micro-sleep ramp, unless <b>--poll-mode</b> is also given.</p>
<p><b>-S</b>, <b>--syslog</b></p>
<p>Redirect logs to syslog.</p>
<p><b>-s</b>, <b>--socket</b> <i>PATH</i></p>
<p>Path the control plane API socket.</p><p>Default: <b>GROUT_SOCK_PATH</b> from environment or <i>/run/grout.sock</i>.</p> <p><b>-t</b>, <b>--test-mode</b></p>
<p>Run in test mode (no huge pages).</p>
<p><b>-u</b>, <b>--max-mtu</b> <i>MTU</i></p>
<p>Maximum Transmission Unit.</p><p>Default: <i>1800</i>.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity. Can be specified multiple times.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit.</p>
<p><b>-x</b>, <b>--trace-packets</b></p>
<p>Print all ingress/egress packets (for debugging purposes).</p> <h2>ENVIRONMENT</h2>
<p><b>GROUT_SOCK_PATH</b></p>
<p>Path to the control plane API socket. See <b>-s</b>.</p>
<p><b>GROUT_OVERRIDE_DEFAULT_ROUTE</b></p>
<p>When set to <i>1</i>, <i>true</i>, <i>on</i>, or <i>yes</i> (case insensitive), override the existing default route in the main routing table with metric 0. This is required when running in a network namespace or a container where another default route (e.g. from Kubernetes) takes priority over grout's own default route.</p>
<p><b>GROUT_OVERRIDE_RP_FILTER</b></p>
<p>When set to <i>1</i>, <i>true</i>, <i>on</i>, or <i>yes</i> (case insensitive), set loose reverse path filtering (<i>rp_filter=2</i>) on control plane TAP interfaces. This prevents the kernel from dropping packets delivered by grout when strict reverse path filtering (<i>rp_filter=1</i>) is enabled globally. This is required when <i>net.ipv4.conf.all.rp_filter</i> is set to <i>1</i> (strict) in the network namespace where grout is running.</p> <h2>EXTRA EAL ARGUMENTS</h2>
<p>Any DPDK EAL argument can be specified after an optional <b>--</b>. This is an advanced debugging/development feature that can break things. Use with great care.</p> <h2>SEE ALSO</h2>
<p><b>grcli</b>(1)</p> <h2>AUTHORS</h2>
<p>Created and maintained by Robin Jarry.</p>

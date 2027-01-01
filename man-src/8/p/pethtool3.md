---
title: "pethtool3(8)"
name: "pethtool3"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pethtool3/"
description: "pethtool – Display or change ethernet card settings"
---

<p>pethtool – Display or change ethernet card settings</p> <h2>SYNOPSIS</h2>
<pre><code>pethtool [OPTIONS] [&lt;INTERFACE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This script mimic ethtool behavior, but is written purely in python and python module ethtool.</p> <h2>OPTIONS</h2>
<p>INTERFACE</p>
<p>Is the name of the ethernet device on which pethtool should operate.</p>
<p>-h, --help</p>
<p>Show help message and exit.</p>
<p>-c|--show-coalesce</p>
<p>Show coalesce options</p>
<p>-C|--coalesce</p>
<p>Set coalesce options</p> <pre>adaptive-rx on|off
adaptive-tx on|off
rx-usecs N
rx-frames N
rx-usecs-irq N
rx-frames-irq N
tx-usecs N
tx-frames N
tx-usecs-irq N
tx-frames-irq N
stats-block-usecs N
pkt-rate-low N
rx-usecs-low N
rx-frames-low N
tx-usecs-low N
tx-frames-low N
pkt-rate-high N
rx-usecs-high N
rx-frames-high N
tx-usecs-high N
tx-frames-high N
sample-interval N</pre> <p>-i|--driver</p>
<p>Show driver information</p>
<p>-k|--show-offload</p>
<p>Get protocol offload information</p>
<p>-K|--offload</p> <p>Set protocol offload</p>
<p>[ tso on|off ]</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ethtool/">ethtool</a>(8)</p> <h2>AUTHORS</h2>
<p>Arnaldo Carvalho de Melo &lt;acme@redhat.com&gt;</p>
<p>Man page written by Miroslav Suchý &lt;msuchy@redhat.com&gt;</p>

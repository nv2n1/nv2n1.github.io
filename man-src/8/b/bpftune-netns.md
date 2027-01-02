---
title: "bpftune-netns(8)"
name: "bpftune-netns"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftune-netns/"
description: "BPFTUNE-NETNS – bpftune plugin for network namespace awareness"
---

<p>BPFTUNE-NETNS - bpftune plugin for network namespace awareness</p> <h2>DESCRIPTION</h2> <p>bpftune needs to be namespace-aware; when it receives events, they are tied to a specific netns cookie, and if we see an event in that netns we want to be able to auto-tune within it and not in the global network namespace.</p><p>On startup, the netns tuner iterates over the various sources of netns info to collate a list of network namespaces, and supplements this by watching for addition of network namespaces via BPF. Using this info, we can then maintain tuner state on a per-namespace basis.</p>
<p>Per-namespace support requires netns cookie support; running &quot;bpftune -S&quot; shows if this is present.</p>
<h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b>bpftune</b>(8),</p>

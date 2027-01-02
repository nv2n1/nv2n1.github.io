---
title: "bpftune-ip-frag(8)"
name: "bpftune-ip-frag"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftune-ip-frag/"
description: "BPFTUNE-IP-FRAG – IP fragmentation bpftune plugin for managing fragment reassembly memory limits"
---

<p>BPFTUNE-IP-FRAG - IP fragmentation bpftune plugin for managing fragment reassembly memory limits</p> <h2>DESCRIPTION</h2> <p>For IPv[46] fragmentation reassembly, memory is capped at</p>
<p>net.ipv[46].ip[6]frag_high_thresh</p><p>Fragmentation reassembly can fail if this value is set too low; monitor for fragmentation reassembly and bump value if needed.</p>
<p>Avoid bumping it if assembly failures are correlated with increases in frag_high_thresh; this suggests that increasing available memory does not help. While correlation is high, tune down the frag_high_thresh value.</p>
<p>Tunables:</p> <ul> <li>net.ipv4.ipfrag_high_thresh: number of bytes devoted to IPv4 fragmentation reassembly; default 4MB</li> <li>net.ipv6.ip6frag_high_thresh: number of bytes devoted to IPv6 fragmentation reassembly; default 4MB</li>
</ul>
<h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b>bpftune</b>(8),</p>

---
title: "bpftune-udp-buffer(8)"
name: "bpftune-udp-buffer"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftune-udp-buffer/"
description: "BPFTUNE-UDP-BUFFER – UDP buffer bpftune plugin for managing UDP buffer sizes, memory limits"
---

<p>BPFTUNE-UDP-BUFFER - UDP buffer bpftune plugin for managing UDP buffer sizes, memory limits</p> <h2>DESCRIPTION</h2> <p>For UDP - like TCP - a triple of min, pressure, max represents UDP memory limits and is specified in</p>
<p>net.ipv4.udp_mem</p><p>If receive fails with -ENOBUFS this indicates memory limits are being reached; we adaptively increase pressure and max to ensure that memory exhaustion does not occur (as long as we do not approach real memory exhaustion). As memory exhaustion is approached and we can no longer increase overall memory limits, reduce net.core.rmem* values to limit socket memory overheads.</p>
<p>For UDP receive buffer memory, bump net.core.rmem_max if a socket experiences receive buffer drops within range of the rmem_max_value. Similarly bump rmem_default if sockets are within range of it and do not have a locked (via setsockopt) value.</p>
<p>Tunables:</p> <ul> <li>net.ipv4.udp_mem: min, pressure, max UDP memory</li> <li>net.core.rmem_max: max rcvbuf size specifiable via setsockopt()</li> <li>net.core.rmem_default: default rcvbuf size where none was set</li>
</ul>
<h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b>bpftune</b>(8),</p>

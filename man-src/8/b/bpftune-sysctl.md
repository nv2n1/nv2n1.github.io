---
title: "bpftune-sysctl(8)"
name: "bpftune-sysctl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftune-sysctl/"
description: "BPFTUNE-SYSCTL – sysctl bpftune plugin for monitoring sysctl settings"
---

<p>BPFTUNE-SYSCTL - sysctl bpftune plugin for monitoring sysctl settings</p> <h2>DESCRIPTION</h2> <p>The sysctl tuner watches for administrator-driven sysctl settings, and disables tuners that could collide with them.</p><p>Each tuner declares which sysctls it operates on, and if we see a sysctl setting that collides with one of our managed sysctls, the associated tuner is disabled. bpftune must be restarted to re-enable it.</p>
<p>Intent is to get out of the way of the active administrator.</p>
<h2>SEE ALSO</h2> <p><b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b>bpftune</b>(8),</p>

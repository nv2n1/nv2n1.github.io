---
title: "cpg_overview(3)"
name: "cpg_overview"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpg_overview/"
description: "cpg_overview – CPG library overview"
---

<p>cpg_overview – CPG library overview</p> <h2>OVERVIEW</h2>
<p>The CPG library is delivered with the corosync project. This library is used to create distributed applications that operate properly during cluster partitions, merges, and faults.</p>
<p>The library provides a mechanism to:</p>
<p>* handle abstraction for multiple instances of a CPG library in one application</p>
<p>* join one or more groups</p>
<p>* leave one or more groups</p>
<p>* Deliver messages to members of that group</p>
<p>* Deliver configuration changes</p>
<p>* Iterate members of groups</p> <h2>SECURITY</h2>
<p>If encryption is enabled in corosync.conf, the CPG library will encrypt and authenticate message contents. Applications must run as the ais user to be validated by corosync on IPC connection, otherwise they will be unable to access the corosync services.</p>
 <h2>SEE ALSO</h2>
<p><b>cpg_overview</b>(3), <b><a href="/docs/linux/man/3-cpg_initialize/">cpg_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_finalize/">cpg_finalize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_fd_get/">cpg_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_dispatch/">cpg_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-cpg_join/">cpg_join</a></b>(3), <b><a href="/docs/linux/man/3-cpg_leave/">cpg_leave</a></b>(3), <b><a href="/docs/linux/man/3-cpg_mcast_joined/">cpg_mcast_joined</a></b>(3), <b><a href="/docs/linux/man/3-cpg_model_initialize/">cpg_model_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_membership_get/">cpg_membership_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_zcb_alloc/">cpg_zcb_alloc</a></b>(3), <b><a href="/docs/linux/man/3-cpg_zcb_free/">cpg_zcb_free</a></b>(3), <b><a href="/docs/linux/man/3-cpg_zcb_mcast_joined/">cpg_zcb_mcast_joined</a></b>(3), <b><a href="/docs/linux/man/3-cpg_context_get/">cpg_context_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_context_set/">cpg_context_set</a></b>(3), <b><a href="/docs/linux/man/3-cpg_local_get/">cpg_local_get</a></b>(3), <b><a href="/docs/linux/man/3-cpg_iteration_initialize/">cpg_iteration_initialize</a></b>(3), <b><a href="/docs/linux/man/3-cpg_iteration_next/">cpg_iteration_next</a></b>(3), <b><a href="/docs/linux/man/3-cpg_iteration_finalize/">cpg_iteration_finalize</a></b>(3)</p>

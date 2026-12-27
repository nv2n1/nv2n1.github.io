---
title: "capng_stage_additional_groups(3)"
name: "capng_stage_additional_groups"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_stage_additional_groups/"
description: "capng_stage_additional_groups – stage additional gids for capng_change_id"
---

<p>capng_stage_additional_groups – stage additional gids for capng_change_id</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_stage_additional_groups(const gid_t *gids, size_t count);</code></pre><h2>DESCRIPTION</h2>
<p>This function stages an additional gid list for the next <b>capng_change_id</b>(3) call that uses <b>CAPNG_APPLY_STAGED_GROUPS</b>. The gids are copied into libcap-ng internal state. Once <b>capng_change_id</b> returns, libcap-ng clears the staged gids whether they were applied, ignored because the flag was not set, or discarded because the call failed. If staged gids remain unused, libcap-ng also clears them when the thread-local state is deinitialized.</p>
<p>Passing a <i>count</i> of 0 clears any currently staged gids.</p>
<p>Normally, you should stick to using the supplemantal groups that are associated with the uid's account that is being changed to. This is provided to simulate the gid model that systemd uses. This interface is available in libcap-ng 0.9.3 and later.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and -1 on failure. A non-zero <i>count</i> with a NULL <i>gids</i> pointer fails with <b>errno</b> set to <b>EINVAL</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_change_id</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>

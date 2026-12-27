---
title: "ibv_is_fork_initialized(3)"
name: "ibv_is_fork_initialized"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_is_fork_initialized/"
description: "ibv_is_fork_initialized – check if fork support (ibv_fork_init) is enabled"
---

<p>ibv_is_fork_initialized – check if fork support (ibv_fork_init) is enabled</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
<b>enum</b> ibv_fork_status {
    IBV_FORK_DISABLED,
    IBV_FORK_ENABLED,
    IBV_FORK_UNNEEDED,
};
<b>enum</b> ibv_fork_status ibv_is_fork_initialized(void);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_is_fork_initialized()</b> checks whether libibverbs <b>fork()</b> support was enabled through the <b>ibv_fork_init()</b> verb.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_is_fork_initialized()</b> returns IBV_FORK_DISABLED if fork support is disabled, or IBV_FORK_ENABLED if enabled. IBV_FORK_UNNEEDED return value indicates that the kernel copies DMA pages on fork, hence a call to <b>ibv_fork_init()</b> is unneeded.</p> <h2>NOTES</h2>
<p>The IBV_FORK_UNNEEDED return value takes precedence over IBV_FORK_DISABLED and IBV_FORK_ENABLED. If the kernel supports copy-on-fork for DMA pages then IBV_FORK_UNNEEDED will be returned regardless of whether <b>ibv_fork_init()</b> was called or not.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-ibv_fork_init/">ibv_fork_init</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Gal Pressman <a href="mailto:galpress@amazon.com">galpress@amazon.com</a></p>

---

title: "ibv_inc_rkey(3)"
name: "ibv_inc_rkey"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_inc_rkey/"
description: "ibv_inc_rkey – creates a new rkey from the given one"
---

<p>ibv_inc_rkey – creates a new rkey from the given one</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
uint32_t ibv_inc_rkey(uint32_t rkey);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_inc_rkey()</b> Increases the 8 LSB of <i>rkey</i> and returns the new value.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_inc_rkey()</b> returns the new rkey.</p> <h2>NOTES</h2>
<p>The verb generates a new rkey that is different from the previous one on its tag part but has the same index (bits 0xffffff00). A use case for this verb can be to create a new rkey from a Memory window’s rkey when binding it to a Memory region.</p> <h2>AUTHORS</h2>
<p>Majd Dibbiny <a href="mailto:majd@mellanox.com">majd@mellanox.com</a>, Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>

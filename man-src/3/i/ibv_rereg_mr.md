---

title: "ibv_rereg_mr(3)"
name: "ibv_rereg_mr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_rereg_mr/"
description: "ibv_rereg_mr – re-register a memory region (MR)"
---

<p>ibv_rereg_mr – re-register a memory region (MR)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_rereg_mr(<b>struct</b> ibv_mr *mr,
                 int flags,
                 <b>struct</b> ibv_pd *pd,
                 void *addr,
                 size_t length,
                 int access);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_rereg_mr()</b> Modifies the attributes of an existing memory region (MR) <i>mr</i>. Conceptually, this call performs the functions deregister memory region followed by register memory region. Where possible, resources are reused instead of deallocated and reallocated.</p>
<p><i>flags</i> is a bit-mask used to indicate which of the following properties of the memory region are being modified. Flags should be a combination (bit field) of:</p>
<dl> 
<dt><b>IBV_REREG_MR_CHANGE_TRANSLATION </b></dt> 
<dd>Change translation (location and length)</dd> 
<dt><b>IBV_REREG_MR_CHANGE_PD </b></dt> 
<dd>Change protection domain</dd> 
<dt><b>IBV_REREG_MR_CHANGE_ACCESS </b></dt> 
<dd>Change access flags</dd>
</dl>
<p>When <b>IBV_REREG_MR_CHANGE_PD</b> is used, <i>pd</i> represents the new PD this MR should be registered to.</p>
<p>When <b>IBV_REREG_MR_CHANGE_TRANSLATION</b> is used, <i>addr</i>. represents the virtual address (user-space pointer) of the new MR, while <i>length</i> represents its length.</p>
<p>The access and other flags are represented in the field <i>access</i>. This field describes the desired memory protection attributes; it is either 0 or the bitwise OR of one or more of ibv_access_flags.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_rereg_mr()</b> returns 0 on success, otherwise an error has occurred, <i>enum ibv_rereg_mr_err_code</i> represents the error as of below.</p>
<p>IBV_REREG_MR_ERR_INPUT - Old MR is valid, an input error was detected by libibverbs.</p>
<p>IBV_REREG_MR_ERR_DONT_FORK_NEW - Old MR is valid, failed via don’t fork on new address range.</p>
<p>IBV_REREG_MR_ERR_DO_FORK_OLD - New MR is valid, failed via do fork on old address range.</p>
<p>IBV_REREG_MR_ERR_CMD - MR shouldn’t be used, command error.</p>
<p>IBV_REREG_MR_ERR_CMD_AND_DO_FORK_NEW - MR shouldn’t be used, command error, invalid fork state on new address range.</p> <h2>NOTES</h2>
<p>Even on a failure, the user still needs to call ibv_dereg_mr on this MR.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a></b>(3), <b><a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a></b>(3)</p> <h2>AUTHORS</h2>
<p>Matan Barak <a href="mailto:matanb@mellanox.com">matanb@mellanox.com</a>, Yishai Hadas <a href="mailto:yishaih@mellanox.com">yishaih@mellanox.com</a></p>

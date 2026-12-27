---
title: "io_uring_register_bpf_filter_task(3)"
name: "io_uring_register_bpf_filter_task"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_bpf_filter_task/"
description: "io_uring_register_bpf_filter, io_uring_register_bpf_filter_task – register classic BPF filters for io_uring operations"
---

<p>io_uring_register_bpf_filter, io_uring_register_bpf_filter_task – register classic BPF filters for io_uring operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
#include &lt;liburing/io_uring/bpf_filter.h&gt;
#include &lt;linux/filter.h&gt;
int io_uring_register_bpf_filter(struct io_uring *ring,
                                 struct io_uring_bpf *bpf);
int io_uring_register_bpf_filter_task(struct io_uring_bpf *bpf);</code></pre><h2>DESCRIPTION</h2>
<p>These functions register classic BPF (cBPF) filters to restrict io_uring operations. Filters can be used to implement security policies by allowing or denying specific operations based on their parameters.</p>
<p><b>io_uring_register_bpf_filter</b>(3) registers a filter on a specific <i>ring</i>. The filter only applies to operations submitted through that ring.</p>
<p><b>io_uring_register_bpf_filter_task</b>(3) registers a filter on the calling task. The filter applies to all io_uring rings created by the task after the filter is registered, and is inherited by child processes created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2). Rings that were created before the filter was registered are not affected. Task-level filters cannot be removed and child processes cannot loosen restrictions set by their parent.</p>
<p>The <i>bpf</i> argument is a pointer to a <b>struct io_uring_bpf</b> with <i>cmd_type</i> set to <b>IO_URING_BPF_CMD_FILTER</b>. The embedded <b>struct io_uring_bpf_filter</b> describes the filter to register:</p>

<pre>struct io_uring_bpf_filter {
    __u32   opcode;      /* io_uring opcode to filter */
    __u32   flags;       /* IO_URING_BPF_FILTER_* */
    __u32   filter_len;  /* number of BPF instructions */
    __u8    pdu_size;    /* expected pdu size for opcode */
    __u8    resv[3];
    __u64   filter_ptr;  /* pointer to BPF filter */
    __u64   resv2[5];
};
</pre><p><i>opcode</i> specifies which io_uring operation the filter applies to (e.g., <b>IORING_OP_SOCKET</b>, <b>IORING_OP_NOP</b>, <b>IORING_OP_READ</b>).</p>
<p><i>filter_ptr</i> points to an array of <i>filter_len</i> BPF instructions (<b>struct sock_filter</b>). The filter is executed for each matching operation and must return non-zero to allow the operation or zero to deny it (resulting in <b>-EACCES</b> being returned to the application).</p>
<p><i>pdu_size</i> specifies the expected size in bytes of the operation-specific payload data for the given opcode (e.g., the socket or open structs inside <b>struct io_uring_bpf_ctx</b>). For opcodes that have no extra payload, this should be zero. For <b>IORING_OP_SOCKET</b> this would be 12 (three 4-byte members), and for <b>IORING_OP_OPENAT</b> and <b>IORING_OP_OPENAT2</b> this would be 24 (three 8-byte members).</p>
<p>If the application's <i>pdu_size</i> matches the kernel's expected size for the opcode, registration succeeds. If the sizes differ, the behavior depends on whether <b>IO_URING_BPF_FILTER_SZ_STRICT</b> is set in <i>flags</i>:</p> <ul> <li>If <b>IO_URING_BPF_FILTER_SZ_STRICT</b> is set, registration fails with <b>-EMSGSIZE</b> if the sizes differ.</li> <li>If <b>IO_URING_BPF_FILTER_SZ_STRICT</b> is not set, registration is allowed if the application's <i>pdu_size</i> is smaller than the kernel's. This permits older applications that were compiled against a smaller payload to still load filters, as the kernel can safely evaluate the filter on the subset of data the application expects.</li> <li>Regardless of <b>IO_URING_BPF_FILTER_SZ_STRICT</b>, registration always fails with <b>-EMSGSIZE</b> if the application's <i>pdu_size</i> is larger than the kernel's, since the kernel cannot provide data that it does not support.</li>
</ul> <p>On an <b>-EMSGSIZE</b> failure, the kernel writes back the kernel's expected <i>pdu_size</i> into the <b>struct io_uring_bpf_filter</b> passed by the application. This allows the application to discover the kernel's expected payload size and adjust or retry accordingly.</p>
<p><i>flags</i> can be zero or a bitwise OR of the following:</p>
<dl> 
<dt><b>IO_URING_BPF_FILTER_DENY_REST</b></dt> 
<dd>When set, any opcode that does not have a filter registered will be denied. This allows creating an allowlist of permitted operations.</dd> 
<dt><b>IO_URING_BPF_FILTER_SZ_STRICT</b></dt> 
<dd>When set, registration of a filter will fail with <b>-EMSGSIZE</b> if the application's <i>pdu_size</i> does not exactly match the kernel's expected payload size for the opcode. Without this flag, the kernel permits filters where the application's <i>pdu_size</i> is smaller than or equal to the kernel's.</dd>
</dl> <h3>Filter Context</h3>
<p>The BPF filter receives a context structure that can be inspected using <b>BPF_LD</b> instructions with absolute addressing. The context layout is:</p>

<pre>struct io_uring_bpf_ctx {
    __u64   user_data;     /* offset 0: user_data from SQE */
    __u8    opcode;        /* offset 8: io_uring opcode */
    __u8    sqe_flags;     /* offset 9: SQE flags */
    __u8    pdu_size;      /* offset 10: aux data size for filter */
    __u8    pad[5];        /* offset 11-15: padding */
    union {
        struct {
            __u32   family;    /* offset 16: socket family */
            __u32   type;      /* offset 20: socket type */
            __u32   protocol;  /* offset 24: socket protocol */
        } socket;
        struct {
            __u64   flags;     /* offset 16: open flags */
            __u64   mode;      /* offset 24: file mode */
            __u64   resolve;   /* offset 32: resolve flags */
        } open;
    };
};
</pre><p>The <i>pdu_size</i> field indicates the size in bytes of the operation-specific data passed in the union. A filter can check this value to verify it is receiving the expected payload. This is useful for forward compatibility: if a future kernel adds new members to an operation's context, the filter can inspect <i>pdu_size</i> to determine whether those fields are present.</p>
<p>For <b>IORING_OP_SOCKET</b> operations, the socket family, type, and protocol fields are populated and can be used to filter based on socket parameters. <i>pdu_size</i> is set to 12 (three 4-byte members).</p>
<p>For <b>IORING_OP_OPENAT</b> and <b>IORING_OP_OPENAT2</b> operations, the open flags, mode, and resolve fields are populated. The flags field contains the open flags (e.g., <b>O_RDONLY</b>, <b>O_CREAT</b>). The resolve field is only meaningful for <b>IORING_OP_OPENAT2</b> and contains resolve flags (e.g., <b>RESOLVE_IN_ROOT</b>). <i>pdu_size</i> is set to 24 (three 8-byte members).</p> <h3>Filter Stacking</h3>
<p>Multiple filters can be registered for the same opcode. When multiple filters exist, they are evaluated in order and all must return non-zero for the operation to be allowed. For task-level filters, the child's filters are evaluated before the parent's filters.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0. On failure, they return a negative error code.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>Invalid filter, opcode, or flags specified.</dd> 
<dt><b>-EMSGSIZE</b></dt> 
<dd>The application's <i>pdu_size</i> does not match the kernel's expected payload size for the opcode. This occurs when <b>IO_URING_BPF_FILTER_SZ_STRICT</b> is set and the sizes differ, or when the application's <i>pdu_size</i> is larger than the kernel's regardless of flags.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to register the filter.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>The filter pointer is invalid.</dd> 
<dt><b>-EACCES</b></dt> 
<dd>The caller does not have the <b>CAP_SYS_ADMIN</b> capability and the <b>no_new_privs</b> attribute is not set on the calling task. See <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) with <b>PR_SET_NO_NEW_PRIVS</b>.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Deny all NOP operations</h3><pre>#include &lt;sys/prctl.h&gt;
#include &lt;linux/filter.h&gt;
#include &lt;liburing.h&gt;
#include &lt;liburing/io_uring/bpf_filter.h&gt;
struct sock_filter deny_filter[] = {
    BPF_STMT(BPF_RET | BPF_K, 0),  /* return 0 (deny) */
};
struct io_uring_bpf bpf = {
    .cmd_type = IO_URING_BPF_CMD_FILTER,
    .filter = {
        .opcode = IORING_OP_NOP,
        .filter_len = 1,
        .filter_ptr = (unsigned long) deny_filter,
    },
};
/* Must set no_new_privs before registering task filters */
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
/* Register on a specific ring */
io_uring_register_bpf_filter(&amp;ring, &amp;bpf);
/* Or register on the task */
io_uring_register_bpf_filter_task(&amp;bpf);
</pre><h3>Allow only AF_INET sockets</h3><pre>#include &lt;sys/prctl.h&gt;
#include &lt;linux/filter.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;liburing.h&gt;
#include &lt;liburing/io_uring/bpf_filter.h&gt;
#define CTX_OFF_SOCKET_FAMILY  16
struct sock_filter inet_only_filter[] = {
    /* Load socket family from context */
    BPF_STMT(BPF_LD | BPF_W | BPF_ABS, CTX_OFF_SOCKET_FAMILY),
    /* If family == AF_INET, jump to allow */
    BPF_JUMP(BPF_JMP | BPF_JEQ | BPF_K, AF_INET, 0, 1),
    /* Allow: return 1 */
    BPF_STMT(BPF_RET | BPF_K, 1),
    /* Deny: return 0 */
    BPF_STMT(BPF_RET | BPF_K, 0),
};
struct io_uring_bpf bpf = {
    .cmd_type = IO_URING_BPF_CMD_FILTER,
    .filter = {
        .opcode = IORING_OP_SOCKET,
        .filter_len = 4,
        .filter_ptr = (unsigned long) inet_only_filter,
        .pdu_size = 12,  /* 3x __u32: family, type, protocol */
    },
};
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
io_uring_register_bpf_filter_task(&amp;bpf);
</pre><h3>Allow only NOP, deny everything else</h3><pre>struct sock_filter allow_filter[] = {
    BPF_STMT(BPF_RET | BPF_K, 1),  /* return 1 (allow) */
};
struct io_uring_bpf bpf = {
    .cmd_type = IO_URING_BPF_CMD_FILTER,
    .filter = {
        .opcode = IORING_OP_NOP,
        .flags = IO_URING_BPF_FILTER_DENY_REST,
        .filter_len = 1,
        .filter_ptr = (unsigned long) allow_filter,
    },
};
prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
io_uring_register_bpf_filter_task(&amp;bpf);
</pre><h3>Discover kernel pdu_size for an opcode</h3>
<p>This example demonstrates how to use the <b>-EMSGSIZE</b> write-back to discover the kernel's expected payload size.</p>

<pre>struct sock_filter allow[] = {
    BPF_STMT(BPF_RET | BPF_K, 1),
};
struct io_uring_bpf bpf = {
    .cmd_type = IO_URING_BPF_CMD_FILTER,
    .filter = {
        .opcode = IORING_OP_SOCKET,
        .flags = IO_URING_BPF_FILTER_SZ_STRICT,
        .filter_len = 1,
        .filter_ptr = (unsigned long) allow,
        .pdu_size = 0,  /* intentionally wrong */
    },
};
int ret;
ret = io_uring_register_bpf_filter(&amp;ring, &amp;bpf);
if (ret == -EMSGSIZE) {
    /* kernel wrote back expected size */
    printf(&quot;kernel pdu_size for SOCKET: %u\n&quot;,
           bpf.filter.pdu_size);
    /* retry with correct size */
    ret = io_uring_register_bpf_filter(&amp;ring, &amp;bpf);
}
</pre><h2>NOTES</h2> <h3>Privilege Requirements</h3>
<p>Similar to <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2), registering BPF filters requires either the <b>CAP_SYS_ADMIN</b> capability or the <b>no_new_privs</b> attribute to be set on the calling task. This prevents an unprivileged process from installing a filter and then executing a setuid binary, which would run with elevated privileges but under the attacker-controlled filter.</p>
<p>To set the <b>no_new_privs</b> attribute, call:</p>

<pre>prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0);
</pre><p>Once set, <b>no_new_privs</b> cannot be unset and is inherited by child processes across <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h3>Inheritance</h3>
<p>Task-level filters registered with <b>io_uring_register_bpf_filter_task</b>(3) are inherited by child processes. This allows a parent process to establish security restrictions that apply to all descendants. Children can add additional restrictions but cannot remove or weaken filters set by their ancestors.</p>
<p>Ring-level filters registered with <b>io_uring_register_bpf_filter</b>(3) only apply to that specific ring and are not inherited.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b><a href="/docs/linux/man/2-io_uring_setup/">io_uring_setup</a></b>(2), <b><a href="/docs/linux/man/2-bpf/">bpf</a></b>(2), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)</p>

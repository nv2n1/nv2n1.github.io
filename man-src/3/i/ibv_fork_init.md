---

title: "ibv_fork_init(3)"
name: "ibv_fork_init"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibv_fork_init/"
description: "ibv_fork_init – initialize libibverbs to support fork()"
---

<p>ibv_fork_init – initialize libibverbs to support fork()</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/verbs.h&gt;</b>
int ibv_fork_init(void);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ibv_fork_init()</b> initializes libibverbs’s data structures to handle <b>fork()</b> function calls correctly and avoid data corruption, whether <b>fork()</b> is called explicitly or implicitly (such as in <b>system()</b>).</p>
<p>It is not necessary to use this function if all parent process threads are always blocked until all child processes end or change address spaces via an <b>exec()</b> operation.</p> <h2>RETURN VALUE</h2>
<p><b>ibv_fork_init()</b> returns 0 on success, or the value of errno on failure (which indicates the failure reason). An error value of EINVAL indicates that there had been RDMA memory registration already and it is therefore not safe anymore to fork.</p> <h2>NOTES</h2>
<p><b>ibv_fork_init()</b> works on Linux kernels supporting the <b>MADV_DONTFORK</b> flag for <b>madvise()</b> (2.6.17 and higher).</p>
<p>Setting the environment variable <b>RDMAV_FORK_SAFE</b> or <b>IBV_FORK_SAFE</b> has the same effect as calling <b>ibv_fork_init()</b>.</p>
<p>Setting the environment variable <b>RDMAV_HUGEPAGES_SAFE</b> tells the library to check the underlying page size used by the kernel for memory regions. This is required if an application uses huge pages either directly or indirectly via a library such as libhugetlbfs.</p>
<p>Calling <b>ibv_fork_init()</b> will reduce performance due to an extra system call for every memory registration, and the additional memory allocated to track memory regions. The precise performance impact depends on the workload and usually will not be significant.</p>
<p>Setting <b>RDMAV_HUGEPAGES_SAFE</b> adds further overhead to all memory registrations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-ibv_get_device_list/">ibv_get_device_list</a></b>(3), <b><a href="/docs/linux/man/3-system/">system</a></b>(3), <b><a href="/docs/linux/man/2-wait/">wait</a></b>(2)</p> <h2>AUTHOR</h2>
<p>Dotan Barak <a href="mailto:dotanba@gmail.com">dotanba@gmail.com</a></p>

---

title: "spu_run(2)"
name: "spu_run"
section: "2"
letter: "s"
url: "/docs/linux/man/2-spu_run/"
description: "spu_run – execute an SPU context"
---

<p>spu_run – execute an SPU context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/spu.h&gt;          /* Definition of SPU_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_spu_run, int fd, uint32_t *npc, uint32_t *event);</code></pre><p>Note: glibc provides no wrapper for spu_run(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>spu_run</b>() system call is used on PowerPC machines that implement the Cell Broadband Engine Architecture in order to access Synergistic Processor Units (SPUs). The <i>fd</i> argument is a file descriptor returned by <b><a href="/docs/linux/man/2-spu_create/">spu_create</a></b>(2) that refers to a specific SPU context. When the context gets scheduled to a physical SPU, it starts execution at the instruction pointer passed in <i>npc</i>.</p>
<p>Execution of SPU code happens synchronously, meaning that <b>spu_run</b>() blocks while the SPU is still running. If there is a need to execute SPU code in parallel with other code on either the main CPU or other SPUs, a new thread of execution must be created first (e.g., using <b><a href="/docs/linux/man/3-pthread_create/">pthread_create</a></b>(3)).</p>
<p>When <b>spu_run</b>() returns, the current value of the SPU program counter is written to <i>npc</i>, so successive calls to <b>spu_run</b>() can use the same <i>npc</i> pointer.</p>
<p>The <i>event</i> argument provides a buffer for an extended status code. If the SPU context was created with the <b>SPU_CREATE_EVENTS_ENABLED</b> flag, then this buffer is populated by the Linux kernel before <b>spu_run</b>() returns.</p>
<p>The status code may be one (or more) of the following constants:</p>
<dl> 
<dt><b>SPE_EVENT_DMA_ALIGNMENT</b></dt> 
<dd>A DMA alignment error occurred.</dd> 
<dt><b>SPE_EVENT_INVALID_DMA</b></dt> 
<dd>An invalid MFC DMA command was attempted.</dd> 
<dt><b>SPE_EVENT_SPE_DATA_STORAGE</b></dt> 
<dd>A DMA storage error occurred.</dd> 
<dt><b>SPE_EVENT_SPE_ERROR</b></dt> 
<dd>An illegal instruction was executed.</dd>
</dl>
<p>NULL is a valid value for the <i>event</i> argument. In this case, the events will not be reported to the calling process.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>spu_run</b>() returns the value of the <i>spu_status</i> register. On failure, it returns -1 and sets <i>errno</i> is set to indicate the error.</p>
<p>The <i>spu_status</i> register value is a bit mask of status codes and optionally a 14-bit code returned from the <b>stop-and-signal</b> instruction on the SPU. The bit masks for the status codes are:</p>
<dl> 
<dt><b>0x02</b></dt> 
<dd>SPU was stopped by a <b>stop-and-signal</b> instruction.</dd> 
<dt><b>0x04</b></dt> 
<dd>SPU was stopped by a <b>halt</b> instruction.</dd> 
<dt><b>0x08</b></dt> 
<dd>SPU is waiting for a channel.</dd> 
<dt><b>0x10</b></dt> 
<dd>SPU is in single-step mode.</dd> 
<dt><b>0x20</b></dt> 
<dd>SPU has tried to execute an invalid instruction.</dd> 
<dt><b>0x40</b></dt> 
<dd>SPU has tried to access an invalid channel.</dd> 
<dt><b>0x3fff0000</b></dt> 
<dd>The bits masked with this value contain the code returned from a <b>stop-and-signal</b> instruction. These bits are valid only if the 0x02 bit is set.</dd>
</dl>
<p>If <b>spu_run</b>() has not returned an error, one or more bits among the lower eight ones are always set.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>npc</i> is not a valid pointer, or <i>event</i> is non-NULL and an invalid pointer.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal occurred while <b>spu_run</b>() was in progress; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). The <i>npc</i> value has been updated to the new program counter value if necessary.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is not a valid file descriptor returned from <b><a href="/docs/linux/man/2-spu_create/">spu_create</a></b>(2).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was not enough memory available to handle a page fault resulting from a Memory Flow Controller (MFC) direct memory access.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The functionality is not provided by the current system, because either the hardware does not provide SPUs or the spufs module is not loaded.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on PowerPC.</p> <h2>HISTORY</h2>
<p>Linux 2.6.16.</p> <h2>NOTES</h2>
<p><b>spu_run</b>() is meant to be used from libraries that implement a more abstract interface to SPUs, not to be used from regular applications. See <a href="http://www.bsc.es/projects/deepcomputing/linuxoncell/">http://www.bsc.es/projects/deepcomputing/linuxoncell/</a> for the recommended libraries.</p> <h2>EXAMPLES</h2>
<p>The following is an example of running a simple, one-instruction SPU program with the <b>spu_run</b>() system call.</p>

<pre>#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
int main(void)
{
    int       context, fd, spu_status;
    uint32_t  instruction, npc;
    context = syscall(SYS_spu_create, &quot;/spu/example-context&quot;, 0, 0755);
    if (context == -1)
        err(EXIT_FAILURE, &quot;spu_create&quot;);
    /*
     * Write a 'stop 0x1234' instruction to the SPU's
     * local store memory.
     */
    instruction = 0x00001234;
    fd = open(&quot;/spu/example-context/mem&quot;, O_RDWR);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;open&quot;);
    write(fd, &amp;instruction, sizeof(instruction));
    /*
     * set npc to the starting instruction address of the
     * SPU program.  Since we wrote the instruction at the
     * start of the mem file, the entry point will be 0x0.
     */
    npc = 0;
    spu_status = syscall(SYS_spu_run, context, &amp;npc, NULL);
    if (spu_status == -1)
        err(EXIT_FAILURE, &quot;open&quot;);
    /*
     * We should see a status code of 0x12340002:
     *   0x00000002 (spu was stopped due to stop-and-signal)
     * | 0x12340000 (the stop-and-signal code)
     */
    printf(&quot;SPU Status: %#08x\n&quot;, spu_status);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-spu_create/">spu_create</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-spufs/">spufs</a></b>(7)</p>

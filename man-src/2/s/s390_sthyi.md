---

title: "s390_sthyi(2)"
name: "s390_sthyi"
section: "2"
letter: "s"
url: "/docs/linux/man/2-s390_sthyi/"
description: "s390_sthyi – emulate STHYI instruction"
---

<p>s390_sthyi – emulate STHYI instruction</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/sthyi.h&gt;        /* Definition of STHYI_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_s390_sthyi, unsigned long function_code,
            void *resp_buffer, uint64_t *return_code,
            unsigned long flags);</code></pre><p>Note: glibc provides no wrapper for s390_sthyi(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>s390_sthyi</b>() system call emulates the STHYI (Store Hypervisor Information) instruction. It provides hardware resource information for the machine and its virtualization levels. This includes CPU type and capacity, as well as the machine model and other metrics.</p>
<p>The <i>function_code</i> argument indicates which function to perform. The following code(s) are supported:</p>
<dl> 
<dt><b>STHYI_FC_CP_IFL_CAP</b></dt> 
<dd>Return CP (Central Processor) and IFL (Integrated Facility for Linux) capacity information.</dd>
</dl>
<p>The <i>resp_buffer</i> argument specifies the address of a response buffer. When the <i>function_code</i> is <b>STHYI_FC_CP_IFL_CAP</b>, the buffer must be one page (4K) in size. If the system call returns 0, the response buffer will be filled with CPU capacity information. Otherwise, the response buffer's content is unchanged.</p>
<p>The <i>return_code</i> argument stores the return code of the STHYI instruction, using one of the following values:</p>
<dl> 
<dt>0</dt> 
<dd>Success.</dd> 
<dt>4</dt> 
<dd>Unsupported function code.</dd>
</dl>
<p>For further details about <i>return_code</i>, <i>function_code</i>, and <i>resp_buffer</i>, see the reference given in NOTES.</p>
<p>The <i>flags</i> argument is provided to allow for future extensions and currently must be set to 0.</p> <h2>RETURN VALUE</h2>
<p>On success (that is: emulation succeeded), the return value of <b>s390_sthyi</b>() matches the condition code of the STHYI instructions, which is a value in the range [0..3]. A return value of 0 indicates that CPU capacity information is stored in <i>*resp_buffer</i>. A return value of 3 indicates &quot;unsupported function code&quot; and the content of <i>*resp_buffer</i> is unchanged. The return values 1 and 2 are reserved.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The value specified in <i>resp_buffer</i> or <i>return_code</i> is not a valid address.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified in <i>flags</i> is nonzero.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Allocating memory for handling the CPU capacity information failed.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The value specified in <i>function_code</i> is not valid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on s390.</p> <h2>HISTORY</h2>
<p>Linux 4.15.</p> <h2>NOTES</h2>
<p>For details of the STHYI instruction, see <a href="https://www.ibm.com/support/knowledgecenter/SSB27U_6.3.0/com.ibm.zvm.v630.hcpb4/hcpb4sth.htm">the documentation page</a>.</p>
<p>When the system call interface is used, the response buffer doesn't have to fulfill alignment requirements described in the STHYI instruction definition.</p>
<p>The kernel caches the response (for up to one second, as of Linux 4.16). Subsequent system call invocations may return the cached response.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2)</p>

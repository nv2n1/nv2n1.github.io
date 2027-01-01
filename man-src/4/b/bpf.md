---
title: "bpf(4)"
name: "bpf"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bpf/"
description: "bpf – Berkeley Packet Filter"
---

<p><code>bpf</code> – Berkeley Packet Filter</p> <h2>SYNOPSIS</h2>
<pre><code>device bpf</code></pre><h2>DESCRIPTION</h2>
<p>The Berkeley Packet Filter provides a raw interface to data link layers in a protocol independent fashion. All packets on the network, even those destined for other hosts, are accessible through this mechanism.</p>
<p>The packet filter appears as a character special device, /dev/bpf. After opening the device, the file descriptor must be bound to a specific network interface with the <code>BIOCSETIF</code> ioctl. A given interface can be shared by multiple listeners, and the filter underlying each descriptor will see an identical packet stream.</p>
<p>A separate device file is required for each minor device. If a file is in use, the open will fail and <var>errno</var> will be set to <code>EBUSY</code>.</p>
<p>Associated with each open instance of a <code>bpf</code> file is a user-settable packet filter. Whenever a packet is received by an interface, all file descriptors listening on that interface apply their filter. Each descriptor that accepts the packet receives its own copy.</p>
<p>The packet filter will support any link level protocol that has fixed length headers. Currently, only Ethernet, SLIP, and PPP drivers have been modified to interact with <code>bpf</code>.</p>
<p>Since packet data is in network byte order, applications should use the <a href="/docs/linux/man/3-byteorder/">byteorder</a>(3) macros to extract multi-byte values.</p>
<p>A packet can be sent out on the network by writing to a <code>bpf</code> file descriptor. The writes are unbuffered, meaning only one packet can be processed per write. Currently, only writes to Ethernets and SLIP links are supported.</p> <h2>BUFFER MODES</h2>
<p><code>bpf</code> devices deliver packet data to the application via memory buffers provided by the application. The buffer mode is set using the <code>BIOCSETBUFMODE</code> ioctl, and read using the <code>BIOCGETBUFMODE</code> ioctl.</p> <h3>Buffered read mode</h3>
<p>By default, <code>bpf</code> devices operate in the <code>BPF_BUFMODE_BUFFER</code> mode, in which packet data is copied explicitly from kernel to user memory using the <a href="/docs/linux/man/2-read/">read</a>(2) system call. The user process will declare a fixed buffer size that will be used both for sizing internal buffers and for all <a href="/docs/linux/man/2-read/">read</a>(2) operations on the file. This size is queried using the <code>BIOCGBLEN</code> ioctl, and is set using the <code>BIOCSBLEN</code> ioctl. Note that an individual packet larger than the buffer size is necessarily truncated.</p> <h3>Zero-copy buffer mode</h3>
<p><code>bpf</code> devices may also operate in the <code>BPF_BUFMODE_ZEROCOPY</code> mode, in which packet data is written directly into two user memory buffers by the kernel, avoiding both system call and copying overhead. Buffers are of fixed (and equal) size, page-aligned, and an even multiple of the page size. The maximum zero-copy buffer size is returned by the <code>BIOCGETZMAX</code> ioctl. Note that an individual packet larger than the buffer size is necessarily truncated.</p>
<p>The user process registers two memory buffers using the <code>BIOCSETZBUF</code> ioctl, which accepts a <var>struct bpf_zbuf</var> pointer as an argument:</p> <pre>struct bpf_zbuf {
	void *bz_bufa;
	void *bz_bufb;
	size_t bz_buflen;
};</pre> <p><var>bz_bufa</var> is a pointer to the userspace address of the first buffer that will be filled, and <var>bz_bufb</var> is a pointer to the second buffer. <code>bpf</code> will then cycle between the two buffers as they fill and are acknowledged.</p>
<p>Each buffer begins with a fixed-length header to hold synchronization and data length information for the buffer:</p> <pre>struct bpf_zbuf_header {
	volatile u_int  bzh_kernel_gen;	/* Kernel generation number. */
	volatile u_int  bzh_kernel_len;	/* Length of data in the buffer. */
	volatile u_int  bzh_user_gen;	/* User generation number. */
	/* ...padding for future use... */
};</pre> <p>The header structure of each buffer, including all padding, should be zeroed before it is configured using <code>BIOCSETZBUF</code>. Remaining space in the buffer will be used by the kernel to store packet data, laid out in the same format as with buffered read mode.</p>
<p>The kernel and the user process follow a simple acknowledgement protocol via the buffer header to synchronize access to the buffer: when the header generation numbers, <var>bzh_kernel_gen</var> and <var>bzh_user_gen</var>, hold the same value, the kernel owns the buffer, and when they differ, userspace owns the buffer.</p>
<p>While the kernel owns the buffer, the contents are unstable and may change asynchronously; while the user process owns the buffer, its contents are stable and will not be changed until the buffer has been acknowledged.</p>
<p>Initializing the buffer headers to all 0's before registering the buffer has the effect of assigning initial ownership of both buffers to the kernel. The kernel signals that a buffer has been assigned to userspace by modifying <var>bzh_kernel_gen</var>, and userspace acknowledges the buffer and returns it to the kernel by setting the value of <var>bzh_user_gen</var> to the value of <var>bzh_kernel_gen</var>.</p>
<p>In order to avoid caching and memory re-ordering effects, the user process must use atomic operations and memory barriers when checking for and acknowledging buffers:</p> <pre>#include &lt;machine/atomic.h&gt;

/*
 * Return ownership of a buffer to the kernel for reuse.
 */
static void
buffer_acknowledge(struct bpf_zbuf_header *bzh)
{

	atomic_store_rel_int(&amp;bzh-&gt;bzh_user_gen, bzh-&gt;bzh_kernel_gen);
}

/*
 * Check whether a buffer has been assigned to userspace by the kernel.
 * Return true if userspace owns the buffer, and false otherwise.
 */
static int
buffer_check(struct bpf_zbuf_header *bzh)
{

	return (bzh-&gt;bzh_user_gen !=
	    atomic_load_acq_int(&amp;bzh-&gt;bzh_kernel_gen));
}</pre> <p>The user process may force the assignment of the next buffer, if any data is pending, to userspace using the <code>BIOCROTZBUF</code> ioctl. This allows the user process to retrieve data in a partially filled buffer before the buffer is full, such as following a timeout; the process must recheck for buffer ownership using the header generation numbers, as the buffer will not be assigned to userspace if no data was present.</p>
<p>As in the buffered read mode, <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), and <a href="/docs/linux/man/2-select/">select</a>(2) may be used to sleep awaiting the availability of a completed buffer. They will return a readable file descriptor when ownership of the next buffer is assigned to user space.</p>
<p>In the current implementation, the kernel may assign zero, one, or both buffers to the user process; however, an earlier implementation maintained the invariant that at most one buffer could be assigned to the user process at a time. In order to both ensure progress and high performance, user processes should acknowledge a completely processed buffer as quickly as possible, returning it for reuse, and not block waiting on a second buffer while holding another buffer.</p> <h2>IOCTLS</h2>
<p>The <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) command codes below are defined in <code>&lt;net/bpf.h&gt;</code>. All commands require these includes:</p> <pre>	#include &lt;sys/types.h&gt;
	#include &lt;sys/time.h&gt;
	#include &lt;sys/ioctl.h&gt;
	#include &lt;net/bpf.h&gt;</pre> <p>Additionally, <code>BIOCGETIF</code> and <code>BIOCSETIF</code> require <code>&lt;sys/socket.h&gt;</code> and <code>&lt;net/if.h&gt;</code>.</p>
<p>In addition to <code>FIONREAD</code> the following commands may be applied to any open <code>bpf</code> file. The (third) argument to <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) should be a pointer to the type indicated.</p>
<dl> 
<dt><code>BIOCGBLEN</code></dt> 
<dd>(<code>u_int</code>) Returns the required buffer length for reads on <code>bpf</code> files.</dd> 
<dt><code>BIOCSBLEN</code></dt> 
<dd>(<code>u_int</code>) Sets the buffer length for reads on <code>bpf</code> files. The buffer must be set before the file is attached to an interface with <code>BIOCSETIF</code>. If the requested buffer size cannot be accommodated, the closest allowable size will be set and returned in the argument. A read call will result in <code>EIO</code> if it is passed a buffer that is not this size.</dd> 
<dt><code>BIOCGDLT</code></dt> 
<dd>(<code>u_int</code>) Returns the type of the data link layer underlying the attached interface. <code>EINVAL</code> is returned if no interface has been specified. The device types, prefixed with “<code>DLT_</code>”, are defined in <code>&lt;net/bpf.h&gt;</code>.</dd> 
<dt><code>BIOCPROMISC</code></dt> 
<dd>Forces the interface into promiscuous mode. All packets, not just those destined for the local host, are processed. Since more than one file can be listening on a given interface, a listener that opened its interface non-promiscuously may receive packets promiscuously. This problem can be remedied with an appropriate filter.</dd> 
<dt><code>BIOCFLUSH</code></dt> 
<dd>Flushes the buffer of incoming packets, and resets the statistics that are returned by BIOCGSTATS.</dd> 
<dt><code>BIOCGETIF</code></dt> 
<dd>(<code>struct ifreq</code>) Returns the name of the hardware interface that the file is listening on. The name is returned in the ifr_name field of the <code>ifreq</code> structure. All other fields are undefined.</dd> 
<dt><code>BIOCSETIF</code></dt> 
<dd>(<code>struct ifreq</code>) Sets the hardware interface associate with the file. This command must be performed before any packets can be read. The device is indicated by name using the <code>ifr_name</code> field of the <code>ifreq</code> structure. Additionally, performs the actions of <code>BIOCFLUSH</code>.</dd> 
<dt><code>BIOCSRTIMEOUT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCGRTIMEOUT</code></dt> 
<dd>(<code>struct timeval</code>) Set or get the read timeout parameter. The argument specifies the length of time to wait before timing out on a read request. This parameter is initialized to zero by <a href="/docs/linux/man/2-open/">open</a>(2), indicating no timeout.</dd> 
<dt><code>BIOCGSTATS</code></dt> 
<dd>(<code>struct bpf_stat</code>) Returns the following structure of packet statistics: <pre>struct bpf_stat {
	u_int bs_recv;    /* number of packets received */
	u_int bs_drop;    /* number of packets dropped */
};</pre> <p>The fields are:</p> <dl> 
<dt><code>bs_recv</code></dt> 
<dd>the number of packets received by the descriptor since opened or reset (including any buffered since the last read call); and</dd> 
<dt><code>bs_drop</code></dt> 
<dd>the number of packets which were accepted by the filter but dropped by the kernel because of buffer overflows (i.e., the application's reads are not keeping up with the packet traffic).</dd> </dl> </dd> 
<dt><code>BIOCIMMEDIATE</code></dt> 
<dd>(<code>u_int</code>) Enable or disable “immediate mode”, based on the truth value of the argument. When immediate mode is enabled, reads return immediately upon packet reception. Otherwise, a read will block until either the kernel buffer becomes full or a timeout occurs. This is useful for programs like rarpd(8) which must respond to messages in real time. The default for a new file is off.</dd> 
<dt><code>BIOCSETF</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCSETFNR</code></dt> 
<dd>(<code>struct bpf_program</code>) Sets the read filter program used by the kernel to discard uninteresting packets. An array of instructions and its length is passed in using the following structure: <pre>struct bpf_program {
	int bf_len;
	struct bpf_insn *bf_insns;
};</pre> <p>The filter program is pointed to by the <code>bf_insns</code> field while its length in units of ‘<code>struct bpf_insn</code>’ is given by the <code>bf_len</code> field. See section FILTER MACHINE for an explanation of the filter language. The only difference between <code>BIOCSETF</code> and <code>BIOCSETFNR</code> is <code>BIOCSETF</code> performs the actions of <code>BIOCFLUSH</code> while <code>BIOCSETFNR</code> does not.</p> </dd> 
<dt><code>BIOCSETWF</code></dt> 
<dd>(<code>struct bpf_program</code>) Sets the write filter program used by the kernel to control what type of packets can be written to the interface. See the <code>BIOCSETF</code> command for more information on the <code>bpf</code> filter program.</dd> 
<dt><code>BIOCVERSION</code></dt> 
<dd>(<code>struct bpf_version</code>) Returns the major and minor version numbers of the filter language currently recognized by the kernel. Before installing a filter, applications must check that the current version is compatible with the running kernel. Version numbers are compatible if the major numbers match and the application minor is less than or equal to the kernel minor. The kernel version number is returned in the following structure: <pre>struct bpf_version {
        u_short bv_major;
        u_short bv_minor;
};</pre> <p>The current version numbers are given by <code>BPF_MAJOR_VERSION</code> and <code>BPF_MINOR_VERSION</code> from <code>&lt;net/bpf.h&gt;</code>. An incompatible filter may result in undefined behavior (most likely, an error returned by <code>ioctl</code>() or haphazard packet matching).</p> </dd> 
<dt><code>BIOCSHDRCMPLT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCGHDRCMPLT</code></dt> 
<dd>(<code>u_int</code>) Set or get the status of the “header complete” flag. Set to zero if the link level source address should be filled in automatically by the interface output routine. Set to one if the link level source address will be written, as provided, to the wire. This flag is initialized to zero by default.</dd> 
<dt><code>BIOCSSEESENT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCGSEESENT</code></dt> 
<dd>(<code>u_int</code>) These commands are obsolete but left for compatibility. Use <code>BIOCSDIRECTION</code> and <code>BIOCGDIRECTION</code> instead. Set or get the flag determining whether locally generated packets on the interface should be returned by BPF. Set to zero to see only incoming packets on the interface. Set to one to see packets originating locally and remotely on the interface. This flag is initialized to one by default.</dd> 
<dt><code>BIOCSDIRECTION</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCGDIRECTION</code></dt> 
<dd>(<code>u_int</code>) Set or get the setting determining whether incoming, outgoing, or all packets on the interface should be returned by BPF. Set to <code>BPF_D_IN</code> to see only incoming packets on the interface. Set to <code>BPF_D_INOUT</code> to see packets originating locally and remotely on the interface. Set to <code>BPF_D_OUT</code> to see only outgoing packets on the interface. This setting is initialized to <code>BPF_D_INOUT</code> by default.</dd> 
<dt><code>BIOCSTSTAMP</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCGTSTAMP</code></dt> 
<dd>(<code>u_int</code>) Set or get format and resolution of the time stamps returned by BPF. Set to <code>BPF_T_MICROTIME</code>, <code>BPF_T_MICROTIME_FAST</code>, <code>BPF_T_MICROTIME_MONOTONIC</code>, or <code>BPF_T_MICROTIME_MONOTONIC_FAST</code> to get time stamps in 64-bit <var>struct timeval</var> format. Set to <code>BPF_T_NANOTIME</code>, <code>BPF_T_NANOTIME_FAST</code>, <code>BPF_T_NANOTIME_MONOTONIC</code>, or <code>BPF_T_NANOTIME_MONOTONIC_FAST</code> to get time stamps in 64-bit <var>struct timespec</var> format. Set to <code>BPF_T_BINTIME</code>, <code>BPF_T_BINTIME_FAST</code>, <code>BPF_T_NANOTIME_MONOTONIC</code>, or <code>BPF_T_BINTIME_MONOTONIC_FAST</code> to get time stamps in 64-bit <var>struct bintime</var> format. Set to <code>BPF_T_NONE</code> to ignore time stamp. All 64-bit time stamp formats are wrapped in <var>struct bpf_ts</var>. The <code>BPF_T_MICROTIME_FAST</code>, <code>BPF_T_NANOTIME_FAST</code>, <code>BPF_T_BINTIME_FAST</code>, <code>BPF_T_MICROTIME_MONOTONIC_FAST</code>, <code>BPF_T_NANOTIME_MONOTONIC_FAST</code>, and <code>BPF_T_BINTIME_MONOTONIC_FAST</code> are analogs of corresponding formats without _FAST suffix but do not perform a full time counter query, so their accuracy is one timer tick. The <code>BPF_T_MICROTIME_MONOTONIC</code>, <code>BPF_T_NANOTIME_MONOTONIC</code>, <code>BPF_T_BINTIME_MONOTONIC</code>, <code>BPF_T_MICROTIME_MONOTONIC_FAST</code>, <code>BPF_T_NANOTIME_MONOTONIC_FAST</code>, and <code>BPF_T_BINTIME_MONOTONIC_FAST</code> store the time elapsed since kernel boot. This setting is initialized to <code>BPF_T_MICROTIME</code> by default.</dd> 
<dt><code>BIOCFEEDBACK</code></dt> 
<dd>(<code>u_int</code>) Set packet feedback mode. This allows injected packets to be fed back as input to the interface when output via the interface is successful. When <code>BPF_D_INOUT</code> direction is set, injected outgoing packet is not returned by BPF to avoid duplication. This flag is initialized to zero by default.</dd> 
<dt><code>BIOCLOCK</code></dt> 
<dd>Set the locked flag on the <code>bpf</code> descriptor. This prevents the execution of ioctl commands which could change the underlying operating parameters of the device.</dd> 
<dt><code>BIOCGETBUFMODE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>BIOCSETBUFMODE</code></dt> 
<dd>(<code>u_int</code>) Get or set the current <code>bpf</code> buffering mode; possible values are <code>BPF_BUFMODE_BUFFER</code>, buffered read mode, and <code>BPF_BUFMODE_ZBUF</code>, zero-copy buffer mode.</dd> 
<dt><code>BIOCSETZBUF</code></dt> 
<dd>(<code>struct bpf_zbuf</code>) Set the current zero-copy buffer locations; buffer locations may be set only once zero-copy buffer mode has been selected, and prior to attaching to an interface. Buffers must be of identical size, page-aligned, and an integer multiple of pages in size. The three fields <var>bz_bufa</var>, <var>bz_bufb</var>, and <var>bz_buflen</var> must be filled out. If buffers have already been set for this device, the ioctl will fail.</dd> 
<dt><code>BIOCGETZMAX</code></dt> 
<dd>(<code>size_t</code>) Get the largest individual zero-copy buffer size allowed. As two buffers are used in zero-copy buffer mode, the limit (in practice) is twice the returned size. As zero-copy buffers consume kernel address space, conservative selection of buffer size is suggested, especially when there are multiple <code>bpf</code> descriptors in use on 32-bit systems.</dd> 
<dt><code>BIOCROTZBUF</code></dt> 
<dd>Force ownership of the next buffer to be assigned to userspace, if any data present in the buffer. If no data is present, the buffer will remain owned by the kernel. This allows consumers of zero-copy buffering to implement timeouts and retrieve partially filled buffers. In order to handle the case where no data is present in the buffer and therefore ownership is not assigned, the user process must check <var>bzh_kernel_gen</var> against <var>bzh_user_gen</var>.</dd>
</dl> <h2>BPF HEADER</h2>
<p>One of the following structures is prepended to each packet returned by <a href="/docs/linux/man/2-read/">read</a>(2) or via a zero-copy buffer:</p> <pre>struct bpf_xhdr {
	struct bpf_ts	bh_tstamp;     /* time stamp */
	uint32_t	bh_caplen;     /* length of captured portion */
	uint32_t	bh_datalen;    /* original length of packet */
	u_short		bh_hdrlen;     /* length of bpf header (this struct
					  plus alignment padding) */
};

struct bpf_hdr {
	struct timeval	bh_tstamp;     /* time stamp */
	uint32_t	bh_caplen;     /* length of captured portion */
	uint32_t	bh_datalen;    /* original length of packet */
	u_short		bh_hdrlen;     /* length of bpf header (this struct
					  plus alignment padding) */
};</pre> <p>The fields, whose values are stored in host order, and are:</p>

<dl> 
<dt><code>bh_tstamp</code></dt> 
<dd>The time at which the packet was processed by the packet filter.</dd> 
<dt><code>bh_caplen</code></dt> 
<dd>The length of the captured portion of the packet. This is the minimum of the truncation amount specified by the filter and the length of the packet.</dd> 
<dt><code>bh_datalen</code></dt> 
<dd>The length of the packet off the wire. This value is independent of the truncation amount specified by the filter.</dd> 
<dt><code>bh_hdrlen</code></dt> 
<dd>The length of the <code>bpf</code> header, which may not be equal to <code>sizeof</code>(<var>struct bpf_xhdr</var>) or <code>sizeof</code>(<var>struct bpf_hdr</var>).</dd>
</dl>
<p>The <code>bh_hdrlen</code> field exists to account for padding between the header and the link level protocol. The purpose here is to guarantee proper alignment of the packet data structures, which is required on alignment sensitive architectures and improves performance on many other architectures. The packet filter ensures that the <var>bpf_xhdr</var>, <var>bpf_hdr</var> and the network layer header will be word aligned. Currently, <var>bpf_hdr</var> is used when the time stamp is set to <code>BPF_T_MICROTIME</code>, <code>BPF_T_MICROTIME_FAST</code>, <code>BPF_T_MICROTIME_MONOTONIC</code>, <code>BPF_T_MICROTIME_MONOTONIC_FAST</code>, or <code>BPF_T_NONE</code> for backward compatibility reasons. Otherwise, <var>bpf_xhdr</var> is used. However, <var>bpf_hdr</var> may be deprecated in the near future. Suitable precautions must be taken when accessing the link layer protocol fields on alignment restricted machines. (This is not a problem on an Ethernet, since the type field is a short falling on an even offset, and the addresses are probably accessed in a bytewise fashion).</p>
<p>Additionally, individual packets are padded so that each starts on a word boundary. This requires that an application has some knowledge of how to get from packet to packet. The macro <code>BPF_WORDALIGN</code> is defined in <code>&lt;net/bpf.h&gt;</code> to facilitate this process. It rounds up its argument to the nearest word aligned value (where a word is <code>BPF_ALIGNMENT</code> bytes wide).</p>
<p>For example, if ‘<code>p</code>’ points to the start of a packet, this expression will advance it to the next packet:</p>
<p><code>p = (char *)p + BPF_WORDALIGN(p-&gt;bh_hdrlen + p-&gt;bh_caplen)</code></p>
<p>For the alignment mechanisms to work properly, the buffer passed to <a href="/docs/linux/man/2-read/">read</a>(2) must itself be word aligned. The <a href="/docs/linux/man/3-malloc/">malloc</a>(3) function will always return an aligned buffer.</p> <h2>FILTER MACHINE</h2>
<p>A filter program is an array of instructions, with all branches forwardly directed, terminated by a <i>return</i> instruction. Each instruction performs some action on the pseudo-machine state, which consists of an accumulator, index register, scratch memory store, and implicit program counter.</p>
<p>The following structure defines the instruction format:</p> <pre>struct bpf_insn {
	u_short	code;
	u_char 	jt;
	u_char 	jf;
	u_long k;
};</pre> <p>The <code>k</code> field is used in different ways by different instructions, and the <code>jt</code> and <code>jf</code> fields are used as offsets by the branch instructions. The opcodes are encoded in a semi-hierarchical fashion. There are eight classes of instructions: <code>BPF_LD</code>, <code>BPF_LDX</code>, <code>BPF_ST</code>, <code>BPF_STX</code>, <code>BPF_ALU</code>, <code>BPF_JMP</code>, <code>BPF_RET</code>, and <code>BPF_MISC</code>. Various other mode and operator bits are or'd into the class to give the actual instructions. The classes and modes are defined in <code>&lt;net/bpf.h&gt;</code>.</p>
<p>Below are the semantics for each defined <code>bpf</code> instruction. We use the convention that A is the accumulator, X is the index register, P[] packet data, and M[] scratch memory store. P[i:n] gives the data at byte offset “i” in the packet, interpreted as a word (n=4), unsigned halfword (n=2), or unsigned byte (n=1). M[i] gives the i'th word in the scratch memory store, which is only addressed in word units. The memory store is indexed from 0 to <code>BPF_MEMWORDS</code> - 1. <code>k</code>, <code>jt</code>, and <code>jf</code> are the corresponding fields in the instruction definition. “len” refers to the length of the packet.</p>
<dl> 
<dt><code>BPF_LD</code></dt> 
<dd>These instructions copy a value into the accumulator. The type of the source operand is specified by an “addressing mode” and can be a constant (<code>BPF_IMM</code>), packet data at a fixed offset (<code>BPF_ABS</code>), packet data at a variable offset (<code>BPF_IND</code>), the packet length (<code>BPF_LEN</code>), or a word in the scratch memory store (<code>BPF_MEM</code>). For <code>BPF_IND</code> and <code>BPF_ABS</code>, the data size must be specified as a word (<code>BPF_W</code>), halfword (<code>BPF_H</code>), or byte (<code>BPF_B</code>). The semantics of all the recognized <code>BPF_LD</code> instructions follow. <pre>BPF_LD+BPF_W+BPF_ABS	A &lt;- P[k:4]
BPF_LD+BPF_H+BPF_ABS	A &lt;- P[k:2]
BPF_LD+BPF_B+BPF_ABS	A &lt;- P[k:1]
BPF_LD+BPF_W+BPF_IND	A &lt;- P[X+k:4]
BPF_LD+BPF_H+BPF_IND	A &lt;- P[X+k:2]
BPF_LD+BPF_B+BPF_IND	A &lt;- P[X+k:1]
BPF_LD+BPF_W+BPF_LEN	A &lt;- len
BPF_LD+BPF_IMM		A &lt;- k
BPF_LD+BPF_MEM		A &lt;- M[k]</pre> </dd> 
<dt><code>BPF_LDX</code></dt> 
<dd>These instructions load a value into the index register. Note that the addressing modes are more restrictive than those of the accumulator loads, but they include <code>BPF_MSH</code>, a hack for efficiently loading the IP header length. <pre>BPF_LDX+BPF_W+BPF_IMM	X &lt;- k
BPF_LDX+BPF_W+BPF_MEM	X &lt;- M[k]
BPF_LDX+BPF_W+BPF_LEN	X &lt;- len
BPF_LDX+BPF_B+BPF_MSH	X &lt;- 4*(P[k:1]&amp;0xf)</pre> </dd> 
<dt><code>BPF_ST</code></dt> 
<dd>This instruction stores the accumulator into the scratch memory. We do not need an addressing mode since there is only one possibility for the destination. <pre>BPF_ST			M[k] &lt;- A</pre> </dd> 
<dt><code>BPF_STX</code></dt> 
<dd>This instruction stores the index register in the scratch memory store. <pre>BPF_STX			M[k] &lt;- X</pre> </dd> 
<dt><code>BPF_ALU</code></dt> 
<dd>The alu instructions perform operations between the accumulator and index register or constant, and store the result back in the accumulator. For binary operations, a source mode is required (<code>BPF_K</code> or <code>BPF_X</code>). <pre>BPF_ALU+BPF_ADD+BPF_K	A &lt;- A + k
BPF_ALU+BPF_SUB+BPF_K	A &lt;- A - k
BPF_ALU+BPF_MUL+BPF_K	A &lt;- A * k
BPF_ALU+BPF_DIV+BPF_K	A &lt;- A / k
BPF_ALU+BPF_MOD+BPF_K	A &lt;- A % k
BPF_ALU+BPF_AND+BPF_K	A &lt;- A &amp; k
BPF_ALU+BPF_OR+BPF_K	A &lt;- A | k
BPF_ALU+BPF_XOR+BPF_K	A &lt;- A ^ k
BPF_ALU+BPF_LSH+BPF_K	A &lt;- A &lt;&lt; k
BPF_ALU+BPF_RSH+BPF_K	A &lt;- A &gt;&gt; k
BPF_ALU+BPF_ADD+BPF_X	A &lt;- A + X
BPF_ALU+BPF_SUB+BPF_X	A &lt;- A - X
BPF_ALU+BPF_MUL+BPF_X	A &lt;- A * X
BPF_ALU+BPF_DIV+BPF_X	A &lt;- A / X
BPF_ALU+BPF_MOD+BPF_X	A &lt;- A % X
BPF_ALU+BPF_AND+BPF_X	A &lt;- A &amp; X
BPF_ALU+BPF_OR+BPF_X	A &lt;- A | X
BPF_ALU+BPF_XOR+BPF_X	A &lt;- A ^ X
BPF_ALU+BPF_LSH+BPF_X	A &lt;- A &lt;&lt; X
BPF_ALU+BPF_RSH+BPF_X	A &lt;- A &gt;&gt; X
BPF_ALU+BPF_NEG		A &lt;- -A</pre> </dd> 
<dt><code>BPF_JMP</code></dt> 
<dd>The jump instructions alter flow of control. Conditional jumps compare the accumulator against a constant (<code>BPF_K</code>) or the index register (<code>BPF_X</code>). If the result is true (or non-zero), the true branch is taken, otherwise the false branch is taken. Jump offsets are encoded in 8 bits so the longest jump is 256 instructions. However, the jump always (<code>BPF_JA</code>) opcode uses the 32 bit <code>k</code> field as the offset, allowing arbitrarily distant destinations. All conditionals use unsigned comparison conventions. <pre>BPF_JMP+BPF_JA		pc += k
BPF_JMP+BPF_JGT+BPF_K	pc += (A &gt; k) ? jt : jf
BPF_JMP+BPF_JGE+BPF_K	pc += (A &gt;= k) ? jt : jf
BPF_JMP+BPF_JEQ+BPF_K	pc += (A == k) ? jt : jf
BPF_JMP+BPF_JSET+BPF_K	pc += (A &amp; k) ? jt : jf
BPF_JMP+BPF_JGT+BPF_X	pc += (A &gt; X) ? jt : jf
BPF_JMP+BPF_JGE+BPF_X	pc += (A &gt;= X) ? jt : jf
BPF_JMP+BPF_JEQ+BPF_X	pc += (A == X) ? jt : jf
BPF_JMP+BPF_JSET+BPF_X	pc += (A &amp; X) ? jt : jf</pre> </dd> 
<dt><code>BPF_RET</code></dt> 
<dd>The return instructions terminate the filter program and specify the amount of packet to accept (i.e., they return the truncation amount). A return value of zero indicates that the packet should be ignored. The return value is either a constant (<code>BPF_K</code>) or the accumulator (<code>BPF_A</code>). <pre>BPF_RET+BPF_A		accept A bytes
BPF_RET+BPF_K		accept k bytes</pre> </dd> 
<dt><code>BPF_MISC</code></dt> 
<dd>The miscellaneous category was created for anything that does not fit into the above classes, and for any new instructions that might need to be added. Currently, these are the register transfer instructions that copy the index register to the accumulator or vice versa. <pre>BPF_MISC+BPF_TAX	X &lt;- A
BPF_MISC+BPF_TXA	A &lt;- X</pre> </dd>
</dl>
<p>The <code>bpf</code> interface provides the following macros to facilitate array initializers: <code>BPF_STMT</code>(<var>opcode</var>, <var>operand</var>) and <code>BPF_JUMP</code>(<var>opcode</var>, <var>operand</var>, <var>true_offset</var>, <var>false_offset</var>).</p> <h2>SYSCTL VARIABLES</h2>
<p>A set of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables controls the behaviour of the <code>bpf</code> subsystem</p>
<dl> 
<dt><var>net.bpf.optimize_writers:</var> 0</dt> 
<dd>Various programs use BPF to send (but not receive) raw packets (cdpd, lldpd, dhcpd, dhcp relays, etc. are good examples of such programs). They do not need incoming packets to be send to them. Turning this option on makes new BPF users to be attached to write-only interface list until program explicitly specifies read filter via <code>pcap_set_filter</code>(). This removes any performance degradation for high-speed interfaces.</dd> 
<dt><var>net.bpf.stats:</var></dt> 
<dd>Binary interface for retrieving general statistics.</dd> 
<dt><var>net.bpf.zerocopy_enable:</var> 0</dt> 
<dd>Permits zero-copy to be used with net BPF readers. Use with caution.</dd> 
<dt><var>net.bpf.maxinsns:</var> 512</dt> 
<dd>Maximum number of instructions that BPF program can contain. Use tcpdump(1) <code>-d</code> option to determine approximate number of instruction for any filter.</dd> 
<dt><var>net.bpf.maxbufsize:</var> 524288</dt> 
<dd>Maximum buffer size to allocate for packets buffer.</dd> 
<dt><var>net.bpf.bufsize:</var> 4096</dt> 
<dd>Default buffer size to allocate for packets buffer.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following filter is taken from the Reverse ARP Daemon. It accepts only Reverse ARP requests.</p> <pre>struct bpf_insn insns[] = {
	BPF_STMT(BPF_LD+BPF_H+BPF_ABS, 12),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, ETHERTYPE_REVARP, 0, 3),
	BPF_STMT(BPF_LD+BPF_H+BPF_ABS, 20),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, REVARP_REQUEST, 0, 1),
	BPF_STMT(BPF_RET+BPF_K, sizeof(struct ether_arp) +
		 sizeof(struct ether_header)),
	BPF_STMT(BPF_RET+BPF_K, 0),
};</pre> <p>This filter accepts only IP packets between host 128.3.112.15 and 128.3.112.35.</p> <pre>struct bpf_insn insns[] = {
	BPF_STMT(BPF_LD+BPF_H+BPF_ABS, 12),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, ETHERTYPE_IP, 0, 8),
	BPF_STMT(BPF_LD+BPF_W+BPF_ABS, 26),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 0x8003700f, 0, 2),
	BPF_STMT(BPF_LD+BPF_W+BPF_ABS, 30),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 0x80037023, 3, 4),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 0x80037023, 0, 3),
	BPF_STMT(BPF_LD+BPF_W+BPF_ABS, 30),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 0x8003700f, 0, 1),
	BPF_STMT(BPF_RET+BPF_K, (u_int)-1),
	BPF_STMT(BPF_RET+BPF_K, 0),
};</pre> <p>Finally, this filter returns only TCP finger packets. We must parse the IP header to reach the TCP header. The <code>BPF_JSET</code> instruction checks that the IP fragment offset is 0 so we are sure that we have a TCP header.</p> <pre>struct bpf_insn insns[] = {
	BPF_STMT(BPF_LD+BPF_H+BPF_ABS, 12),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, ETHERTYPE_IP, 0, 10),
	BPF_STMT(BPF_LD+BPF_B+BPF_ABS, 23),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, IPPROTO_TCP, 0, 8),
	BPF_STMT(BPF_LD+BPF_H+BPF_ABS, 20),
	BPF_JUMP(BPF_JMP+BPF_JSET+BPF_K, 0x1fff, 6, 0),
	BPF_STMT(BPF_LDX+BPF_B+BPF_MSH, 14),
	BPF_STMT(BPF_LD+BPF_H+BPF_IND, 14),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 79, 2, 0),
	BPF_STMT(BPF_LD+BPF_H+BPF_IND, 16),
	BPF_JUMP(BPF_JMP+BPF_JEQ+BPF_K, 79, 0, 1),
	BPF_STMT(BPF_RET+BPF_K, (u_int)-1),
	BPF_STMT(BPF_RET+BPF_K, 0),
};</pre> <h2>SEE ALSO</h2>
<p>tcpdump(1), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/3-byteorder/">byteorder</a>(3), ng_bpf(4), bpf(9)</p>
<p><cite>McCanne, S. and Jacobson V., An efficient, extensible, and portable network monitor.</cite></p> <h2>HISTORY</h2>
<p>The Enet packet filter was created in 1980 by Mike Accetta and Rick Rashid at Carnegie-Mellon University. Jeffrey Mogul, at Stanford, ported the code to BSD and continued its development from 1983 on. Since then, it has evolved into the Ultrix Packet Filter at DEC, a STREAMS NIT module under SunOS 4.1, and BPF.</p> <h2>AUTHORS</h2>
<p>Steven McCanne, of Lawrence Berkeley Laboratory, implemented BPF in Summer 1990. Much of the design is due to Van Jacobson.</p>
<p>Support for zero-copy buffers was added by Robert N. M. Watson under contract to Seccuris Inc.</p> <h2>BUGS</h2>
<p>The read buffer must be of a fixed size (returned by the <code>BIOCGBLEN</code> ioctl).</p>
<p>A file that does not request promiscuous mode may receive promiscuously received packets as a side effect of another file requesting this mode on the same hardware interface. This could be fixed in the kernel with additional processing overhead. However, we favor the model where all files must assume that the interface is promiscuous, and if so desired, must utilize a filter to reject foreign packets.</p>
<p>Data link protocols with variable length headers are not currently supported.</p>
<p>The <code>SEESENT</code>, <code>DIRECTION</code>, and <code>FEEDBACK</code> settings have been observed to work incorrectly on some interface types, including those with hardware loopback rather than software loopback, and point-to-point interfaces. They appear to function correctly on a broad range of Ethernet-style interfaces.</p>

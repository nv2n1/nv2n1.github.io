---
title: "netmap(4)"
name: "netmap"
section: "4"
letter: "n"
url: "/docs/linux/man/4-netmap/"
description: "netmap – a framework for fast packet I/O"
---

<p><code>netmap</code> – a framework for fast packet I/O</p> <h2>SYNOPSIS</h2>
<pre><code>device netmap</code></pre><h2>DESCRIPTION</h2>
<p><code>netmap</code> is a framework for extremely fast and efficient packet I/O for userspace and kernel clients, and for Virtual Machines. It runs on FreeBSD Linux and some versions of Windows, and supports a variety of <code>netmap ports</code>, including</p>
<dl> 
<dt><code>physical NIC ports</code></dt> 
<dd>to access individual queues of network interfaces;</dd> 
<dt><code>host ports</code></dt> 
<dd>to inject packets into the host stack;</dd> 
<dt><code>VALE ports</code></dt> 
<dd>implementing a very fast and modular in-kernel software switch/dataplane;</dd> 
<dt><code>netmap pipes</code></dt> 
<dd>a shared memory packet transport channel;</dd> 
<dt><code>netmap monitors</code></dt> 
<dd>a mechanism similar to bpf(4) to capture traffic</dd>
</dl>
<p>All these <code>netmap ports</code> are accessed interchangeably with the same API, and are at least one order of magnitude faster than standard OS mechanisms (sockets, bpf, tun/tap interfaces, native switches, pipes). With suitably fast hardware (NICs, PCIe buses, CPUs), packet I/O using <code>netmap</code> on supported NICs reaches 14.88 million packets per second (Mpps) with much less than one core on 10 Gbit/s NICs; 35-40 Mpps on 40 Gbit/s NICs (limited by the hardware); about 20 Mpps per core for VALE ports; and over 100 Mpps for <code>netmap pipes</code>. NICs without native <code>netmap</code> support can still use the API in emulated mode, which uses unmodified device drivers and is 3-5 times faster than bpf(4) or raw sockets.</p>
<p>Userspace clients can dynamically switch NICs into <code>netmap</code> mode and send and receive raw packets through memory mapped buffers. Similarly, <code>VALE</code> switch instances and ports, <code>netmap pipes</code> and <code>netmap monitors</code> can be created dynamically, providing high speed packet I/O between processes, virtual machines, NICs and the host stack.</p>
<p><code>netmap</code> supports both non-blocking I/O through <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), synchronization and blocking I/O through a file descriptor and standard OS mechanisms such as <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) and <a href="/docs/linux/man/7-epoll/">epoll</a>(7). All types of <code>netmap ports</code> and the <code>VALE switch</code> are implemented by a single kernel module, which also emulates the <code>netmap</code> API over standard drivers. For best performance, <code>netmap</code> requires native support in device drivers. A list of such devices is at the end of this document.</p>
<p>In the rest of this (long) manual page we document various aspects of the <code>netmap</code> and <code>VALE</code> architecture, features and usage.</p> <h2>ARCHITECTURE</h2>
<p><code>netmap</code> supports raw packet I/O through a <i>port</i>, which can be connected to a physical interface (<i>NIC</i>), to the host stack, or to a <code>VALE</code> switch. Ports use preallocated circular queues of buffers (<i>rings</i>) residing in an mmapped region. There is one ring for each transmit/receive queue of a NIC or virtual port. An additional ring pair connects to the host stack.</p>
<p>After binding a file descriptor to a port, a <code>netmap</code> client can send or receive packets in batches through the rings, and possibly implement zero-copy forwarding between ports.</p>
<p>All NICs operating in <code>netmap</code> mode use the same memory region, accessible to all processes who own /dev/netmap file descriptors bound to NICs. Independent <code>VALE</code> and <code>netmap pipe</code> ports by default use separate memory regions, but can be independently configured to share memory.</p> <h2>ENTERING AND EXITING NETMAP MODE</h2>
<p>The following section describes the system calls to create and control <code>netmap</code> ports (including <code>VALE</code> and <code>netmap pipe</code> ports). Simpler, higher level functions are described in the LIBRARIES section.</p>
<p>Ports and rings are created and controlled through a file descriptor, created by opening a special device</p>
<p><code>fd = open(&quot;/dev/netmap&quot;);</code></p><p>and then bound to a specific port with an</p><p><code>ioctl(fd, NIOCREGIF, (struct nmreq *)arg);</code></p>
<p><code>netmap</code> has multiple modes of operation controlled by the <var>struct nmreq</var> argument. <var>arg.nr_name</var> specifies the netmap port name, as follows:</p>
<dl> 
<dt><code>OS network interface name (e.g., 'em0', 'eth1', ...</code>)</dt> 
<dd>the data path of the NIC is disconnected from the host stack, and the file descriptor is bound to the NIC (one or all queues), or to the host stack;</dd> 
<dt><code>valeSSS:PPP</code></dt> 
<dd>the file descriptor is bound to port PPP of VALE switch SSS. Switch instances and ports are dynamically created if necessary. <p>Both SSS and PPP have the form [0-9a-zA-Z_]+ , the string cannot exceed IFNAMSIZ characters, and PPP cannot be the name of any existing OS network interface.</p> </dd>
</dl>
<p>On return, <var>arg</var> indicates the size of the shared memory region, and the number, size and location of all the <code>netmap</code> data structures, which can be accessed by mmapping the memory</p>
<p><code>char *mem = mmap(0, arg.nr_memsize, fd);</code></p>
<p>Non-blocking I/O is done with special <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) <a href="/docs/linux/man/2-select/">select</a>(2) and <a href="/docs/linux/man/2-poll/">poll</a>(2) on the file descriptor permit blocking I/O.</p>
<p>While a NIC is in <code>netmap</code> mode, the OS will still believe the interface is up and running. OS-generated packets for that NIC end up into a <code>netmap</code> ring, and another ring is used to send packets into the OS network stack. A <a href="/docs/linux/man/2-close/">close</a>(2) on the file descriptor removes the binding, and returns the NIC to normal mode (reconnecting the data path to the host stack), or destroys the virtual port.</p> <h2>DATA STRUCTURES</h2>
<p>The data structures in the mmapped memory region are detailed in <code>&lt;sys/net/netmap.h&gt;</code>, which is the ultimate reference for the <code>netmap</code> API. The main structures and fields are indicated below:</p>
<dl> 
<dt><code>struct netmap_if (one per interface</code>)</dt> 
<dd> <pre>struct netmap_if {
    ...
    const uint32_t   ni_flags;      /* properties              */
    ...
    const uint32_t   ni_tx_rings;   /* NIC tx rings            */
    const uint32_t   ni_rx_rings;   /* NIC rx rings            */
    uint32_t         ni_bufs_head;  /* head of extra bufs list */
    ...
};</pre> <p>Indicates the number of available rings (struct netmap_rings) and their position in the mmapped region. The number of tx and rx rings (ni_tx_rings, ni_rx_rings) normally depends on the hardware. NICs also have an extra tx/rx ring pair connected to the host stack. <i>NIOCREGIF</i> can also request additional unbound buffers in the same memory space, to be used as temporary storage for packets. The number of extra buffers is specified in the <var>arg.nr_arg3</var> field. On success, the kernel writes back to <var>arg.nr_arg3</var> the number of extra buffers actually allocated (they may be less than the amount requested if the memory space ran out of buffers). ni_bufs_head contains the index of the first of these extra buffers, which are connected in a list (the first uint32_t of each buffer being the index of the next buffer in the list). A <code>0</code> indicates the end of the list. The application is free to modify this list and use the buffers (i.e., binding them to the slots of a netmap ring). When closing the netmap file descriptor, the kernel frees the buffers contained in the list pointed by ni_bufs_head , irrespectively of the buffers originally provided by the kernel on <i>NIOCREGIF</i>.</p> </dd> 
<dt><code>struct netmap_ring (one per ring</code>)</dt> 
<dd> <pre>struct netmap_ring {
    ...
    const uint32_t num_slots;   /* slots in each ring            */
    const uint32_t nr_buf_size; /* size of each buffer           */
    ...
    uint32_t       head;        /* (u) first buf owned by user   */
    uint32_t       cur;         /* (u) wakeup position           */
    const uint32_t tail;        /* (k) first buf owned by kernel */
    ...
    uint32_t       flags;
    struct timeval ts;          /* (k) time of last rxsync()     */
    ...
    struct netmap_slot slot[0]; /* array of slots                */
}</pre> <p>Implements transmit and receive rings, with read/write pointers, metadata and an array of <i>slots</i> describing the buffers.</p> </dd> 
<dt><code>struct netmap_slot (one per buffer</code>)</dt> 
<dd> <pre>struct netmap_slot {
    uint32_t buf_idx;           /* buffer index                 */
    uint16_t len;               /* packet length                */
    uint16_t flags;             /* buf changed, etc.            */
    uint64_t ptr;               /* address for indirect buffers */
};</pre> <p>Describes a packet buffer, which normally is identified by an index and resides in the mmapped region.</p> </dd> 
<dt><code>packet buffers</code></dt> 
<dd>Fixed size (normally 2 KB) packet buffers allocated by the kernel.</dd>
</dl>
<p>The offset of the struct netmap_if in the mmapped region is indicated by the nr_offset field in the structure returned by <code>NIOCREGIF</code>. From there, all other objects are reachable through relative references (offsets or indexes). Macros and functions in <code>&lt;net/netmap_user.h&gt;</code> help converting them into actual pointers:</p>

<p><code>struct netmap_if *nifp = NETMAP_IF(mem, arg.nr_offset);</code></p>
<p><code>struct netmap_ring *txr = NETMAP_TXRING(nifp, ring_index);</code></p>
<p><code>struct netmap_ring *rxr = NETMAP_RXRING(nifp, ring_index);</code></p>

<p><code>char *buf = NETMAP_BUF(ring, buffer_index);</code></p> <h2>RINGS, BUFFERS AND DATA I/O</h2>
<p><var>Rings</var> are circular queues of packets with three indexes/pointers (<var>head</var>, <var>cur</var>, <var>tail</var>); one slot is always kept empty. The ring size (<var>num_slots</var>) should not be assumed to be a power of two.</p>
<p><var>head</var> is the first slot available to userspace;</p>
<p><var>cur</var> is the wakeup point: select/poll will unblock when <var>tail</var> passes <var>cur</var>;</p>
<p><var>tail</var> is the first slot reserved to the kernel.</p>
<p>Slot indexes <i>must</i> only move forward; for convenience, the function</p>
<p><code>nm_ring_next(ring, index)</code></p><p>returns the next index modulo the ring size.</p><p><var>head</var> and <var>cur</var> are only modified by the user program; <var>tail</var> is only modified by the kernel. The kernel only reads/writes the <var>struct netmap_ring</var> slots and buffers during the execution of a netmap-related system call. The only exception are slots (and buffers) in the range <var>tail </var>... <var>head-1</var>, that are explicitly assigned to the kernel.</p> <h3>TRANSMIT RINGS</h3>
<p>On transmit rings, after a <code>netmap</code> system call, slots in the range <var>head </var>... <var>tail-1</var> are available for transmission. User code should fill the slots sequentially and advance <var>head</var> and <var>cur</var> past slots ready to transmit. <var>cur</var> may be moved further ahead if the user code needs more slots before further transmissions (see SCATTER GATHER I/O).</p>
<p>At the next NIOCTXSYNC/select()/poll(), slots up to <var>head-1</var> are pushed to the port, and <var>tail</var> may advance if further slots have become available. Below is an example of the evolution of a TX ring:</p> <pre>    after the syscall, slots between cur and tail are (a)vailable
              head=cur   tail
               |          |
               v          v
     TX  [.....aaaaaaaaaaa.............]

    user creates new packets to (T)ransmit
                head=cur tail
                    |     |
                    v     v
     TX  [.....TTTTTaaaaaa.............]

    NIOCTXSYNC/poll()/select() sends packets and reports new slots
                head=cur      tail
                    |          |
                    v          v
     TX  [..........aaaaaaaaaaa........]</pre> <p><code>select</code>() and <code>poll</code>() will block if there is no space in the ring, i.e.,</p>
<p><code>ring-&gt;cur == ring-&gt;tail</code></p><p>and return when new slots have become available.</p><p>High speed applications may want to amortize the cost of system calls by preparing as many packets as possible before issuing them.</p>
<p>A transmit ring with pending transmissions has</p>
<p><code>ring-&gt;head != ring-&gt;tail + 1 (modulo the ring size).</code></p><p>The function <var>int nm_tx_pending(ring)</var> implements this test.</p><h3>RECEIVE RINGS</h3>
<p>On receive rings, after a <code>netmap</code> system call, the slots in the range <var>head</var>... <var>tail-1</var> contain received packets. User code should process them and advance <var>head</var> and <var>cur</var> past slots it wants to return to the kernel. <var>cur</var> may be moved further ahead if the user code wants to wait for more packets without returning all the previous slots to the kernel.</p>
<p>At the next NIOCRXSYNC/select()/poll(), slots up to <var>head-1</var> are returned to the kernel for further receives, and <var>tail</var> may advance to report new incoming packets.</p>
<p>Below is an example of the evolution of an RX ring:</p> <pre>    after the syscall, there are some (h)eld and some (R)eceived slots
           head  cur     tail
            |     |       |
            v     v       v
     RX  [..hhhhhhRRRRRRRR..........]

    user advances head and cur, releasing some slots and holding others
               head cur  tail
                 |  |     |
                 v  v     v
     RX  [..*****hhhRRRRRR...........]

    NICRXSYNC/poll()/select() recovers slots and reports new packets
               head cur        tail
                 |  |           |
                 v  v           v
     RX  [.......hhhRRRRRRRRRRRR....]</pre> <h2>SLOTS AND PACKET BUFFERS</h2>
<p>Normally, packets should be stored in the netmap-allocated buffers assigned to slots when ports are bound to a file descriptor. One packet is fully contained in a single buffer.</p>
<p>The following flags affect slot and buffer processing:</p>
<dl> 
<dt>NS_BUF_CHANGED</dt> 
<dd><i>must</i> be used when the <var>buf_idx</var> in the slot is changed. This can be used to implement zero-copy forwarding, see ZERO-COPY FORWARDING.</dd> 
<dt>NS_REPORT</dt> 
<dd>reports when this buffer has been transmitted. Normally, <code>netmap</code> notifies transmit completions in batches, hence signals can be delayed indefinitely. This flag helps detect when packets have been sent and a file descriptor can be closed.</dd> 
<dt>NS_FORWARD</dt> 
<dd>When a ring is in 'transparent' mode, packets marked with this flag by the user application are forwarded to the other endpoint at the next system call, thus restoring (in a selective way) the connection between a NIC and the host stack.</dd> 
<dt>NS_NO_LEARN</dt> 
<dd>tells the forwarding code that the source MAC address for this packet must not be used in the learning bridge code.</dd> 
<dt>NS_INDIRECT</dt> 
<dd>indicates that the packet's payload is in a user-supplied buffer whose user virtual address is in the 'ptr' field of the slot. The size can reach 65535 bytes. <p>This is only supported on the transmit ring of <code>VALE</code> ports, and it helps reducing data copies in the interconnection of virtual machines.</p> </dd> 
<dt>NS_MOREFRAG</dt> 
<dd>indicates that the packet continues with subsequent buffers; the last buffer in a packet must have the flag clear.</dd>
</dl> <h2>SCATTER GATHER I/O</h2>
<p>Packets can span multiple slots if the <var>NS_MOREFRAG</var> flag is set in all but the last slot. The maximum length of a chain is 64 buffers. This is normally used with <code>VALE</code> ports when connecting virtual machines, as they generate large TSO segments that are not split unless they reach a physical device.</p>
<p>NOTE: The length field always refers to the individual fragment; there is no place with the total length of a packet.</p>
<p>On receive rings the macro <var>NS_RFRAGS(slot)</var> indicates the remaining number of slots for this packet, including the current one. Slots with a value greater than 1 also have NS_MOREFRAG set.</p> <h2>IOCTLS</h2>
<p><code>netmap</code> uses two ioctls (NIOCTXSYNC, NIOCRXSYNC) for non-blocking I/O. They take no argument. Two more ioctls (NIOCGINFO, NIOCREGIF) are used to query and configure ports, with the following argument:</p> <pre>struct nmreq {
    char      nr_name[IFNAMSIZ]; /* (i) port name                  */
    uint32_t  nr_version;        /* (i) API version                */
    uint32_t  nr_offset;         /* (o) nifp offset in mmap region */
    uint32_t  nr_memsize;        /* (o) size of the mmap region    */
    uint32_t  nr_tx_slots;       /* (i/o) slots in tx rings        */
    uint32_t  nr_rx_slots;       /* (i/o) slots in rx rings        */
    uint16_t  nr_tx_rings;       /* (i/o) number of tx rings       */
    uint16_t  nr_rx_rings;       /* (i/o) number of rx rings       */
    uint16_t  nr_ringid;         /* (i/o) ring(s) we care about    */
    uint16_t  nr_cmd;            /* (i) special command            */
    uint16_t  nr_arg1;           /* (i/o) extra arguments          */
    uint16_t  nr_arg2;           /* (i/o) extra arguments          */
    uint32_t  nr_arg3;           /* (i/o) extra arguments          */
    uint32_t  nr_flags           /* (i/o) open mode                */
    ...
};</pre> <p>A file descriptor obtained through /dev/netmap also supports the ioctl supported by network devices, see netintro(4).</p>
<dl> 
<dt><code>NIOCGINFO</code></dt> 
<dd>returns EINVAL if the named port does not support netmap. Otherwise, it returns 0 and (advisory) information about the port. Note that all the information below can change before the interface is actually put in netmap mode. <dl> 
<dt>nr_memsize</dt> 
<dd>indicates the size of the <code>netmap</code> memory region. NICs in <code>netmap</code> mode all share the same memory region, whereas <code>VALE</code> ports have independent regions for each port.</dd> 
<dt>nr_tx_slots, nr_rx_slots</dt> 
<dd>indicate the size of transmit and receive rings.</dd> 
<dt>nr_tx_rings, nr_rx_rings</dt> 
<dd>indicate the number of transmit and receive rings. Both ring number and sizes may be configured at runtime using interface-specific functions (e.g., <a href="/docs/linux/man/8-ethtool/">ethtool</a>(8) ).</dd> </dl> </dd> 
<dt><code>NIOCREGIF</code></dt> 
<dd>binds the port named in <var>nr_name</var> to the file descriptor. For a physical device this also switches it into <code>netmap</code> mode, disconnecting it from the host stack. Multiple file descriptors can be bound to the same port, with proper synchronization left to the user. <p>The recommended way to bind a file descriptor to a port is to use function <var>nm_open(..)</var> (see LIBRARIES) which parses names to access specific port types and enable features. In the following we document the main features.</p> <p><code>NIOCREGIF can also bind a file descriptor to one endpoint of a</code> <i>netmap pipe</i>, consisting of two netmap ports with a crossover connection. A netmap pipe share the same memory space of the parent port, and is meant to enable configuration where a master process acts as a dispatcher towards slave processes.</p> <p>To enable this function, the nr_arg1 field of the structure can be used as a hint to the kernel to indicate how many pipes we expect to use, and reserve extra space in the memory region.</p> <p>On return, it gives the same info as NIOCGINFO, with nr_ringid and nr_flags indicating the identity of the rings controlled through the file descriptor.</p> <p><var>nr_flags</var> <var>nr_ringid</var> selects which rings are controlled through this file descriptor. Possible values of nr_flags are indicated below, together with the naming schemes that application libraries (such as the <code>nm_open</code> indicated below) can use to indicate the specific set of rings. In the example below, &quot;netmap:foo&quot; is any valid netmap port name.</p> <dl> 
<dt>NR_REG_ALL_NIC netmap:foo</dt> 
<dd>(default) all hardware ring pairs</dd> 
<dt>NR_REG_SW netmap:foo^</dt> 
<dd>the ``host rings'', connecting to the host stack.</dd> 
<dt>NR_REG_NIC_SW netmap:foo+</dt> 
<dd>all hardware rings and the host rings</dd> 
<dt>NR_REG_ONE_NIC netmap:foo-i</dt> 
<dd>only the i-th hardware ring pair, where the number is in nr_ringid;</dd> 
<dt>NR_REG_PIPE_MASTER netmap:foo{i</dt> 
<dd>the master side of the netmap pipe whose identifier (i) is in nr_ringid;</dd> 
<dt>NR_REG_PIPE_SLAVE netmap:foo}i</dt> 
<dd>the slave side of the netmap pipe whose identifier (i) is in nr_ringid. <p>The identifier of a pipe must be thought as part of the pipe name, and does not need to be sequential. On return the pipe will only have a single ring pair with index 0, irrespective of the value of <var>i</var>.</p> </dd> </dl> <p>By default, a <a href="/docs/linux/man/2-poll/">poll</a>(2) or <a href="/docs/linux/man/2-select/">select</a>(2) call pushes out any pending packets on the transmit ring, even if no write events are specified. The feature can be disabled by or-ing <var>NETMAP_NO_TX_POLL</var> to the value written to <var>nr_ringid</var>. When this feature is used, packets are transmitted only on <var>ioctl(NIOCTXSYNC)</var> or <var>select() /</var> <var>poll()</var> are called with a write event (POLLOUT/wfdset) or a full ring.</p> <p>When registering a virtual interface that is dynamically created to a <code>VALE</code> switch, we can specify the desired number of rings (1 by default, and currently up to 16) on it using nr_tx_rings and nr_rx_rings fields.</p> </dd> 
<dt><code>NIOCTXSYNC</code></dt> 
<dd>tells the hardware of new packets to transmit, and updates the number of slots available for transmission.</dd> 
<dt><code>NIOCRXSYNC</code></dt> 
<dd>tells the hardware of consumed packets, and asks for newly available packets.</dd>
</dl> <h2>SELECT, POLL, EPOLL, KQUEUE</h2>
<p><a href="/docs/linux/man/2-select/">select</a>(2) and <a href="/docs/linux/man/2-poll/">poll</a>(2) on a <code>netmap</code> file descriptor process rings as indicated in TRANSMIT RINGS and RECEIVE RINGS, respectively when write (POLLOUT) and read (POLLIN) events are requested. Both block if no slots are available in the ring (<var>ring-&gt;cur == ring-&gt;tail</var>). Depending on the platform, <a href="/docs/linux/man/7-epoll/">epoll</a>(7) and <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) are supported too.</p>
<p>Packets in transmit rings are normally pushed out (and buffers reclaimed) even without requesting write events. Passing the <code>NETMAP_NO_TX_POLL</code> flag to <i>NIOCREGIF</i> disables this feature. By default, receive rings are processed only if read events are requested. Passing the <code>NETMAP_DO_RX_POLL</code> flag to <i>NIOCREGIF updates receive rings even without read events.</i> Note that on <a href="/docs/linux/man/7-epoll/">epoll</a>(7) and <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <code>NETMAP_NO_TX_POLL</code> and <code>NETMAP_DO_RX_POLL</code> only have an effect when some event is posted for the file descriptor.</p> <h2>LIBRARIES</h2>
<p>The <code>netmap</code> API is supposed to be used directly, both because of its simplicity and for efficient integration with applications.</p>
<p>For convenience, the <code>&lt;net/netmap_user.h&gt;</code> header provides a few macros and functions to ease creating a file descriptor and doing I/O with a <code>netmap</code> port. These are loosely modeled after the <a href="/docs/linux/man/3-pcap/">pcap</a>(3) API, to ease porting of libpcap-based applications to <code>netmap</code>. To use these extra functions, programs should</p>
<p><code>#define NETMAP_WITH_LIBS</code></p><p>before</p><p><code>#include &lt;net/netmap_user.h&gt;</code></p>
<p>The following functions are available:</p>
<dl> 
<dt><var>struct nm_desc * nm_open(const char *ifname, const struct nmreq *req, uint64_t flags, const struct nm_desc *arg</var>)</dt> 
<dd>similar to <a href="/docs/linux/man/3-pcap_open_live/">pcap_open_live</a>(3), binds a file descriptor to a port. <dl> 
<dt><var>ifname</var></dt> 
<dd>is a port name, in the form &quot;netmap:PPP&quot; for a NIC and &quot;valeSSS:PPP&quot; for a <code>VALE</code> port.</dd> 
<dt><var>req</var></dt> 
<dd>provides the initial values for the argument to the NIOCREGIF ioctl. The nm_flags and nm_ringid values are overwritten by parsing ifname and flags, and other fields can be overridden through the other two arguments.</dd> 
<dt><var>arg</var></dt> 
<dd>points to a struct nm_desc containing arguments (e.g., from a previously open file descriptor) that should override the defaults. The fields are used as described below</dd> 
<dt><var>flags</var></dt> 
<dd>can be set to a combination of the following flags: <var>NETMAP_NO_TX_POLL</var>, <var>NETMAP_DO_RX_POLL</var> (copied into nr_ringid); <var>NM_OPEN_NO_MMAP</var> (if arg points to the same memory region, avoids the mmap and uses the values from it); <var>NM_OPEN_IFNAME</var> (ignores ifname and uses the values in arg); <var>NM_OPEN_ARG1</var>, <var>NM_OPEN_ARG2</var>, <var>NM_OPEN_ARG3</var> (uses the fields from arg); <var>NM_OPEN_RING_CFG</var> (uses the ring number and sizes from arg).</dd> </dl> </dd> 
<dt><var>int nm_close(struct nm_desc *d</var>)</dt> 
<dd>closes the file descriptor, unmaps memory, frees resources.</dd> 
<dt><var>int nm_inject(struct nm_desc *d, const void *buf, size_t size</var>)</dt> 
<dd>similar to <var>pcap_inject()</var>, pushes a packet to a ring, returns the size of the packet is successful, or 0 on error;</dd> 
<dt><var>int nm_dispatch(struct nm_desc *d, int cnt, nm_cb_t cb, u_char *arg</var>)</dt> 
<dd>similar to <var>pcap_dispatch()</var>, applies a callback to incoming packets</dd> 
<dt><var>u_char * nm_nextpkt(struct nm_desc *d, struct nm_pkthdr *hdr</var>)</dt> 
<dd>similar to <var>pcap_next()</var>, fetches the next packet</dd>
</dl> <h2>SUPPORTED DEVICES</h2>
<p><code>netmap</code> natively supports the following devices:</p>
<p>On FreeBSD: cxgbe(4), em(4), iflib(4) (providing igb, em and lem), ixgbe(4), ixl(4), re(4), vtnet(4).</p>
<p>On Linux e1000, e1000e, i40e, igb, ixgbe, ixgbevf, r8169, virtio_net, vmxnet3.</p>
<p>NICs without native support can still be used in <code>netmap</code> mode through emulation. Performance is inferior to native netmap mode but still significantly higher than various raw socket types (bpf, PF_PACKET, etc.). Note that for slow devices (such as 1 Gbit/s and slower NICs, or several 10 Gbit/s NICs whose hardware is unable to sustain line rate), emulated and native mode will likely have similar or same throughput.</p>
<p>When emulation is in use, packet sniffer programs such as tcpdump could see received packets before they are diverted by netmap. This behaviour is not intentional, being just an artifact of the implementation of emulation. Note that in case the netmap application subsequently moves packets received from the emulated adapter onto the host RX ring, the sniffer will intercept those packets again, since the packets are injected to the host stack as they were received by the network interface.</p>
<p>Emulation is also available for devices with native netmap support, which can be used for testing or performance comparison. The sysctl variable <var>dev.netmap.admode</var> globally controls how netmap mode is implemented.</p> <h2>SYSCTL VARIABLES AND MODULE PARAMETERS</h2>
<p>Some aspects of the operation of <code>netmap</code> and <code>VALE</code> are controlled through sysctl variables on FreeBSD (<i>dev.netmap.*</i>) and module parameters on Linux (<i>/sys/module/netmap/parameters/*</i>):</p>
<dl> 
<dt><var>dev.netmap.admode: 0</var></dt> 
<dd>Controls the use of native or emulated adapter mode. <p>0 uses the best available option;</p> <p>1 forces native mode and fails if not available;</p> <p>2 forces emulated hence never fails.</p> </dd> 
<dt><var>dev.netmap.generic_rings: 1</var></dt> 
<dd>Number of rings used for emulated netmap mode</dd> 
<dt><var>dev.netmap.generic_ringsize: 1024</var></dt> 
<dd>Ring size used for emulated netmap mode</dd> 
<dt><var>dev.netmap.generic_mit: 100000</var></dt> 
<dd>Controls interrupt moderation for emulated mode</dd> 
<dt><var>dev.netmap.fwd: 0</var></dt> 
<dd>Forces NS_FORWARD mode</dd> 
<dt><var>dev.netmap.txsync_retry: 2</var></dt> 
<dd>Number of txsync loops in the <code>VALE</code> flush function</dd> 
<dt><var>dev.netmap.no_pendintr: 1</var></dt> 
<dd>Forces recovery of transmit buffers on system calls</dd> 
<dt><var>dev.netmap.no_timestamp: 0</var></dt> 
<dd>Disables the update of the timestamp in the netmap ring</dd> 
<dt><var>dev.netmap.verbose: 0</var></dt> 
<dd>Verbose kernel messages</dd> 
<dt><var>dev.netmap.buf_num: 163840</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.buf_size: 2048</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.ring_num: 200</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.ring_size: 36864</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.if_num: 100</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.if_size: 1024</var></dt> 
<dd>Sizes and number of objects (netmap_if, netmap_ring, buffers) for the global memory region. The only parameter worth modifying is <var>dev.netmap.buf_num</var> as it impacts the total amount of memory used by netmap.</dd> 
<dt><var>dev.netmap.buf_curr_num: 0</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.buf_curr_size: 0</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.ring_curr_num: 0</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.ring_curr_size: 0</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.if_curr_num: 0</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.if_curr_size: 0</var></dt> 
<dd>Actual values in use.</dd> 
<dt><var>dev.netmap.priv_buf_num: 4098</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.priv_buf_size: 2048</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.priv_ring_num: 4</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.priv_ring_size: 20480</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.priv_if_num: 2</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.netmap.priv_if_size: 1024</var></dt> 
<dd>Sizes and number of objects (netmap_if, netmap_ring, buffers) for private memory regions. A separate memory region is used for each <code>VALE</code> port and each pair of <code>netmap pipes</code>.</dd> 
<dt><var>dev.netmap.bridge_batch: 1024</var></dt> 
<dd>Batch size used when moving packets across a <code>VALE</code> switch. Values above 64 generally guarantee good performance.</dd> 
<dt><var>dev.netmap.ptnet_vnet_hdr: 1</var></dt> 
<dd>Allow ptnet devices to use virtio-net headers</dd>
</dl> <h2>SYSTEM CALLS</h2>
<p><code>netmap</code> uses <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/7-epoll/">epoll</a>(7) and <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2) to wake up processes when significant events occur, and <a href="/docs/linux/man/2-mmap/">mmap</a>(2) to map memory. <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) is used to configure ports and <code>VALE switches</code>.</p>
<p>Applications may need to create threads and bind them to specific cores to improve performance, using standard OS primitives, see pthread(3). In particular, <a href="/docs/linux/man/3-pthread_setaffinity_np/">pthread_setaffinity_np</a>(3) may be of use.</p> <h2>EXAMPLES</h2> <h3>TEST PROGRAMS</h3>
<p><code>netmap</code> comes with a few programs that can be used for testing or simple applications. See the examples/ directory in <code>netmap</code> distributions, or tools/tools/netmap/ directory in FreeBSD distributions.</p>
<p>pkt-gen(8) is a general purpose traffic source/sink.</p>
<p>As an example</p>
<p><code>pkt-gen -i ix0 -f tx -l 60</code></p><p>can generate an infinite stream of minimum size packets, and</p><p><code>pkt-gen -i ix0 -f rx</code></p><p>is a traffic sink. Both print traffic statistics, to help monitor how the system performs.</p><p>pkt-gen(8) has many options can be uses to set packet sizes, addresses, rates, and use multiple send/receive threads and cores.</p>
<p>bridge(4) is another test program which interconnects two <code>netmap</code> ports. It can be used for transparent forwarding between interfaces, as in</p>
<p><code>bridge -i netmap:ix0 -i netmap:ix1</code></p><p>or even connect the NIC to the host stack using netmap</p><p><code>bridge -i netmap:ix0</code></p> <h3>USING THE NATIVE API</h3>
<p>The following code implements a traffic generator</p>
 <pre>#include &lt;net/netmap_user.h&gt;
...
void sender(void)
{
    struct netmap_if *nifp;
    struct netmap_ring *ring;
    struct nmreq nmr;
    struct pollfd fds;

    fd = open(&quot;/dev/netmap&quot;, O_RDWR);
    bzero(&amp;nmr, sizeof(nmr));
    strcpy(nmr.nr_name, &quot;ix0&quot;);
    nmr.nm_version = NETMAP_API;
    ioctl(fd, NIOCREGIF, &amp;nmr);
    p = mmap(0, nmr.nr_memsize, fd);
    nifp = NETMAP_IF(p, nmr.nr_offset);
    ring = NETMAP_TXRING(nifp, 0);
    fds.fd = fd;
    fds.events = POLLOUT;
    for (;;) {
	poll(&amp;fds, 1, -1);
	while (!nm_ring_empty(ring)) {
	    i = ring-&gt;cur;
	    buf = NETMAP_BUF(ring, ring-&gt;slot[i].buf_index);
	    ... prepare packet in buf ...
	    ring-&gt;slot[i].len = ... packet length ...
	    ring-&gt;head = ring-&gt;cur = nm_ring_next(ring, i);
	}
    }
}</pre> <h3>HELPER FUNCTIONS</h3>
<p>A simple receiver can be implemented using the helper functions</p> <pre>#define NETMAP_WITH_LIBS
#include &lt;net/netmap_user.h&gt;
...
void receiver(void)
{
    struct nm_desc *d;
    struct pollfd fds;
    u_char *buf;
    struct nm_pkthdr h;
    ...
    d = nm_open(&quot;netmap:ix0&quot;, NULL, 0, 0);
    fds.fd = NETMAP_FD(d);
    fds.events = POLLIN;
    for (;;) {
	poll(&amp;fds, 1, -1);
        while ( (buf = nm_nextpkt(d, &amp;h)) )
	    consume_pkt(buf, h-&gt;len);
    }
    nm_close(d);
}</pre> <h3>ZERO-COPY FORWARDING</h3>
<p>Since physical interfaces share the same memory region, it is possible to do packet forwarding between ports swapping buffers. The buffer from the transmit ring is used to replenish the receive ring:</p> <pre>    uint32_t tmp;
    struct netmap_slot *src, *dst;
    ...
    src = &amp;src_ring-&gt;slot[rxr-&gt;cur];
    dst = &amp;dst_ring-&gt;slot[txr-&gt;cur];
    tmp = dst-&gt;buf_idx;
    dst-&gt;buf_idx = src-&gt;buf_idx;
    dst-&gt;len = src-&gt;len;
    dst-&gt;flags = NS_BUF_CHANGED;
    src-&gt;buf_idx = tmp;
    src-&gt;flags = NS_BUF_CHANGED;
    rxr-&gt;head = rxr-&gt;cur = nm_ring_next(rxr, rxr-&gt;cur);
    txr-&gt;head = txr-&gt;cur = nm_ring_next(txr, txr-&gt;cur);
    ...</pre> <h3>ACCESSING THE HOST STACK</h3>
<p>The host stack is for all practical purposes just a regular ring pair, which you can access with the netmap API (e.g., with</p>
<p><code>nm_open(&quot;netmap:eth0^&quot;, ...</code></p><p>); All packets that the host would send to an interface in <code>netmap</code> mode end up into the RX ring, whereas all packets queued to the TX ring are send up to the host stack.</p><h3>VALE SWITCH</h3>
<p>A simple way to test the performance of a <code>VALE</code> switch is to attach a sender and a receiver to it, e.g., running the following in two different terminals:</p>
<p><code>pkt-gen -i vale1:a -f rx # receiver</code></p>
<p><code>pkt-gen -i vale1:b -f tx # sender</code></p><p>The same example can be used to test netmap pipes, by simply changing port names, e.g.,</p><p><code>pkt-gen -i vale2:x{3 -f rx # receiver on the master side</code></p>
<p><code>pkt-gen -i vale2:x}3 -f tx # sender on the slave side</code></p>
<p>The following command attaches an interface and the host stack to a switch:</p>
<p><code>valectl -h vale2:em0</code></p><p>Other <code>netmap</code> clients attached to the same switch can now communicate with the network card or the host.</p><h2>SEE ALSO</h2>
<p>vale(4), valectl(8), <a href="/docs/linux/man/8-bridge/">bridge</a>(8), lb(8), nmreplay(8), pkt-gen(8)</p>
<p>http://info.iet.unipi.it/~luigi/netmap/</p>
<p>Luigi Rizzo, Revisiting network I/O APIs: the netmap framework, Communications of the ACM, 55 (3), pp.45-51, March 2012</p>
<p>Luigi Rizzo, netmap: a novel framework for fast packet I/O, Usenix ATC'12, June 2012, Boston</p>
<p>Luigi Rizzo, Giuseppe Lettieri, VALE, a switched ethernet for virtual machines, ACM CoNEXT'12, December 2012, Nice</p>
<p>Luigi Rizzo, Giuseppe Lettieri, Vincenzo Maffione, Speeding up packet I/O in virtual machines, ACM/IEEE ANCS'13, October 2013, San Jose</p> <h2>AUTHORS</h2>
<p>The <code>netmap</code> framework has been originally designed and implemented at the Universita` di Pisa in 2011 by Luigi Rizzo, and further extended with help from Matteo Landi, Gaetano Catalli, Giuseppe Lettieri, and Vincenzo Maffione.</p>
<p><code>netmap</code> and <code>VALE</code> have been funded by the European Commission within FP7 Projects CHANGE (257422) and OPENLAB (287581).</p> <h2>CAVEATS</h2>
<p>No matter how fast the CPU and OS are, achieving line rate on 10G and faster interfaces requires hardware with sufficient performance. Several NICs are unable to sustain line rate with small packet sizes. Insufficient PCIe or memory bandwidth can also cause reduced performance.</p>
<p>Another frequent reason for low performance is the use of flow control on the link: a slow receiver can limit the transmit speed. Be sure to disable flow control when running high speed experiments.</p> <h3>SPECIAL NIC FEATURES</h3>
<p><code>netmap</code> is orthogonal to some NIC features such as multiqueue, schedulers, packet filters.</p>
<p>Multiple transmit and receive rings are supported natively and can be configured with ordinary OS tools, such as <a href="/docs/linux/man/8-ethtool/">ethtool</a>(8) or device-specific sysctl variables. The same goes for Receive Packet Steering (RPS) and filtering of incoming traffic.</p>
<p><code>netmap</code> <i>does not use</i> features such as <i>checksum offloading</i>, <i>TCP segmentation offloading</i>, <i>encryption</i>, <i>VLAN encapsulation/decapsulation</i>, etc. When using netmap to exchange packets with the host stack, make sure to disable these features.</p>

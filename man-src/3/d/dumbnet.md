---
title: "dumbnet(3)"
name: "dumbnet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dumbnet/"
description: "dumbnet – dumb networking library"
---

<p><code>dumbnet</code> – dumb networking library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dumbnet.h&gt;</code></pre><h3>Network addressing</h3><pre><code>int
addr_cmp(const struct addr *a, const struct addr *b);
int
addr_bcast(const struct addr *a, struct addr *b);
int
addr_net(const struct addr *a, struct addr *b);
char *
addr_ntop(const struct addr *src, char *dst, size_t size);
int
addr_pton(const char *src, struct addr *dst);
char *
addr_ntoa(const struct addr *a);
int
addr_aton(const char *src, struct addr *dst);
int
addr_ntos(const struct addr *a, struct sockaddr *sa);
int
addr_ston(const struct sockaddr *sa, struct addr *a);
int
addr_btos(uint16_t bits, struct sockaddr *sa);
int
addr_stob(const struct sockaddr *sa, uint16_t *bits);
int
addr_btom(uint16_t bits, void *mask, size_t size);
int
addr_mtob(const void *mask, size_t size, uint16_t *bits);</code></pre><h3>Address Resolution Protocol</h3><pre><code>typedef int
(*arp_handler)(const struct arp_entry *entry, void *arg);
arp_t *
arp_open(void);
int
arp_add(arp_t *a, const struct arp_entry *entry);
int
arp_delete(arp_t *a, const struct arp_entry *entry);
int
arp_get(arp_t *a, struct arp_entry *entry);
int
arp_loop(arp_t *a, arp_handler callback, void *arg);
arp_t *
arp_close(arp_t *a);</code></pre><h3>Binary buffers</h3><pre><code>blob_t *
blob_new(void);
int
blob_read(blob_t *b, void *buf, int len);
int
blob_write(blob_t *b, const void *buf, int len);
int
blob_seek(blob_t *b, int off, int whence);
int
blob_index(blob_t *b, const void *buf, int len);
int
blob_rindex(blob_t *b, const void *buf, int len);
int
blob_pack(blob_t *b, const void *fmt, ...);
int
blob_unpack(blob_t *b, const void *fmt, ...);
int
blob_print(blob_t *b, char *style, int len);
blob_t *
blob_free(blob_t *b);</code></pre><h3>Ethernet</h3><pre><code>eth_t *
eth_open(const char *device);
int
eth_get(eth_t *e, eth_addr_t *ea);
int
eth_set(eth_t *e, const eth_addr_t *ea);
ssize_t
eth_send(eth_t *e, const void *buf, size_t len);
eth_t *
eth_close(eth_t *e);</code></pre><h3>Firewalling</h3><pre><code>typedef int
(*fw_handler)(const struct fw_rule *rule, void *arg);
fw_t *
fw_open(void);
int
fw_add(fw_t *f, const struct fw_rule *rule);
int
fw_delete(fw_t *f, const struct fw_rule *rule);
int
fw_loop(fw_t *f, fw_handler callback, void *arg);
fw_t *
fw_close(fw_t *f);</code></pre><h3>Network interfaces</h3><pre><code>typedef int
(*intf_handler)(const struct intf_entry *entry, void *arg);
intf_t *
intf_open(void);
int
intf_get(intf_t *i, struct intf_entry *entry);
int
intf_get_src(intf_t *i, struct intf_entry *entry, struct addr *src);
int
intf_get_dst(intf_t *i, struct intf_entry *entry, struct addr *dst);
int
intf_set(intf_t *i, const struct intf_entry *entry);
int
intf_loop(intf_t *i, intf_handler callback, void *arg);
intf_t *
intf_close(intf_t *i);</code></pre><h3>Internet Protocol</h3><pre><code>ip_t *
ip_open(void);
ssize_t
ip_add_option(void *buf, size_t len, int proto, const void *optbuf, size_t optlen);
void
ip_checksum(void *buf, size_t len);
ssize_t
ip_send(ip_t *i, const void *buf, size_t len);
ip_t *
ip_close(ip_t *i);</code></pre><h3>Internet Protocol Version 6</h3><pre><code>void
ip6_checksum(void *buf, size_t len);</code></pre><h3>Random number generation</h3><pre><code>rand_t *
rand_open(void);
int
rand_get(rand_t *r, void *buf, size_t len);
int
rand_set(rand_t *r, const void *seed, size_t len);
int
rand_add(rand_t *r, const void *buf, size_t len);
uint8_t
rand_uint8(rand_t *r);
uint16_t
rand_uint16(rand_t *r);
uint32_t
rand_uint32(rand_t *r);
int
rand_shuffle(rand_t *r, void *base, size_t nmemb, size_t size);
rand_t *
rand_close(rand_t *r);</code></pre><h3>Routing</h3><pre><code>typedef int
(*route_handler)(const struct route_entry *entry, void *arg);
route_t *
route_open(void);
int
route_add(route_t *r, const struct route_entry *entry);
int
route_delete(route_t *r, const struct route_entry *entry);
int
route_get(route_t *r, struct route_entry *entry);
int
route_loop(route_t *r, route_handler callback, void *arg);
route_t *
route_close(route_t *r);</code></pre><h3>Tunnel interface</h3><pre><code>tun_t *
tun_open(struct addr *src, struct addr *dst, int mtu);
int
tun_fileno(tun_t *t);
const char *
tun_name(tun_t *t);
ssize_t
tun_send(tun_t *t, const void *buf, size_t size);
ssize_t
tun_recv(tun_t *t, void *buf, size_t size);
tun_t *
tun_close(tun_t *t);</code></pre><h2>DESCRIPTION</h2>
<p><code>dumbnet</code> provides a simplified, portable interface to several low-level networking routines, including network address manipulation, kernel <a href="/docs/linux/man/4-arp/">arp</a>(4) cache and <a href="/docs/linux/man/4-route/">route</a>(4) table lookup and manipulation, network firewalling, network interface lookup and manipulation, and raw IP packet and Ethernet frame transmission. It is intended to complement the functionality provided by <a href="/docs/linux/man/3-pcap/">pcap</a>(3).</p>
<p>In addition, <code>dumbnet</code> also provides platform-independent definitions of various network protocol formats and values for portable low-level network programming, as well as a simple binary buffer handling API.</p> <h3>Network addressing</h3>
<p>Network addresses are described by the following structure:</p> <pre>struct addr {
	uint16_t		addr_type;
	uint16_t		addr_bits;
	union {
		eth_addr_t	__eth;
		ip_addr_t	__ip;
		ip6_addr_t	__ip6;

		uint8_t		__data8[16];
		uint16_t	__data16[8];
		uint32_t	__data32[4];
	} __addr_u;
};
#define addr_eth	__addr_u.__eth
#define addr_ip		__addr_u.__ip
#define addr_ip6	__addr_u.__ip6
#define addr_data8	__addr_u.__data8
#define addr_data16	__addr_u.__data16
#define addr_data32	__addr_u.__data32</pre> <p>The following values are defined for <var>addr_type</var>:</p> <pre>#define ADDR_TYPE_NONE		0	/* No address set */
#define	ADDR_TYPE_ETH		1	/* Ethernet */
#define	ADDR_TYPE_IP		2	/* Internet Protocol v4 */
#define	ADDR_TYPE_IP6		3	/* Internet Protocol v6 */</pre> <p>The field <var>addr_bits</var> denotes the length of the network mask in bits.</p>
<p><code>addr_cmp</code>() compares network addresses <var>a</var> and <var>b</var>, returning an integer less than, equal to, or greater than zero if <var>a</var> is found, respectively, to be less than, equal to, or greater than <var>b</var>. Both addresses must be of the same address type.</p>
<p><code>addr_bcast</code>() computes the broadcast address for the network specified in <var>a</var> and writes it into <var>b</var>.</p>
<p><code>addr_net</code>() computes the network address for the network specified in <var>a</var> and writes it into <var>b</var>.</p>
<p><code>addr_ntop</code>() converts an address from network format to a string.</p>
<p><code>addr_pton</code>() converts an address from a string to network format.</p>
<p><code>addr_ntoa</code>() converts an address from network format to a string, returning a pointer to the result in static memory.</p>
<p><code>addr_aton</code>() is a synonym for <code>addr_pton</code>().</p>
<p><code>addr_ntos</code>() converts an address from network format to the appropriate struct sockaddr.</p>
<p><code>addr_ston</code>() converts an address from a struct sockaddr to network format.</p>
<p><code>addr_btos</code>() converts a network mask length to a network mask specified as a struct sockaddr.</p>
<p><code>addr_stob</code>() converts a network mask specified in a struct sockaddr to a network mask length.</p>
<p><code>addr_btom</code>() converts a network mask length to a network mask in network byte order.</p>
<p><code>addr_mtob</code>() converts a network mask in network byte order to a network mask length.</p> <h3>Address Resolution Protocol</h3>
<p>ARP cache entries are described by the following structure:</p> <pre>struct arp_entry {
	struct addr	arp_pa;		/* protocol address */
	struct addr	arp_ha;		/* hardware address */
};</pre> <p><code>arp_open</code>() is used to obtain a handle to access the kernel <a href="/docs/linux/man/4-arp/">arp</a>(4) cache.</p>
<p><code>arp_add</code>() adds a new ARP <var>entry</var>.</p>
<p><code>arp_delete</code>() deletes the ARP <var>entry</var> for the protocol address specified by <var>arp_pa</var>.</p>
<p><code>arp_get</code>() retrieves the ARP <var>entry</var> for the protocol address specified by <var>arp_pa</var>.</p>
<p><code>arp_loop</code>() iterates over the kernel <a href="/docs/linux/man/4-arp/">arp</a>(4) cache, invoking the specified <var>callback</var> with each <var>entry</var> and the context <var>arg</var> passed to <code>arp_loop</code>().</p>
<p><code>arp_close</code>() closes the specified handle.</p> <h3>Binary buffers</h3>
<p>Binary buffers are described by the following structure:</p> <pre>typedef struct blob {
	u_char		*base;		/* start of data */
	int		 off;		/* offset into data */
	int		 end;		/* end of data */
	int		 size;		/* size of allocation */
} blob_t;</pre> <p><code>blob_new</code>() is used to allocate a new dynamic binary buffer, returning NULL on failure.</p>
<p><code>blob_read</code>() reads <var>len</var> bytes from the current offset in blob <var>b</var> into <var>buf</var>, returning the total number of bytes read, or -1 on failure.</p>
<p><code>blob_write</code>() writes <var>len</var> bytes from <var>buf</var> to blob <var>b</var>, advancing the current offset. It returns the number of bytes written, or -1 on failure.</p>
<p><code>blob_seek</code>() repositions the offset within blob <var>b</var> to <var>off</var>, according to the directive <var>whence</var> (see <a href="/docs/linux/man/2-lseek/">lseek</a>(2) for details), returning the new absolute offset, or -1 on failure.</p>
<p><code>blob_index</code>() returns the offset of the first occurrence in blob <var>b</var> of the specified <var>buf</var> of length <var>len</var>, or -1 on failure.</p>
<p><code>blob_rindex</code>() returns the offset of the last occurrence in blob <var>b</var> of the specified <var>buf</var> of length <var>len</var>, or -1 on failure.</p>
<p><code>blob_pack</code>() converts and writes, and <code>blob_unpack</code>() reads and converts data in blob <var>b</var> according to the given format <var>fmt</var> as described below, returning 0 on success, and -1 on failure.</p>
<p>The format string is composed of zero or more directives: ordinary characters (not <code>%</code> ), which are copied to / read from the blob, and conversion specifications, each of which results in reading / writing zero or more subsequent arguments.</p>
<p>Each conversion specification is introduced by the character <code>%</code>, and may be prefixed by length specifier. The arguments must correspond properly (after type promotion) with the length and conversion specifiers.</p>
<p>The length specifier is either a a decimal digit string specifying the length of the following argument, or the literal character <code>*</code> indicating that the length should be read from an integer argument for the argument following it.</p>
<p>The conversion specifiers and their meanings are:</p>
<dl> 
<dt><code>D</code></dt> 
<dd>An unsigned 32-bit integer in network byte order.</dd> 
<dt><code>H</code></dt> 
<dd>An unsigned 16-bit integer in network byte order.</dd> 
<dt><code>b</code></dt> 
<dd>A binary buffer (length specifier required).</dd> 
<dt><code>c</code></dt> 
<dd>An unsigned character.</dd> 
<dt><code>d</code></dt> 
<dd>An unsigned 32-bit integer in host byte order.</dd> 
<dt><code>h</code></dt> 
<dd>An unsigned 16-bit integer in host byte order.</dd> 
<dt><code>s</code></dt> 
<dd>A C-style null-terminated string, whose maximum length must be specified when unpacking.</dd>
</dl>
<p>Custom conversion routines and their specifiers may be registered via <code>blob_register_pack</code>(), currently undocumented.</p>
<p><code>blob_print</code>() prints <var>len</var> bytes of the contents of blob <var>b</var> from the current offset in the specified <var>style</var>; currently only “hexl” is available.</p>
<p><code>blob_free</code>() deallocates the memory associated with blob <var>b</var> and returns NULL.</p> <h3>Ethernet</h3>
<p><code>eth_open</code>() is used to obtain a handle to transmit raw Ethernet frames via the specified network <var>device</var>.</p>
<p><code>eth_get</code>() retrieves the hardware MAC address for the interface specified by <var>e</var>.</p>
<p><code>eth_set</code>() configures the hardware MAC address for the interface specified by <var>e</var>.</p>
<p><code>eth_send</code>() transmits <var>len</var> bytes of the Ethernet frame pointed to by <var>buf</var>.</p>
<p><code>eth_close</code>() closes the specified handle.</p> <h3>Firewalling</h3>
<p>Firewall rules are described by the following structure:</p> <pre>struct fw_rule {
	char		fw_device[INTF_NAME_LEN]; /* interface name */
	uint8_t		fw_op;			  /* operation */
	uint8_t		fw_dir;			  /* direction */
	uint8_t		fw_proto;		  /* IP protocol */
	struct addr	fw_src;			  /* src address / net */
	struct addr	fw_dst;			  /* dst address / net */
	uint16_t	fw_sport[2];		  /* range / ICMP type */
	uint16_t	fw_dport[2];		  /* range / ICMP code */
};</pre> <p>The following values are defined for <var>fw_op</var>:</p> <pre>#define FW_OP_ALLOW	1
#define FW_OP_BLOCK	2</pre> <p>The following values are defined for <var>fw_dir</var>:</p> <pre>#define FW_DIR_IN	1
#define FW_DIR_OUT	2</pre> <p><code>fw_open</code>() is used to obtain a handle to access the local network firewall configuration.</p>
<p><code>fw_add</code>() adds the specified firewall <var>rule</var>.</p>
<p><code>fw_delete</code>() deletes the specified firewall <var>rule</var>.</p>
<p><code>fw_loop</code>() iterates over the active firewall ruleset, invoking the specified <var>callback</var> with each <var>rule</var> and the context <var>arg</var> passed to <code>fw_loop</code>().</p>
<p><code>fw_close</code>() closes the specified handle.</p> <h3>Network interfaces</h3>
<p>Network interface information is described by the following structure:</p> <pre>#define INTF_NAME_LEN	16

struct intf_entry {
	u_int		intf_len;		    /* length of entry */
	char		intf_name[INTF_NAME_LEN];   /* interface name */
	u_short		intf_type;		    /* interface type (r/o) */
	u_short		intf_flags;		    /* interface flags */
	u_int		intf_mtu;		    /* interface MTU */
	struct addr	intf_addr;		    /* interface address */
	struct addr	intf_dst_addr;		    /* point-to-point dst */
	struct addr	intf_link_addr;		    /* link-layer address */
	u_int		intf_alias_num;		    /* number of aliases */
	struct addr	intf_alias_addrs __flexarr; /* array of aliases */
};</pre> <p>The following bitmask values are defined for <var>intf_type</var>:</p> <pre>#define INTF_TYPE_OTHER		1	/* other */
#define INTF_TYPE_ETH		6	/* Ethernet */
#define INTF_TYPE_LOOPBACK	24	/* software loopback */
#define INTF_TYPE_TUN		53	/* proprietary virtual/internal */</pre> <p>The following bitmask values are defined for <var>intf_flags</var>:</p> <pre>#define INTF_FLAG_UP		0x01	/* enable interface */
#define INTF_FLAG_LOOPBACK	0x02	/* is a loopback net (r/o) */
#define INTF_FLAG_POINTOPOINT	0x04	/* point-to-point link (r/o) */
#define INTF_FLAG_NOARP		0x08	/* disable ARP */
#define INTF_FLAG_BROADCAST	0x10	/* supports broadcast (r/o) */
#define INTF_FLAG_MULTICAST	0x20	/* supports multicast (r/o) */</pre> <p><code>intf_open</code>() is used to obtain a handle to access the network interface configuration.</p>
<p><code>intf_get</code>() retrieves an interface configuration <var>entry</var>, keyed on <var>intf_name</var>. For all <code>intf_get</code>() functions, <var>intf_len</var> should be set to the size of the buffer pointed to by <var>entry</var> (usually sizeof(struct intf_entry), but should be larger to accommodate any interface alias addresses.</p>
<p><code>intf_get_src</code>() retrieves the configuration for the interface whose primary address matches the specified <var>src</var>.</p>
<p><code>intf_get_dst</code>() retrieves the configuration for the best interface with which to reach the specified <var>dst</var>.</p>
<p><code>intf_set</code>() sets the interface configuration <var>entry</var>.</p>
<p><code>intf_loop</code>() iterates over all network interfaces, invoking the specified <var>callback</var> with each interface configuration <var>entry</var> and the context <var>arg</var> passed to <code>intf_loop</code>().</p>
<p><code>intf_close</code>() closes the specified handle.</p> <h3>Internet Protocol</h3>
<p><code>ip_open</code>() is used to obtain a handle to transmit raw IP packets, routed by the kernel.</p>
<p><code>ip_add_option</code>() adds the header option for the protocol <var>proto</var> specified by <var>optbuf</var> of length <var>optlen</var> and appends it to the appropriate header of the IP packet contained in <var>buf</var> of size <var>len</var>, shifting any existing payload and adding NOPs to pad the option to a word boundary if necessary.</p>
<p><code>ip_checksum</code>() sets the IP checksum and any appropriate transport protocol checksum for the IP packet pointed to by <var>buf</var> of length <var>len</var>.</p>
<p><code>ip_send</code>() transmits <var>len</var> bytes of the IP packet pointed to by <var>buf</var>.</p>
<p><code>ip_close</code>() closes the specified handle.</p> <h3>Internet Protocol Version 6</h3>
<p><code>ip6_checksum</code>() sets the appropriate transport protocol checksum for the IPv6 packet pointed to by <var>buf</var> of length <var>len</var>.</p> <h3>Random number generation</h3>
<p><code>rand_open</code>() is used to obtain a handle for fast, cryptographically strong pseudo-random number generation. The starting seed is derived from the system random data source device (if one exists), or from the current time and random stack contents.</p>
<p><code>rand_set</code>() re-initializes the PRNG to start from a known <var>seed</var> value, useful in generating repeatable sequences.</p>
<p><code>rand_get</code>() writes <var>len</var> random bytes into <var>buf</var>.</p>
<p><code>rand_add</code>() adds <var>len</var> bytes of entropy data from <var>buf</var> into the random mix.</p>
<p><code>rand_uint8</code>(), <code>rand_uint16</code>(), and <code>rand_uint32</code>() return 8, 16, and 32-bit unsigned random values, respectively.</p>
<p><code>rand_shuffle</code>() randomly shuffles an array of <var>nmemb</var> elements of <var>size</var> bytes, starting at <var>base</var>.</p>
<p><code>rand_close</code>() closes the specified handle.</p> <h3>Routing</h3>
<p>Routing table entries are described by the following structure:</p> <pre>struct route_entry {
	struct addr	route_dst;	/* destination address */
	struct addr	route_gw;	/* gateway address */
};</pre> <p><code>route_open</code>() is used to obtain a handle to access the kernel <a href="/docs/linux/man/4-route/">route</a>(4) table.</p>
<p><code>route_add</code>() adds a new routing table <var>entry</var>.</p>
<p><code>route_delete</code>() deletes the routing table <var>entry</var> for the destination prefix specified by <var>route_dst</var>.</p>
<p><code>route_get</code>() retrieves the routing table <var>entry</var> for the destination prefix specified by <var>route_dst</var>.</p>
<p><code>route_loop</code>() iterates over the kernel <a href="/docs/linux/man/4-route/">route</a>(4) table, invoking the specified <var>callback</var> with each <var>entry</var> and the context <var>arg</var> passed to <code>route_loop</code>().</p>
<p><code>route_close</code>() closes the specified handle.</p> <h3>Tunnel interface</h3>
<p><code>tun_open</code>() is used to obtain a handle to a network tunnel interface, to which IP packets destined for <var>dst</var> are delivered (with source addresses rewritten to <var>src</var> ), where they may be read by a userland process and processed as desired. IP packets written back to the handle are injected into the kernel networking subsystem.</p>
<p><code>tun_fileno</code>() returns a file descriptor associated with the tunnel handle, suitable for <a href="/docs/linux/man/2-select/">select</a>(2).</p>
<p><code>tun_name</code>() returns a pointer to the tunnel interface name.</p>
<p><code>tun_send</code>() submits a packet to the kernel networking subsystem for delivery.</p>
<p><code>tun_recv</code>() reads the next packet delivered to the tunnel interface.</p>
<p><code>tun_close</code>() closes the specified handle.</p> <h2>RETURN VALUES</h2>
<p><code>addr_ntop</code>() returns a pointer to the <var>dst</var> argument, or NULL on failure.</p>
<p><code>addr_ntoa</code>() returns a pointer to a static memory area containing the printable address, or NULL on failure.</p>
<p><code>arp_open</code>(), <code>eth_open</code>(), <code>fw_open</code>(), <code>intf_open</code>(), <code>ip_open</code>(), <code>rand_open</code>(), and <code>route_open</code>() return a valid handle on success, or NULL on failure.</p>
<p><code>arp_close</code>(), <code>eth_close</code>(), <code>fw_close</code>(), <code>intf_close</code>(), <code>ip_close</code>(), <code>rand_close</code>(), and <code>route_close</code>() always return NULL.</p>
<p><code>eth_send</code>() and <code>ip_send</code>() return the length of the datagram successfully sent, or -1 on failure.</p>
<p><code>arp_loop</code>(), <code>fw_loop</code>(), <code>intf_loop</code>(), and <code>route_loop</code>() return the status of their <var>callback</var> routines. Any non-zero return from a <var>callback</var> will cause the loop to exit immediately.</p>
<p><code>ip_add_option</code>() returns the length of the inserted option (which may have been padded with NOPs for memory alignment) or -1 on failure.</p>
<p><code>rand_uint8</code>(), <code>rand_uint16</code>(), and <code>rand_uint32</code>() return 8, 16, and 32-bit unsigned random values, respectively.</p>
<p>All other <code>dumbnet</code> routines return 0 on success, or -1 on failure.</p> <h2>COMPATIBILITY</h2>
<p>The library was originally named dnet but was renamed to dumbnet due to a conflict with the DECnet library. This decision affects not only the filename of the shared library, but also the header file names and the library's SONAME tag, which means that software built on a non-Debian-derived distribution will not run with this library and recompiling the software will only work if some adjustments to header include directives and compiler/linker flags are made.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-pcap/">pcap</a>(3)</p> <h2>AUTHORS</h2>
<p>Dug Song ⟨dugsong@monkey.org⟩ <br/> Oliver Falk ⟨oliver@linux-kernel.at⟩</p>

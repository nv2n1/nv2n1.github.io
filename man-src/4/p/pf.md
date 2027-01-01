---
title: "pf(4)"
name: "pf"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pf/"
description: "pf – packet filter"
---

<p><code>pf</code> – packet filter</p> <h2>SYNOPSIS</h2>
<pre><code>device pf
options PF_DEFAULT_TO_DROP</code></pre><h2>DESCRIPTION</h2>
<p>Packet filtering takes place in the kernel. A pseudo-device, /dev/pf, allows userland processes to control the behavior of the packet filter through an <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) interface. There are commands to enable and disable the filter, load rulesets, add and remove individual rules or state table entries, and retrieve statistics. The most commonly used functions are covered by pfctl(8).</p>
<p>Manipulations like loading a ruleset that involve more than a single <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) call require a so-called <i>ticket</i>, which prevents the occurrence of multiple concurrent manipulations.</p>
<p>Fields of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) parameter structures that refer to packet data (like addresses and ports) are generally expected in network byte-order.</p>
<p>Rules and address tables are contained in so-called <i>anchors</i>. When servicing an <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) request, if the anchor field of the argument structure is empty, the kernel will use the default anchor (i.e., the main ruleset) in operations. Anchors are specified by name and may be nested, with components separated by ‘/’ characters, similar to how file system hierarchies are laid out. The final component of the anchor path is the anchor under which operations will be performed.</p> <h2>SYSCTL VARIABLES AND LOADER TUNABLES</h2>
<p>The following loader(8) tunables are available.</p>
<dl> 
<dt><var>net.pf.states_hashsize</var></dt> 
<dd>Size of hash tables that store states. Should be power of 2. Default value is 131072.</dd> 
<dt><var>net.pf.source_nodes_hashsize</var></dt> 
<dd>Size of hash table that store source nodes. Should be power of 2. Default value is 32768.</dd>
</dl>
<p>Read only <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables with matching names are provided to obtain current values at runtime.</p> <h2>KERNEL OPTIONS</h2>
<p>The following options in the kernel configuration file are related to <code>pf</code> operation:</p>

<dl> 
<dt><code>PF_DEFAULT_TO_DROP</code></dt> 
<dd>Change default policy to drop by default</dd>
</dl> <h2>IOCTL INTERFACE</h2>
<p><code>pf</code> supports the following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands, available through ⟨net/pfvar.h⟩:</p>
<dl> 
<dt><code>DIOCSTART</code></dt> 
<dd>Start the packet filter.</dd> 
<dt><code>DIOCSTOP</code></dt> 
<dd>Stop the packet filter.</dd> 
<dt><code>DIOCSTARTALTQ</code></dt> 
<dd>Start the ALTQ bandwidth control system (see altq(9)).</dd> 
<dt><code>DIOCSTOPALTQ</code></dt> 
<dd>Stop the ALTQ bandwidth control system.</dd> 
<dt><code>DIOCBEGINADDRS</code> <var>struct pfioc_pooladdr *pp</var></dt> 
<dd> <pre>struct pfioc_pooladdr {
	u_int32_t		action;
	u_int32_t		ticket;
	u_int32_t		nr;
	u_int32_t		r_num;
	u_int8_t		r_action;
	u_int8_t		r_last;
	u_int8_t		af;
	char			anchor[MAXPATHLEN];
	struct pf_pooladdr	addr;
};</pre> <p>Clear the buffer address pool and get a <var>ticket</var> for subsequent <code>DIOCADDADDR</code>, <code>DIOCADDRULE</code>, and <code>DIOCCHANGERULE</code> calls.</p> </dd> 
<dt><code>DIOCADDADDR</code> <var>struct pfioc_pooladdr *pp</var></dt> 
<dd> <p>Add the pool address <var>addr</var> to the buffer address pool to be used in the following <code>DIOCADDRULE</code> or <code>DIOCCHANGERULE</code> call. All other members of the structure are ignored.</p> </dd> 
<dt><code>DIOCADDRULE</code> <var>struct pfioc_rule *pr</var></dt> 
<dd> <pre>struct pfioc_rule {
	u_int32_t	action;
	u_int32_t	ticket;
	u_int32_t	pool_ticket;
	u_int32_t	nr;
	char		anchor[MAXPATHLEN];
	char		anchor_call[MAXPATHLEN];
	struct pf_rule	rule;
};</pre> <p>Add <var>rule</var> at the end of the inactive ruleset. This call requires a <var>ticket</var> obtained through a preceding <code>DIOCXBEGIN</code> call and a <var>pool_ticket</var> obtained through a <code>DIOCBEGINADDRS</code> call. <code>DIOCADDADDR</code> must also be called if any pool addresses are required. The optional <var>anchor</var> name indicates the anchor in which to append the rule. <var>nr</var> and <var>action</var> are ignored.</p> </dd> 
<dt><code>DIOCADDALTQ</code> <var>struct pfioc_altq *pa</var></dt> 
<dd>Add an ALTQ discipline or queue. <pre>struct pfioc_altq {
	u_int32_t	action;
	u_int32_t	ticket;
	u_int32_t	nr;
	struct pf_altq  altq;
};</pre> </dd> 
<dt><code>DIOCGETRULES</code> <var>struct pfioc_rule *pr</var></dt> 
<dd>Get a <var>ticket</var> for subsequent <code>DIOCGETRULE</code> calls and the number <var>nr</var> of rules in the active ruleset.</dd> 
<dt><code>DIOCGETRULE</code> <var>struct pfioc_rule *pr</var></dt> 
<dd>Get a <var>rule</var> by its number <var>nr</var> using the <var>ticket</var> obtained through a preceding <code>DIOCGETRULES</code> call. If <var>action</var> is set to <code>PF_GET_CLR_CNTR</code>, the per-rule statistics on the requested rule are cleared.</dd> 
<dt><code>DIOCGETADDRS</code> <var>struct pfioc_pooladdr *pp</var></dt> 
<dd>Get a <var>ticket</var> for subsequent <code>DIOCGETADDR</code> calls and the number <var>nr</var> of pool addresses in the rule specified with <var>r_action</var>, <var>r_num</var>, and <var>anchor</var>.</dd> 
<dt><code>DIOCGETADDR</code> <var>struct pfioc_pooladdr *pp</var></dt> 
<dd>Get the pool address <var>addr</var> by its number <var>nr</var> from the rule specified with <var>r_action</var>, <var>r_num</var>, and <var>anchor</var> using the <var>ticket</var> obtained through a preceding <code>DIOCGETADDRS</code> call.</dd> 
<dt><code>DIOCGETALTQS</code> <var>struct pfioc_altq *pa</var></dt> 
<dd>Get a <var>ticket</var> for subsequent <code>DIOCGETALTQ</code> calls and the number <var>nr</var> of queues in the active list.</dd> 
<dt><code>DIOCGETALTQ</code> <var>struct pfioc_altq *pa</var></dt> 
<dd>Get the queueing discipline <var>altq</var> by its number <var>nr</var> using the <var>ticket</var> obtained through a preceding <code>DIOCGETALTQS</code> call.</dd> 
<dt><code>DIOCGETQSTATS</code> <var>struct pfioc_qstats *pq</var></dt> 
<dd>Get the statistics on a queue. <pre>struct pfioc_qstats {
	u_int32_t	 ticket;
	u_int32_t	 nr;
	void		*buf;
	int		 nbytes;
	u_int8_t	 scheduler;
};</pre> <p>This call fills in a pointer to the buffer of statistics <var>buf</var>, of length <var>nbytes</var>, for the queue specified by <var>nr</var>.</p> </dd> 
<dt><code>DIOCGETRULESETS</code> <var>struct pfioc_ruleset *pr</var></dt> 
<dd> <pre>struct pfioc_ruleset {
	u_int32_t	 nr;
	char		 path[MAXPATHLEN];
	char		 name[PF_ANCHOR_NAME_SIZE];
};</pre> <p>Get the number <var>nr</var> of rulesets (i.e., anchors) directly attached to the anchor named by <var>path</var> for use in subsequent <code>DIOCGETRULESET</code> calls. Nested anchors, since they are not directly attached to the given anchor, will not be included. This ioctl returns <code>EINVAL</code> if the given anchor does not exist.</p> </dd> 
<dt><code>DIOCGETRULESET</code> <var>struct pfioc_ruleset *pr</var></dt> 
<dd>Get a ruleset (i.e., an anchor) <var>name</var> by its number <var>nr</var> from the given anchor <var>path</var>, the maximum number of which can be obtained from a preceding <code>DIOCGETRULESETS</code> call. This ioctl returns <code>EINVAL</code> if the given anchor does not exist or <code>EBUSY</code> if another process is concurrently updating a ruleset.</dd> 
<dt><code>DIOCADDSTATE</code> <var>struct pfioc_state *ps</var></dt> 
<dd>Add a state entry. <pre>struct pfioc_state {
	struct pfsync_state	state;
};</pre> </dd> 
<dt><code>DIOCGETSTATE</code> <var>struct pfioc_state *ps</var></dt> 
<dd>Extract the entry identified by the <var>id</var> and <var>creatorid</var> fields of the <var>state</var> structure from the state table.</dd> 
<dt><code>DIOCKILLSTATES</code> <var>struct pfioc_state_kill *psk</var></dt> 
<dd>Remove matching entries from the state table. This ioctl returns the number of killed states in <var>psk_killed</var>. <pre>struct pfioc_state_kill {
	struct pf_state_cmp	psk_pfcmp;
	sa_family_t		psk_af;
	int			psk_proto;
	struct pf_rule_addr	psk_src;
	struct pf_rule_addr	psk_dst;
	char			psk_ifname[IFNAMSIZ];
	char			psk_label[PF_RULE_LABEL_SIZE];
	u_int			psk_killed;
};</pre> </dd> 
<dt><code>DIOCCLRSTATES</code> <var>struct pfioc_state_kill *psk</var></dt> 
<dd>Clear all states. It works like <code>DIOCKILLSTATES</code>, but ignores the <var>psk_af</var>, <var>psk_proto</var>, <var>psk_src</var>, and <var>psk_dst</var> fields of the <var>pfioc_state_kill</var> structure.</dd> 
<dt><code>DIOCSETSTATUSIF</code> <var>struct pfioc_if *pi</var></dt> 
<dd>Specify the interface for which statistics are accumulated. <pre>struct pfioc_if {
	char		 ifname[IFNAMSIZ];
};</pre> </dd> 
<dt><code>DIOCGETSTATUS</code> <var>struct pf_status *s</var></dt> 
<dd>Get the internal packet filter statistics. <pre>struct pf_status {
	u_int64_t	counters[PFRES_MAX];
	u_int64_t	lcounters[LCNT_MAX];
	u_int64_t	fcounters[FCNT_MAX];
	u_int64_t	scounters[SCNT_MAX];
	u_int64_t	pcounters[2][2][3];
	u_int64_t	bcounters[2][2];
	u_int32_t	running;
	u_int32_t	states;
	u_int32_t	src_nodes;
	u_int32_t	since;
	u_int32_t	debug;
	u_int32_t	hostid;
	char		ifname[IFNAMSIZ];
	u_int8_t	pf_chksum[MD5_DIGEST_LENGTH];
};</pre> </dd> 
<dt><code>DIOCCLRSTATUS</code></dt> 
<dd>Clear the internal packet filter statistics.</dd> 
<dt><code>DIOCNATLOOK</code> <var>struct pfioc_natlook *pnl</var></dt> 
<dd>Look up a state table entry by source and destination addresses and ports. <pre>struct pfioc_natlook {
	struct pf_addr	 saddr;
	struct pf_addr	 daddr;
	struct pf_addr	 rsaddr;
	struct pf_addr	 rdaddr;
	u_int16_t	 sport;
	u_int16_t	 dport;
	u_int16_t	 rsport;
	u_int16_t	 rdport;
	sa_family_t	 af;
	u_int8_t	 proto;
	u_int8_t	 direction;
};</pre> </dd> 
<dt><code>DIOCSETDEBUG</code> <var>u_int32_t *level</var></dt> 
<dd>Set the debug level. <pre>enum	{ PF_DEBUG_NONE, PF_DEBUG_URGENT, PF_DEBUG_MISC,
	  PF_DEBUG_NOISY };</pre> </dd> 
<dt><code>DIOCGETSTATES</code> <var>struct pfioc_states *ps</var></dt> 
<dd>Get state table entries. <pre>struct pfioc_states {
	int	ps_len;
	union {
		caddr_t		 psu_buf;
		struct pf_state *psu_states;
	} ps_u;
#define ps_buf		ps_u.psu_buf
#define ps_states	ps_u.psu_states
};</pre> <p>If <var>ps_len</var> is non-zero on entry, as many states as possible that can fit into this size will be copied into the supplied buffer <var>ps_states</var>. On exit, <var>ps_len</var> is always set to the total size required to hold all state table entries (i.e., it is set to <code>sizeof(struct pf_state) * nr</code>).</p> </dd> 
<dt><code>DIOCCHANGERULE</code> <var>struct pfioc_rule *pcr</var></dt> 
<dd>Add or remove the <var>rule</var> in the ruleset specified by <var>rule.action</var>. <p>The type of operation to be performed is indicated by <var>action</var>, which can be any of the following:</p> <pre>enum	{ PF_CHANGE_NONE, PF_CHANGE_ADD_HEAD, PF_CHANGE_ADD_TAIL,
	  PF_CHANGE_ADD_BEFORE, PF_CHANGE_ADD_AFTER,
	  PF_CHANGE_REMOVE, PF_CHANGE_GET_TICKET };</pre> <p><var>ticket</var> must be set to the value obtained with <code>PF_CHANGE_GET_TICKET</code> for all actions except <code>PF_CHANGE_GET_TICKET</code>. <var>pool_ticket</var> must be set to the value obtained with the <code>DIOCBEGINADDRS</code> call for all actions except <code>PF_CHANGE_REMOVE</code> and <code>PF_CHANGE_GET_TICKET</code>. <var>anchor</var> indicates to which anchor the operation applies. <var>nr</var> indicates the rule number against which <code>PF_CHANGE_ADD_BEFORE</code>, <code>PF_CHANGE_ADD_AFTER</code>, or <code>PF_CHANGE_REMOVE</code> actions are applied.</p> </dd> 
<dt><code>DIOCCHANGEADDR</code> <var>struct pfioc_pooladdr *pca</var></dt> 
<dd>Add or remove the pool address <var>addr</var> from the rule specified by <var>r_action</var>, <var>r_num</var>, and <var>anchor</var>.</dd> 
<dt><code>DIOCSETTIMEOUT</code> <var>struct pfioc_tm *pt</var></dt> 
<dd> <pre>struct pfioc_tm {
	int		 timeout;
	int		 seconds;
};</pre> <p>Set the state timeout of <var>timeout</var> to <var>seconds</var>. The old value will be placed into <var>seconds</var>. For possible values of <var>timeout</var>, consult the <code>PFTM_*</code> values in ⟨net/pfvar.h⟩.</p> </dd> 
<dt><code>DIOCGETTIMEOUT</code> <var>struct pfioc_tm *pt</var></dt> 
<dd>Get the state timeout of <var>timeout</var>. The value will be placed into the <var>seconds</var> field.</dd> 
<dt><code>DIOCCLRRULECTRS</code></dt> 
<dd>Clear per-rule statistics.</dd> 
<dt><code>DIOCSETLIMIT</code> <var>struct pfioc_limit *pl</var></dt> 
<dd>Set the hard limits on the memory pools used by the packet filter. <pre>struct pfioc_limit {
	int		index;
	unsigned	limit;
};

enum	{ PF_LIMIT_STATES, PF_LIMIT_SRC_NODES, PF_LIMIT_FRAGS,
	  PF_LIMIT_TABLE_ENTRIES, PF_LIMIT_MAX };</pre> </dd> 
<dt><code>DIOCGETLIMIT</code> <var>struct pfioc_limit *pl</var></dt> 
<dd>Get the hard <var>limit</var> for the memory pool indicated by <var>index</var>.</dd> 
<dt><code>DIOCRCLRTABLES</code> <var>struct pfioc_table *io</var></dt> 
<dd>Clear all tables. All the ioctls that manipulate radix tables use the same structure described below. For <code>DIOCRCLRTABLES</code>, <var>pfrio_ndel</var> contains on exit the number of tables deleted. <pre>struct pfioc_table {
	struct pfr_table	 pfrio_table;
	void			*pfrio_buffer;
	int			 pfrio_esize;
	int			 pfrio_size;
	int			 pfrio_size2;
	int			 pfrio_nadd;
	int			 pfrio_ndel;
	int			 pfrio_nchange;
	int			 pfrio_flags;
	u_int32_t		 pfrio_ticket;
};
#define pfrio_exists    pfrio_nadd
#define pfrio_nzero     pfrio_nadd
#define pfrio_nmatch    pfrio_nadd
#define pfrio_naddr     pfrio_size2
#define pfrio_setflag   pfrio_size2
#define pfrio_clrflag   pfrio_nadd</pre> </dd> 
<dt><code>DIOCRADDTABLES</code> <var>struct pfioc_table *io</var></dt> 
<dd>Create one or more tables. On entry, <var>pfrio_buffer</var> must point to an array of <var>struct pfr_table</var> containing at least <var>pfrio_size</var> elements. <var>pfrio_esize</var> must be the size of <var>struct pfr_table</var>. On exit, <var>pfrio_nadd</var> contains the number of tables effectively created. <pre>struct pfr_table {
	char		pfrt_anchor[MAXPATHLEN];
	char		pfrt_name[PF_TABLE_NAME_SIZE];
	u_int32_t	pfrt_flags;
	u_int8_t	pfrt_fback;
};</pre> </dd> 
<dt><code>DIOCRDELTABLES</code> <var>struct pfioc_table *io</var></dt> 
<dd>Delete one or more tables. On entry, <var>pfrio_buffer</var> must point to an array of <var>struct pfr_table</var> containing at least <var>pfrio_size</var> elements. <var>pfrio_esize</var> must be the size of <var>struct pfr_table</var>. On exit, <var>pfrio_ndel</var> contains the number of tables effectively deleted.</dd> 
<dt><code>DIOCRGETTABLES</code> <var>struct pfioc_table *io</var></dt> 
<dd>Get the list of all tables. On entry, <var>pfrio_buffer[pfrio_size]</var> contains a valid writeable buffer for <var>pfr_table</var> structures. On exit, <var>pfrio_size</var> contains the number of tables written into the buffer. If the buffer is too small, the kernel does not store anything but just returns the required buffer size, without error.</dd> 
<dt><code>DIOCRGETTSTATS</code> <var>struct pfioc_table *io</var></dt> 
<dd>This call is like <code>DIOCRGETTABLES</code> but is used to get an array of <var>pfr_tstats</var> structures. <pre>struct pfr_tstats {
	struct pfr_table pfrts_t;
	u_int64_t	 pfrts_packets
			     [PFR_DIR_MAX][PFR_OP_TABLE_MAX];
	u_int64_t	 pfrts_bytes
			     [PFR_DIR_MAX][PFR_OP_TABLE_MAX];
	u_int64_t	 pfrts_match;
	u_int64_t	 pfrts_nomatch;
	long		 pfrts_tzero;
	int		 pfrts_cnt;
	int		 pfrts_refcnt[PFR_REFCNT_MAX];
};
#define pfrts_name	 pfrts_t.pfrt_name
#define pfrts_flags	 pfrts_t.pfrt_flags</pre> </dd> 
<dt><code>DIOCRCLRTSTATS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Clear the statistics of one or more tables. On entry, <var>pfrio_buffer</var> must point to an array of <var>struct pfr_table</var> containing at least <var>pfrio_size</var> elements. <var>pfrio_esize</var> must be the size of <var>struct pfr_table</var>. On exit, <var>pfrio_nzero</var> contains the number of tables effectively cleared.</dd> 
<dt><code>DIOCRCLRADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Clear all addresses in a table. On entry, <var>pfrio_table</var> contains the table to clear. On exit, <var>pfrio_ndel</var> contains the number of addresses removed.</dd> 
<dt><code>DIOCRADDADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Add one or more addresses to a table. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer</var> must point to an array of <var>struct pfr_addr</var> containing at least <var>pfrio_size</var> elements to add to the table. <var>pfrio_esize</var> must be the size of <var>struct pfr_addr</var>. On exit, <var>pfrio_nadd</var> contains the number of addresses effectively added. <pre>struct pfr_addr {
	union {
		struct in_addr	 _pfra_ip4addr;
		struct in6_addr	 _pfra_ip6addr;
	}		 pfra_u;
	u_int8_t	 pfra_af;
	u_int8_t	 pfra_net;
	u_int8_t	 pfra_not;
	u_int8_t	 pfra_fback;
};
#define pfra_ip4addr    pfra_u._pfra_ip4addr
#define pfra_ip6addr    pfra_u._pfra_ip6addr</pre> </dd> 
<dt><code>DIOCRDELADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Delete one or more addresses from a table. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer</var> must point to an array of <var>struct pfr_addr</var> containing at least <var>pfrio_size</var> elements to delete from the table. <var>pfrio_esize</var> must be the size of <var>struct pfr_addr</var>. On exit, <var>pfrio_ndel</var> contains the number of addresses effectively deleted.</dd> 
<dt><code>DIOCRSETADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Replace the content of a table by a new address list. This is the most complicated command, which uses all the structure members. <p>On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer</var> must point to an array of <var>struct pfr_addr</var> containing at least <var>pfrio_size</var> elements which become the new contents of the table. <var>pfrio_esize</var> must be the size of <var>struct pfr_addr</var>. Additionally, if <var>pfrio_size2</var> is non-zero, <var>pfrio_buffer[pfrio_size..pfrio_size2]</var> must be a writeable buffer, into which the kernel can copy the addresses that have been deleted during the replace operation. On exit, <var>pfrio_ndel</var>, <var>pfrio_nadd</var>, and <var>pfrio_nchange</var> contain the number of addresses deleted, added, and changed by the kernel. If <var>pfrio_size2</var> was set on entry, <var>pfrio_size2</var> will point to the size of the buffer used, exactly like <code>DIOCRGETADDRS</code>.</p> </dd> 
<dt><code>DIOCRGETADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Get all the addresses of a table. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer[pfrio_size]</var> contains a valid writeable buffer for <var>pfr_addr</var> structures. On exit, <var>pfrio_size</var> contains the number of addresses written into the buffer. If the buffer was too small, the kernel does not store anything but just returns the required buffer size, without returning an error.</dd> 
<dt><code>DIOCRGETASTATS</code> <var>struct pfioc_table *io</var></dt> 
<dd>This call is like <code>DIOCRGETADDRS</code> but is used to get an array of <var>pfr_astats</var> structures. <pre>struct pfr_astats {
	struct pfr_addr	 pfras_a;
	u_int64_t	 pfras_packets
			     [PFR_DIR_MAX][PFR_OP_ADDR_MAX];
	u_int64_t	 pfras_bytes
			     [PFR_DIR_MAX][PFR_OP_ADDR_MAX];
	long		 pfras_tzero;
};</pre> </dd> 
<dt><code>DIOCRCLRASTATS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Clear the statistics of one or more addresses. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer</var> must point to an array of <var>struct pfr_addr</var> containing at least <var>pfrio_size</var> elements to be cleared from the table. <var>pfrio_esize</var> must be the size of <var>struct pfr_addr</var>. On exit, <var>pfrio_nzero</var> contains the number of addresses effectively cleared.</dd> 
<dt><code>DIOCRTSTADDRS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Test if the given addresses match a table. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer</var> must point to an array of <var>struct pfr_addr</var> containing at least <var>pfrio_size</var> elements, each of which will be tested for a match in the table. <var>pfrio_esize</var> must be the size of <var>struct pfr_addr</var>. On exit, the kernel updates the <var>pfr_addr</var> array by setting the <var>pfra_fback</var> member appropriately.</dd> 
<dt><code>DIOCRSETTFLAGS</code> <var>struct pfioc_table *io</var></dt> 
<dd>Change the <code>PFR_TFLAG_CONST</code> or <code>PFR_TFLAG_PERSIST</code> flags of a table. On entry, <var>pfrio_buffer</var> must point to an array of <var>struct pfr_table</var> containing at least <var>pfrio_size</var> elements. <var>pfrio_esize</var> must be the size of <var>struct pfr_table</var>. <var>pfrio_setflag</var> must contain the flags to add, while <var>pfrio_clrflag</var> must contain the flags to remove. On exit, <var>pfrio_nchange</var> and <var>pfrio_ndel</var> contain the number of tables altered or deleted by the kernel. Yes, tables can be deleted if one removes the <code>PFR_TFLAG_PERSIST</code> flag of an unreferenced table.</dd> 
<dt><code>DIOCRINADEFINE</code> <var>struct pfioc_table *io</var></dt> 
<dd>Defines a table in the inactive set. On entry, <var>pfrio_table</var> contains the table ID and <var>pfrio_buffer[pfrio_size]</var> contains an array of <var>pfr_addr</var> structures to put in the table. A valid ticket must also be supplied to <var>pfrio_ticket</var>. On exit, <var>pfrio_nadd</var> contains 0 if the table was already defined in the inactive list or 1 if a new table has been created. <var>pfrio_naddr</var> contains the number of addresses effectively put in the table.</dd> 
<dt><code>DIOCXBEGIN</code> <var>struct pfioc_trans *io</var></dt> 
<dd> <pre>struct pfioc_trans {
	int		 size;	/* number of elements */
	int		 esize;	/* size of each element in bytes */
	struct pfioc_trans_e {
		int		rs_num;
		char		anchor[MAXPATHLEN];
		u_int32_t	ticket;
	}		*array;
};</pre> <p>Clear all the inactive rulesets specified in the <var>pfioc_trans_e</var> array. For each ruleset, a ticket is returned for subsequent &quot;add rule&quot; ioctls, as well as for the <code>DIOCXCOMMIT</code> and <code>DIOCXROLLBACK</code> calls.</p> <p>Ruleset types, identified by <var>rs_num</var>, include the following:</p>  <dl> 
<dt><code>PF_RULESET_SCRUB</code></dt> 
<dd>Scrub (packet normalization) rules.</dd> 
<dt><code>PF_RULESET_FILTER</code></dt> 
<dd>Filter rules.</dd> 
<dt><code>PF_RULESET_NAT</code></dt> 
<dd>NAT (Network Address Translation) rules.</dd> 
<dt><code>PF_RULESET_BINAT</code></dt> 
<dd>Bidirectional NAT rules.</dd> 
<dt><code>PF_RULESET_RDR</code></dt> 
<dd>Redirect rules.</dd> 
<dt><code>PF_RULESET_ALTQ</code></dt> 
<dd>ALTQ disciplines.</dd> 
<dt><code>PF_RULESET_TABLE</code></dt> 
<dd>Address tables.</dd> </dl> </dd> 
<dt><code>DIOCXCOMMIT</code> <var>struct pfioc_trans *io</var></dt> 
<dd>Atomically switch a vector of inactive rulesets to the active rulesets. This call is implemented as a standard two-phase commit, which will either fail for all rulesets or completely succeed. All tickets need to be valid. This ioctl returns <code>EBUSY</code> if another process is concurrently updating some of the same rulesets.</dd> 
<dt><code>DIOCXROLLBACK</code> <var>struct pfioc_trans *io</var></dt> 
<dd>Clean up the kernel by undoing all changes that have taken place on the inactive rulesets since the last <code>DIOCXBEGIN</code>. <code>DIOCXROLLBACK</code> will silently ignore rulesets for which the ticket is invalid.</dd> 
<dt><code>DIOCSETHOSTID</code> <var>u_int32_t *hostid</var></dt> 
<dd>Set the host ID, which is used by pfsync(4) to identify which host created state table entries.</dd> 
<dt><code>DIOCOSFPFLUSH</code></dt> 
<dd>Flush the passive OS fingerprint table.</dd> 
<dt><code>DIOCOSFPADD</code> <var>struct pf_osfp_ioctl *io</var></dt> 
<dd> <pre>struct pf_osfp_ioctl {
	struct pf_osfp_entry {
		SLIST_ENTRY(pf_osfp_entry) fp_entry;
		pf_osfp_t		fp_os;
		char			fp_class_nm[PF_OSFP_LEN];
		char			fp_version_nm[PF_OSFP_LEN];
		char			fp_subtype_nm[PF_OSFP_LEN];
	} 			fp_os;
	pf_tcpopts_t		fp_tcpopts;
	u_int16_t		fp_wsize;
	u_int16_t		fp_psize;
	u_int16_t		fp_mss;
	u_int16_t		fp_flags;
	u_int8_t		fp_optcnt;
	u_int8_t		fp_wscale;
	u_int8_t		fp_ttl;
	int			fp_getnum;
};</pre> <p>Add a passive OS fingerprint to the table. Set <var>fp_os.fp_os</var> to the packed fingerprint, <var>fp_os.fp_class_nm</var> to the name of the class (Linux, Windows, etc), <var>fp_os.fp_version_nm</var> to the name of the version (NT, 95, 98), and <var>fp_os.fp_subtype_nm</var> to the name of the subtype or patchlevel. The members <var>fp_mss</var>, <var>fp_wsize</var>, <var>fp_psize</var>, <var>fp_ttl</var>, <var>fp_optcnt</var>, and <var>fp_wscale</var> are set to the TCP MSS, the TCP window size, the IP length, the IP TTL, the number of TCP options, and the TCP window scaling constant of the TCP SYN packet, respectively.</p> <p>The <var>fp_flags</var> member is filled according to the ⟨net/pfvar.h⟩ include file <code>PF_OSFP_*</code> defines. The <var>fp_tcpopts</var> member contains packed TCP options. Each option uses <code>PF_OSFP_TCPOPT_BITS</code> bits in the packed value. Options include any of <code>PF_OSFP_TCPOPT_NOP</code>, <code>PF_OSFP_TCPOPT_SACK</code>, <code>PF_OSFP_TCPOPT_WSCALE</code>, <code>PF_OSFP_TCPOPT_MSS</code>, or <code>PF_OSFP_TCPOPT_TS</code>.</p> <p>The <var>fp_getnum</var> member is not used with this ioctl.</p> <p>The structure's slack space must be zeroed for correct operation; <a href="/docs/linux/man/3-memset/">memset</a>(3) the whole structure to zero before filling and sending to the kernel.</p> </dd> 
<dt><code>DIOCOSFPGET</code> <var>struct pf_osfp_ioctl *io</var></dt> 
<dd>Get the passive OS fingerprint number <var>fp_getnum</var> from the kernel's fingerprint list. The rest of the structure members will come back filled. Get the whole list by repeatedly incrementing the <var>fp_getnum</var> number until the ioctl returns <code>EBUSY</code>.</dd> 
<dt><code>DIOCGETSRCNODES</code> <var>struct pfioc_src_nodes *psn</var></dt> 
<dd> <pre>struct pfioc_src_nodes {
	int	psn_len;
	union {
		caddr_t		psu_buf;
		struct pf_src_node	*psu_src_nodes;
	} psn_u;
#define psn_buf		psn_u.psu_buf
#define psn_src_nodes	psn_u.psu_src_nodes
};</pre> <p>Get the list of source nodes kept by sticky addresses and source tracking. The ioctl must be called once with <var>psn_len</var> set to 0. If the ioctl returns without error, <var>psn_len</var> will be set to the size of the buffer required to hold all the <var>pf_src_node</var> structures held in the table. A buffer of this size should then be allocated, and a pointer to this buffer placed in <var>psn_buf</var>. The ioctl must then be called again to fill this buffer with the actual source node data. After that call, <var>psn_len</var> will be set to the length of the buffer actually used.</p> </dd> 
<dt><code>DIOCCLRSRCNODES</code></dt> 
<dd>Clear the tree of source tracking nodes.</dd> 
<dt><code>DIOCIGETIFACES</code> <var>struct pfioc_iface *io</var></dt> 
<dd>Get the list of interfaces and interface drivers known to <code>pf</code>. All the ioctls that manipulate interfaces use the same structure described below: <pre>struct pfioc_iface {
	char			 pfiio_name[IFNAMSIZ];
	void			*pfiio_buffer;
	int			 pfiio_esize;
	int			 pfiio_size;
	int			 pfiio_nzero;
	int			 pfiio_flags;
};</pre> <p>If not empty, <var>pfiio_name</var> can be used to restrict the search to a specific interface or driver. <var>pfiio_buffer[pfiio_size]</var> is the user-supplied buffer for returning the data. On entry, <var>pfiio_size</var> contains the number of <var>pfi_kif</var> entries that can fit into the buffer. The kernel will replace this value by the real number of entries it wants to return. <var>pfiio_esize</var> should be set to <code>sizeof(struct pfi_kif)</code>.</p> <p>The data is returned in the <var>pfi_kif</var> structure described below:</p> <pre>struct pfi_kif {
	RB_ENTRY(pfi_kif)		 pfik_tree;
	char				 pfik_name[IFNAMSIZ];
	u_int64_t			 pfik_packets[2][2][2];
	u_int64_t			 pfik_bytes[2][2][2];
	u_int32_t			 pfik_tzero;
	int				 pfik_flags;
	struct pf_state_tree_lan_ext	 pfik_lan_ext;
	struct pf_state_tree_ext_gwy	 pfik_ext_gwy;
	TAILQ_ENTRY(pfi_kif)		 pfik_w_states;
	void				*pfik_ah_cookie;
	struct ifnet			*pfik_ifp;
	struct ifg_group		*pfik_group;
	int				 pfik_states;
	int				 pfik_rules;
	TAILQ_HEAD(, pfi_dynaddr)	 pfik_dynaddrs;
};</pre> </dd> 
<dt><code>DIOCSETIFFLAG</code> <var>struct pfioc_iface *io</var></dt> 
<dd>Set the user settable flags (described above) of the <code>pf</code> internal interface description. The filtering process is the same as for <code>DIOCIGETIFACES</code>. <pre>#define PFI_IFLAG_SKIP	0x0100	/* skip filtering on interface */</pre> </dd> 
<dt><code>DIOCCLRIFFLAG</code> <var>struct pfioc_iface *io</var></dt> 
<dd>Works as <code>DIOCSETIFFLAG</code> above but clears the flags.</dd> 
<dt><code>DIOCKILLSRCNODES</code> <var>struct pfioc_iface *io</var></dt> 
<dd>Explicitly remove source tracking nodes.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/pf</dt> 
<dd>packet filtering device.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example demonstrates how to use the <code>DIOCNATLOOK</code> command to find the internal host/port of a NATed connection:</p> <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;sys/fcntl.h&gt;
#include &lt;net/if.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;net/pfvar.h&gt;
#include &lt;err.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;

u_int32_t
read_address(const char *s)
{
	int a, b, c, d;

	sscanf(s, &quot;%i.%i.%i.%i&quot;, &amp;a, &amp;b, &amp;c, &amp;d);
	return htonl(a &lt;&lt; 24 | b &lt;&lt; 16 | c &lt;&lt; 8 | d);
}

void
print_address(u_int32_t a)
{
	a = ntohl(a);
	printf(&quot;%d.%d.%d.%d&quot;, a &gt;&gt; 24 &amp; 255, a &gt;&gt; 16 &amp; 255,
	    a &gt;&gt; 8 &amp; 255, a &amp; 255);
}

int
main(int argc, char *argv[])
{
	struct pfioc_natlook nl;
	int dev;

	if (argc != 5) {
		printf(&quot;%s &lt;gwy addr&gt; &lt;gwy port&gt; &lt;ext addr&gt; &lt;ext port&gt;\n&quot;,
		    argv[0]);
		return 1;
	}

	dev = open(&quot;/dev/pf&quot;, O_RDWR);
	if (dev == -1)
		err(1, &quot;open(\&quot;/dev/pf\&quot;) failed&quot;);

	memset(&amp;nl, 0, sizeof(struct pfioc_natlook));
	nl.saddr.v4.s_addr	= read_address(argv[1]);
	nl.sport		= htons(atoi(argv[2]));
	nl.daddr.v4.s_addr	= read_address(argv[3]);
	nl.dport		= htons(atoi(argv[4]));
	nl.af			= AF_INET;
	nl.proto		= IPPROTO_TCP;
	nl.direction		= PF_IN;

	if (ioctl(dev, DIOCNATLOOK, &amp;nl))
		err(1, &quot;DIOCNATLOOK&quot;);

	printf(&quot;internal host &quot;);
	print_address(nl.rsaddr.v4.s_addr);
	printf(&quot;:%u\n&quot;, ntohs(nl.rsport));
	return 0;
}</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), altq(4), if_bridge(4), pflog(4), pfsync(4), pfctl(8), altq(9)</p> <h2>HISTORY</h2>
<p>The <code>pf</code> packet filtering mechanism first appeared in OpenBSD 3.0 and then FreeBSD 5.2.</p>
<p>This implementation is derived from OpenBSD 4.5. It has been heavily modified to be capable of running in multithreaded FreeBSD kernel and scale its performance on multiple CPUs.</p>

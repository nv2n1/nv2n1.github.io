---
title: "libnet-functions(3)"
name: "libnet-functions"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnet-functions/"
description: "libnet-functions.h – libnet exported function prototypes"
---

<p>libnet-functions.h – libnet exported function prototypes</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>LIBNET_API libnet_t * libnet_init (int injection_type, const char *device, char *err_buf)
LIBNET_API void libnet_destroy (libnet_t *l)
LIBNET_API void libnet_clear_packet (libnet_t *l)
LIBNET_API void libnet_stats (libnet_t *l, struct libnet_stats *ls)
LIBNET_API int libnet_getfd (libnet_t *l)
LIBNET_API const char * libnet_getdevice (libnet_t *l)
LIBNET_API uint8_t * libnet_getpbuf (libnet_t *l, libnet_ptag_t ptag)
LIBNET_API uint32_t libnet_getpbuf_size (libnet_t *l, libnet_ptag_t ptag)
LIBNET_API char * libnet_geterror (libnet_t *l)
LIBNET_API uint32_t libnet_getpacket_size (libnet_t *l)
LIBNET_API int libnet_seed_prand (libnet_t *l)
LIBNET_API uint32_t libnet_get_prand (int mod)
LIBNET_API int libnet_toggle_checksum (libnet_t *l, libnet_ptag_t ptag, int mode)
LIBNET_API char * libnet_addr2name4 (uint32_t in, uint8_t use_name)
LIBNET_API uint32_t libnet_name2addr4 (libnet_t *l, const char *host_name, uint8_t use_name)
LIBNET_API int libnet_in6_is_error (struct libnet_in6_addr addr)
LIBNET_API struct libnet_in6_addr libnet_name2addr6 (libnet_t *l, const char *host_name, uint8_t use_name)
LIBNET_API void libnet_addr2name6_r (struct libnet_in6_addr addr, uint8_t use_name, char *host_name, int host_name_len)
LIBNET_API int libnet_plist_chain_new (libnet_t *l, libnet_plist_t **plist, char *token_list)
LIBNET_API int libnet_plist_chain_next_pair (libnet_plist_t *plist, uint16_t *bport, uint16_t *eport)
LIBNET_API int libnet_plist_chain_dump (libnet_plist_t *plist)
LIBNET_API char * libnet_plist_chain_dump_string (libnet_plist_t *plist)
LIBNET_API int libnet_plist_chain_free (libnet_plist_t *plist)
LIBNET_API libnet_ptag_t libnet_build_802_1q (const uint8_t *dst, const uint8_t *src, uint16_t tpi, uint8_t priority, uint8_t cfi, uint16_t vlan_id, uint16_t len_proto, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_802_1x (uint8_t eap_ver, uint8_t eap_type, uint16_t length, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_802_2 (uint8_t dsap, uint8_t ssap, uint8_t control, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_802_2snap (uint8_t dsap, uint8_t ssap, uint8_t control, uint8_t *oui, uint16_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_802_3 (const uint8_t *dst, const uint8_t *src, uint16_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ethernet (const uint8_t *dst, const uint8_t *src, uint16_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_ethernet (const uint8_t *dst, uint16_t type, libnet_t *l)
LIBNET_API libnet_ptag_t libnet_build_fddi (uint8_t fc, const uint8_t *dst, const uint8_t *src, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t *oui, uint16_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_fddi (uint8_t fc, const uint8_t *dst, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t *oui, uint16_t type, libnet_t *l)
LIBNET_API libnet_ptag_t libnet_build_arp (uint16_t hrd, uint16_t pro, uint8_t hln, uint8_t pln, uint16_t op, const uint8_t *sha, const uint8_t *spa, const uint8_t *tha, const uint8_t *tpa, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_arp (uint16_t op, const uint8_t *sha, const uint8_t *spa, const uint8_t *tha, const uint8_t *tpa, libnet_t *l)
LIBNET_API libnet_ptag_t libnet_build_tcp (uint16_t sp, uint16_t dp, uint32_t seq, uint32_t ack, uint8_t control, uint16_t win, uint16_t sum, uint16_t urg, uint16_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_tcp_options (const uint8_t *options, uint32_t options_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udp (uint16_t sp, uint16_t dp, uint16_t len, uint16_t sum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_cdp (uint8_t version, uint8_t ttl, uint16_t sum, uint16_t type, uint16_t value_s, const uint8_t *value, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_lldp_chassis (const uint8_t subtype, const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_lldp_port (const uint8_t subtype, const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_lldp_ttl (const uint16_t ttl, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_lldp_end (libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_lldp_org_spec (const uint8_t *value, const uint16_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_echo (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_mask (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint32_t mask, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_unreach (uint8_t type, uint8_t code, uint16_t sum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_redirect (uint8_t type, uint8_t code, uint16_t sum, uint32_t gateway, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_timeexceed (uint8_t type, uint8_t code, uint16_t sum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv4_timestamp (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint32_t otime, uint32_t rtime, uint32_t ttime, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv6_echo (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv6_unreach (uint8_t type, uint8_t code, uint16_t sum, uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_nsol (uint8_t type, uint8_t code, uint16_t sum, struct libnet_in6_addr target, uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_nadv (uint8_t type, uint8_t code, uint16_t sum, uint32_t flags, struct libnet_in6_addr target, uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_opt (uint8_t type, uint8_t *option, uint32_t option_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_igmp (uint8_t type, uint8_t reserved, uint16_t sum, uint32_t ip, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv4 (uint16_t ip_len, uint8_t tos, uint16_t id, uint16_t frag, uint8_t ttl, uint8_t prot, uint16_t sum, uint32_t src, uint32_t dst, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv4_options (const uint8_t *options, uint32_t options_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_ipv4 (uint16_t len, uint8_t prot, uint32_t dst, libnet_t *l)
LIBNET_API libnet_ptag_t libnet_build_ipv6 (uint8_t tc, uint32_t fl, uint16_t len, uint8_t nh, uint8_t hl, struct libnet_in6_addr src, struct libnet_in6_addr dst, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv6_frag (uint8_t nh, uint8_t reserved, uint16_t frag, uint32_t id, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv6_routing (uint8_t nh, uint8_t len, uint8_t rtype, uint8_t segments, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv6_destopts (uint8_t nh, uint8_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipv6_hbhopts (uint8_t nh, uint8_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_ipv6 (uint16_t len, uint8_t nh, struct libnet_in6_addr dst, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_isl (uint8_t *dhost, uint8_t type, uint8_t user, uint8_t *shost, uint16_t len, const uint8_t *snap, uint16_t vid, uint16_t portindex, uint16_t reserved, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipsec_esp_hdr (uint32_t spi, uint32_t seq, uint32_t iv, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipsec_esp_ftr (uint8_t len, uint8_t nh, int8_t *auth, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ipsec_ah (uint8_t nh, uint8_t len, uint16_t res, uint32_t spi, uint32_t seq, uint32_t auth, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_dnsv4 (uint16_t h_len, uint16_t id, uint16_t flags, uint16_t num_q, uint16_t num_anws_rr, uint16_t num_auth_rr, uint16_t num_addi_rr, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_rip (uint8_t cmd, uint8_t version, uint16_t rd, uint16_t af, uint16_t rt, uint32_t addr, uint32_t mask, uint32_t next_hop, uint32_t metric, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_rpc_call (uint32_t rm, uint32_t xid, uint32_t prog_num, uint32_t prog_vers, uint32_t procedure, uint32_t cflavor, uint32_t clength, uint8_t *cdata, uint32_t vflavor, uint32_t vlength, const uint8_t *vdata, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_stp_conf (uint16_t id, uint8_t version, uint8_t bpdu_type, uint8_t flags, const uint8_t *root_id, uint32_t root_pc, const uint8_t *bridge_id, uint16_t port_id, uint16_t message_age, uint16_t max_age, uint16_t hello_time, uint16_t f_delay, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_stp_tcn (uint16_t id, uint8_t version, uint8_t bpdu_type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_hdr (uint8_t version, uint8_t opcode, uint8_t flags, uint8_t checksum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_device_id (const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_port_id (const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_echo (const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_message_interval (const uint8_t *value, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_timeout_interval (const uint8_t *value, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_device_name (const uint8_t *value, const uint8_t value_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_udld_sequence_number (const uint8_t *value, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_token_ring (uint8_t ac, uint8_t fc, const uint8_t *dst, const uint8_t *src, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t *oui, uint16_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_token_ring (uint8_t ac, uint8_t fc, const uint8_t *dst, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t *oui, uint16_t type, libnet_t *l)
LIBNET_API libnet_ptag_t libnet_build_vrrp (uint8_t version, uint8_t type, uint8_t vrouter_id, uint8_t priority, uint8_t ip_count, uint8_t auth_type, uint8_t advert_int, uint16_t sum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_mpls (uint32_t label, uint8_t experimental, uint8_t bos, uint8_t ttl, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ntp (uint8_t leap_indicator, uint8_t version, uint8_t mode, uint8_t stratum, uint8_t poll, uint8_t precision, uint16_t delay_int, uint16_t delay_frac, uint16_t dispersion_int, uint16_t dispersion_frac, uint32_t reference_id, uint32_t ref_ts_int, uint32_t ref_ts_frac, uint32_t orig_ts_int, uint32_t orig_ts_frac, uint32_t rec_ts_int, uint32_t rec_ts_frac, uint32_t xmt_ts_int, uint32_t xmt_ts_frac, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2 (uint16_t len, uint8_t type, uint32_t rtr_id, uint32_t area_id, uint16_t sum, uint16_t autype, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_hello (uint32_t netmask, uint16_t interval, uint8_t opts, uint8_t priority, uint32_t dead_int, uint32_t des_rtr, uint32_t bkup_rtr, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
libnet_ptag_t libnet_build_ospfv2_hello_neighbor (uint32_t netmask, uint16_t interval, uint8_t opts, uint8_t priority, uint32_t dead_int, uint32_t des_rtr, uint32_t bkup_rtr, uint32_t neighbor, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_dbd (uint16_t dgram_len, uint8_t opts, uint8_t type, uint32_t seqnum, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsr (uint32_t type, uint32_t lsid, uint32_t advrtr, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsu (uint32_t num, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa (uint16_t age, uint8_t opts, uint8_t type, uint32_t lsid, uint32_t advrtr, uint32_t seqnum, uint16_t sum, uint16_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_rtr (uint16_t flags, uint16_t num, uint32_t id, uint32_t data, uint8_t type, uint8_t tos, uint16_t metric, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_net (uint32_t nmask, uint32_t rtrid, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_sum (uint32_t nmask, uint32_t metric, uint32_t tos, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_as (uint32_t nmask, uint32_t metric, uint32_t fwdaddr, uint32_t tag, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_data (const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_dhcpv4 (uint8_t opcode, uint8_t htype, uint8_t hlen, uint8_t hopcount, uint32_t xid, uint16_t secs, uint16_t flags, uint32_t cip, uint32_t yip, uint32_t sip, uint32_t gip, const uint8_t *chaddr, const char *sname, const char *file, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_bootpv4 (uint8_t opcode, uint8_t htype, uint8_t hlen, uint8_t hopcount, uint32_t xid, uint16_t secs, uint16_t flags, uint32_t cip, uint32_t yip, uint32_t sip, uint32_t gip, const uint8_t *chaddr, const char *sname, const char *file, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API uint32_t libnet_getgre_length (uint16_t fv)
LIBNET_API libnet_ptag_t libnet_build_gre (uint16_t fv, uint16_t type, uint16_t sum, uint16_t offset, uint32_t key, uint32_t seq, uint16_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_egre (uint16_t fv, uint16_t type, uint16_t sum, uint16_t offset, uint32_t key, uint32_t seq, uint16_t len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_gre_sre (uint16_t af, uint8_t offset, uint8_t length, uint8_t *routing, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_gre_last_sre (libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_bgp4_header (uint8_t marker[LIBNET_BGP4_MARKER_SIZE], uint16_t len, uint8_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_bgp4_open (uint8_t version, uint16_t src_as, uint16_t hold_time, uint32_t bgp_id, uint8_t opt_len, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_bgp4_update (uint16_t unfeasible_rt_len, const uint8_t *withdrawn_rt, uint16_t total_path_attr_len, const uint8_t *path_attributes, uint16_t info_len, uint8_t *reachability_info, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_bgp4_notification (uint8_t err_code, uint8_t err_subcode, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_sebek (uint32_t magic, uint16_t version, uint16_t type, uint32_t counter, uint32_t time_sec, uint32_t time_usec, uint32_t pid, uint32_t uid, uint32_t fd, uint8_t cmd[SEBEK_CMD_LENGTH], uint32_t length, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_hsrp (uint8_t version, uint8_t opcode, uint8_t state, uint8_t hello_time, uint8_t hold_time, uint8_t priority, uint8_t group, uint8_t reserved, uint8_t authdata[HSRP_AUTHDATA_LENGTH], uint32_t virtual_ip, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_build_link (const uint8_t *dst, const uint8_t *src, const uint8_t *oui, uint16_t type, const uint8_t *payload, uint32_t payload_s, libnet_t *l, libnet_ptag_t ptag)
LIBNET_API libnet_ptag_t libnet_autobuild_link (const uint8_t *dst, const uint8_t *oui, uint16_t type, libnet_t *l)
LIBNET_API int libnet_write (libnet_t *l)
LIBNET_API uint32_t libnet_get_ipaddr4 (libnet_t *l)
LIBNET_API struct libnet_in6_addr libnet_get_ipaddr6 (libnet_t *l)
LIBNET_API struct libnet_ether_addr * libnet_get_hwaddr (libnet_t *l)
LIBNET_API uint8_t * libnet_hex_aton (const char *s, int *len)
LIBNET_API const char * libnet_version (void)
LIBNET_API int libnet_adv_cull_packet (libnet_t *l, uint8_t **packet, uint32_t *packet_s)
LIBNET_API int libnet_adv_cull_header (libnet_t *l, libnet_ptag_t ptag, uint8_t **header, uint32_t *header_s)
LIBNET_API int libnet_adv_write_link (libnet_t *l, const uint8_t *packet, uint32_t packet_s)
LIBNET_API int libnet_adv_write_raw_ipv4 (libnet_t *l, const uint8_t *packet, uint32_t packet_s)
LIBNET_API void libnet_adv_free_packet (libnet_t *l, uint8_t *packet)
int libnet_cq_add (libnet_t *l, char *label)
LIBNET_API libnet_t * libnet_cq_remove (libnet_t *l)
LIBNET_API libnet_t * libnet_cq_remove_by_label (char *label)
LIBNET_API const char * libnet_cq_getlabel (libnet_t *l)
LIBNET_API libnet_t * libnet_cq_find_by_label (char *label)
LIBNET_API void libnet_cq_destroy (void)
LIBNET_API libnet_t * libnet_cq_head (void)
LIBNET_API int libnet_cq_last (void)
LIBNET_API libnet_t * libnet_cq_next (void)
LIBNET_API uint32_t libnet_cq_size (void)
LIBNET_API uint32_t libnet_cq_end_loop (void)
LIBNET_API void libnet_diag_dump_context (libnet_t *l)
LIBNET_API void libnet_diag_dump_pblock (libnet_t *l)
LIBNET_API char * libnet_diag_dump_pblock_type (uint8_t type)
void libnet_diag_dump_hex (const uint8_t *packet, uint32_t len, int swap, FILE *stream)</code></pre><h2>Detailed Description</h2>
<p>libnet exported function prototypes</p>

 <h2>Function Documentation</h2> <h3>LIBNET_API char * libnet_addr2name4 (uint32_t in, uint8_t use_name)</h3>
<p>Takes a network byte ordered IPv4 address and returns a pointer to either a canonical DNS name (if it has one) or a string of dotted decimals. This may incur a DNS lookup if the hostname and mode is set to LIBNET_RESOLVE. If mode is set to LIBNET_DONT_RESOLVE, no DNS lookup will be performed and the function will return a pointer to a dotted decimal string. The function cannot fail -- if no canonical name exists, it will fall back on returning a dotted decimal string. This function is non-reentrant.</p>
<p><b>Parameters</b></p>
<p><i>in</i> network byte ordered IPv4 address
<br/>
<i>use_name</i> LIBNET_RESOLVE or LIBNET_DONT_RESOLVE</p>
<p><b>Returns</b></p>
<p>a pointer to presentation format string</p> <h3>LIBNET_API void libnet_addr2name6_r (struct libnet_in6_addr addr, uint8_t use_name, char * host_name, int host_name_len)</h3>
<p>Translate an IPv6 address to a canonical DNS name or hexadecimal string.</p>
<p>This may incur a DNS lookup if the mode is set to LIBNET_RESOLVE. If mode is set to LIBNET_DONT_RESOLVE, no DNS lookup will be performed. The function cannot fail -- if no canonical name exists, it will fall back to the hexadecimal string representation.</p>
<p>This function is reentrant.</p>
<p><b>Parameters</b></p>
<p><i>addr</i> address to convert
<br/>
<i>use_name</i> LIBNET_RESOLVE or LIBNET_DONT_RESOLVE
<br/>
<i>host_name</i> Buffer to return result in
<br/>
<i>host_name_len</i> Length of host_name<i> buffer</i></p> <h3>LIBNET_API int libnet_adv_cull_header (libnet_t * l, libnet_ptag_t ptag, uint8_t ** header, uint32_t * header_s)</h3>
<p>[Advanced Interface] Pulls the header from the specified ptag from the given libnet context. This function is part of the advanced interface and is only available when libnet is initialized in advanced mode. If the function fails <b>libnet_geterror()</b> can tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> the ptag referencing the header to pull
<br/>
<i>header</i> will contain the header
<br/>
<i>header_s</i> will contain the header size</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API int libnet_adv_cull_packet (libnet_t * l, uint8_t ** packet, uint32_t * packet_s)</h3>
<p>[Advanced Interface] Yanks a prebuilt, wire-ready packet from the given libnet context. If libnet was configured to do so (which it is by default) the packet will have all checksums written in. This function is part of the advanced interface and is only available when libnet is initialized in advanced mode. It is important to note that the function performs an implicit malloc() and a corresponding call to <b>libnet_adv_free_packet()</b> should be made to free the memory packet occupies. If the function fails <b>libnet_geterror()</b> can tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>packet</i> will contain the wire-ready packet
<br/>
<i>packet_s</i> will contain the packet size</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API void libnet_adv_free_packet (libnet_t * l, uint8_t * packet)</h3>
<p>[Advanced Interface] Frees the memory allocated when <b>libnet_adv_cull_packet()</b> is called.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>packet</i> a pointer to the packet to free</p> <h3>LIBNET_API int libnet_adv_write_link (libnet_t * l, const uint8_t * packet, uint32_t packet_s)</h3>
<p>[Advanced Interface] Writes a packet the network at the link layer. This function is useful to write a packet that has been constructed by hand by the application programmer or, more commonly, to write a packet that has been returned by a call to <b>libnet_adv_cull_packet()</b>. This function is part of the advanced interface and is only available when libnet is initialized in advanced mode. If the function fails <b>libnet_geterror()</b> can tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>packet</i> a pointer to the packet to inject
<br/>
<i>packet_s</i> the size of the packet</p>
<p><b>Returns</b></p>
<p>the number of bytes written</p>
<p><b>Return values</b></p>
<p><i>-1</i> on failure</p> <h3>LIBNET_API int libnet_adv_write_raw_ipv4 (libnet_t * l, const uint8_t * packet, uint32_t packet_s)</h3>
<p>[Advanced Interface] Writes a packet the network at the raw socket layer. This function is useful to write a packet that has been constructed by hand by the application programmer or, more commonly, to write a packet that has been returned by a call to <b>libnet_adv_cull_packet()</b>. This function is part of the advanced interface and is only available when libnet is initialized in advanced mode. If the function fails <b>libnet_geterror()</b> can tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>packet</i> a pointer to the packet to inject
<br/>
<i>packet_s</i> the size of the packet</p>
<p><b>Returns</b></p>
<p>the number of bytes written</p>
<p><b>Return values</b></p>
<p><i>-1</i> on failure</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_arp (uint16_t op, const uint8_t * sha, const uint8_t * spa, const uint8_t * tha, const uint8_t * tpa, libnet_t * l)</h3>
<p>Autouilds an Address Resolution Protocol (ARP) header. Depending on the op value, the function builds one of several different types of RFC 826 or RFC 903 RARP packets.</p>
<p><b>Parameters</b></p>
<p><i>op</i> ARP operation type
<br/>
<i>sha</i> sender's hardware address
<br/>
<i>spa</i> sender's protocol address
<br/>
<i>tha</i> target hardware address
<br/>
<i>tpa</i> target protocol address
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_ethernet (const uint8_t * dst, uint16_t type, libnet_t * l)</h3>
<p>Autobuilds an Ethernet header. The RFC 894 Ethernet II header is almost identical to the IEEE 802.3 header, with the exception that the field immediately following the source address holds the layer 3 protocol (as opposed to frame's length). You should only use this function when libnet is initialized with the LIBNET_LINK interface.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> destination ethernet address
<br/>
<i>type</i> upper layer protocol type
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_fddi (uint8_t fc, const uint8_t * dst, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t * oui, uint16_t type, libnet_t * l)</h3>
<p>Autobuilds a Fiber Distributed Data Interface (FDDI) header.</p>
<p><b>Parameters</b></p>
<p><i>fc</i> class format and priority
<br/>
<i>dst</i> destination fddi address
<br/>
<i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>cf</i> cf
<br/>
<i>oui</i> IEEE organizational code
<br/>
<i>type</i> upper layer protocol
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_ipv4 (uint16_t len, uint8_t prot, uint32_t dst, libnet_t * l)</h3>
<p>Autobuilds a version 4 Internet Protocol (IP) header. The function is useful to build an IP header quickly when you do not need a granular level of control. The function takes the same len, prot, and dst arguments as <b>libnet_build_ipv4()</b>. The function does not accept a ptag argument, but it does return a ptag. In other words, you can use it to build a new IP header but not to modify an existing one.</p>
<p><b>Parameters</b></p>
<p><i>len</i> total length of the IP packet including all subsequent data
<br/>
<i>prot</i> upper layer protocol
<br/>
<i>dst</i> destination IPv4 address (little endian)
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_ipv6 (uint16_t len, uint8_t nh, struct libnet_in6_addr dst, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Autobuilds a version 6 RFC 2460 Internet Protocol (IP) header. The function is useful to build an IP header quickly when you do not need a granular level of control. The function takes the same len, nh, and dst arguments as <b>libnet_build_ipv4()</b>. The function does not accept a ptag argument, but it does return a ptag. In other words, you can use it to build a new IP header but not to modify an existing one. This function requires <b>libnet_get_ipaddr6()</b>, which is not yet implemented for Win32 platforms.</p>
<p><b>Parameters</b></p>
<p><i>len</i> length
<br/>
<i>nh</i> next header
<br/>
<i>dst</i> destination IPv6 address
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_link (const uint8_t * dst, const uint8_t * oui, uint16_t type, libnet_t * l)</h3>
<p>Automatically builds a link layer header for an initialized l. The function determines the proper link layer header format from how l was initialized. The function current supports Ethernet and Token Ring link layers.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> the destination MAC address
<br/>
<i>oui</i> Organizationally Unique Identifier (unused for Ethernet)
<br/>
<i>type</i> the upper layer protocol type
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_autobuild_token_ring (uint8_t ac, uint8_t fc, const uint8_t * dst, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t * oui, uint16_t type, libnet_t * l)</h3>
<p>Auto-builds a token ring header.</p>
<p><b>Parameters</b></p>
<p><i>ac</i> access control
<br/>
<i>fc</i> frame control
<br/>
<i>dst</i> destination address
<br/>
<i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>cf</i> control field
<br/>
<i>oui</i> Organizationally Unique Identifier
<br/>
<i>type</i> upper layer protocol type
<br/>
<i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_802_1q (const uint8_t * dst, const uint8_t * src, uint16_t tpi, uint8_t priority, uint8_t cfi, uint16_t vlan_id, uint16_t len_proto, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3> <h2>Packet Builder Functions</h2>
<p>The core of libnet is the platform-independent packet-building functionality. These functions enable an application programmer to build protocol headers (and data) in a simple and consistent manner without having to worry (too much) about low-level network odds and ends. Each libnet_build() function builds a piece of a packet (generally a protocol header). While it is perfectly possible to build an entire, ready-to-transmit packet with a single call to a libnet_build() function, generally more than one builder-class function call is required to construct a full packet. A complete wire-ready packet generally consists of more than one piece. Every function that builds a protocol header takes a series of arguments roughly corresponding to the header values as they appear on the wire. This process is intuitive but often makes for functions with huge prototypes and large stack frames. One important thing to note is that you must call these functions in order, corresponding to how they should appear on the wire (from the highest protocol layer on down). This building process is intuitive; it approximates what happens in an operating system kernel. In other words, to build a Network Time Protocol (NTP) packet by using the link-layer interface, the application programmer would call the libnet_build() functions in the following order:</p>
<dl> 
<dt>1.</dt> 
<dd><b>libnet_build_ntp()</b></dd> 
<dt>2.</dt> 
<dd><b>libnet_build_udp()</b></dd> 
<dt>3.</dt> 
<dd><b>libnet_build_ipv4()</b></dd> 
<dt>4.</dt> 
<dd><b>libnet_build_ethernet()</b> This ordering is essential for libnet 1.1.x to properly link together the packet internally (previous libnet versions did not have the requirement).</dd>
</dl> <h3>The Payload Interface</h3>
<p>The payload interface specifies an optional way to include data directly after the protocol header in question. You can use this function for a variety of purposes, including the following:</p>
<ul> <li>Including additional or arbitrary protocol header information that is not available from a libnet interface</li> <li>Including a packet payload (data segment)</li> <li>Building another protocol header that is not available from a libnet interface To employ the interface, the application programmer should construct the i payload data and pass a const uint8_t * to this data and its size to the desired libnet_build() function. Libnet handles the rest.</li>
</ul>
<p>It is important to note that some functions (notably the IPv6 builders) do use the payload interface to specify variable length but ostensibly non-optional data. See the individual libnet_build_ipv6*() functions for more information.</p> <h3>Protocol Tags and Packet Builder Return Values</h3>
<p>Libnet uses the protocol tag (ptag) to identify individual pieces of a packet after being created. A new ptag results every time a libnet_build() function with an empty (0) ptag argument completes successfully. This new ptag now refers to the packet piece just created. The application programmer's responsibility is to save this value if he or she plans to modify this particular portion later on in the program. If the application programmer needs to modify some portion of that particular packet piece again, he or she calls the same libnet_build() function specifying the saved ptag argument. Libnet then searches for that packet piece and modifies it rather than creating a new one. Upon failure for any reason, libnet_build() functions return -1; <b>libnet_geterror()</b> tells you why. Builds an IEEE 802.1q VLAN tagging header. Depending on the value of len_proto, the function wraps the 802.1q header inside either an IEEE 802.3 header or an RFC 894 Ethernet II (DIX) header (both resulting in an 18-byte frame). If len is 1500 or less, most receiving protocol stacks parse the frame as an IEEE 802.3 encapsulated frame. If len is one of the Ethernet type values, most protocol stacks parse the frame as an RFC 894 Ethernet II encapsulated frame. Note the length value is calculated without the 802.1q header of 18 bytes.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> pointer to a six byte source ethernet address
<br/>
<i>src</i> pointer to a six byte destination ethernet address
<br/>
<i>tpi</i> tag protocol identifier
<br/>
<i>priority</i> priority
<br/>
<i>cfi</i> canonical format indicator
<br/>
<i>vlan_id</i> vlan identifier
<br/>
<i>len_proto</i> length (802.3) protocol (Ethernet II)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_802_1x (uint8_t eap_ver, uint8_t eap_type, uint16_t length, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.1x extended authentication protocol header.</p>
<p><b>Parameters</b></p>
<p><i>eap_ver</i> the EAP version
<br/>
<i>eap_type</i> the EAP type
<br/>
<i>length</i> frame length
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_802_2 (uint8_t dsap, uint8_t ssap, uint8_t control, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.2 LLC header.</p>
<p><b>Parameters</b></p>
<p><i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>control</i> control field
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_802_2snap (uint8_t dsap, uint8_t ssap, uint8_t control, uint8_t * oui, uint16_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.2 LLC SNAP header.</p>
<p><b>Parameters</b></p>
<p><i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>control</i> control field
<br/>
<i>oui</i> Organizationally Unique Identifier
<br/>
<i>type</i> upper layer protocol
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_802_3 (const uint8_t * dst, const uint8_t * src, uint16_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.3 header. The 802.3 header is almost identical to the RFC 894 Ethernet II header, the exception being that the field immediately following the source address holds the frame's length (as opposed to the layer 3 protocol). You should only use this function when libnet is initialized with the LIBNET_LINK interface.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> destination ethernet address
<br/>
<i>src</i> source ethernet address
<br/>
<i>len</i> frame length sans header
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_arp (uint16_t hrd, uint16_t pro, uint8_t hln, uint8_t pln, uint16_t op, const uint8_t * sha, const uint8_t * spa, const uint8_t * tha, const uint8_t * tpa, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Address Resolution Protocol (ARP) header. Depending on the op value, the function builds one of several different types of RFC 826 or RFC 903 RARP packets.</p>
<p><b>Parameters</b></p>
<p><i>hrd</i> hardware address format
<br/>
<i>pro</i> protocol address format
<br/>
<i>hln</i> hardware address length
<br/>
<i>pln</i> protocol address length
<br/>
<i>op</i> ARP operation type
<br/>
<i>sha</i> sender's hardware address
<br/>
<i>spa</i> sender's protocol address
<br/>
<i>tha</i> target hardware address
<br/>
<i>tpa</i> target protocol address
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_bgp4_header (uint8_t marker[LIBNET_BGP4_MARKER_SIZE], uint16_t len, uint8_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1771 Border Gateway Protocol 4 (BGP-4) header. The primary function of a BGP speaking system is to exchange network reachability information with other BGP systems. This network reachability information includes information on the list of Autonomous Systems (ASs) that reachability information traverses. This information is sufficient to construct a graph of AS connectivity from which routing loops may be pruned and some policy decisions at the AS level may be enforced. This function builds the base BGP header which is used as a preamble before any other BGP header. For example, a BGP KEEPALIVE message may be built with only this function, while an error notification requires a subsequent call to libnet_build_bgp4_notification.</p>
<p><b>Parameters</b></p>
<p><i>marker</i> a value the receiver can predict (if the message type is not BGP OPEN, or no authentication is used, these 16 bytes are normally set as all ones)
<br/>
<i>len</i> total length of the BGP message, including the header
<br/>
<i>type</i> type code of the message (OPEN, UPDATE, NOTIFICATION or KEEPALIVE)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_bgp4_notification (uint8_t err_code, uint8_t err_subcode, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1771 Border Gateway Protocol 4 (BGP-4) notification header. A NOTIFICATION message is sent when an error condition is detected. Specific error information may be passed through the payload interface.</p>
<p><b>Parameters</b></p>
<p><i>err_code</i> type of notification
<br/>
<i>err_subcode</i> more specific information about the reported error.
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_bgp4_open (uint8_t version, uint16_t src_as, uint16_t hold_time, uint32_t bgp_id, uint8_t opt_len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1771 Border Gateway Protocol 4 (BGP-4) OPEN header. This is the first message sent by each side of a BGP connection. The optional parameters options should be constructed using the payload interface (see RFC 1771 for the options structures).</p>
<p><b>Parameters</b></p>
<p><i>version</i> protocol version (should be set to 4)
<br/>
<i>src_as</i> Autonomous System of the sender
<br/>
<i>hold_time</i> used to compute the maximum allowed time between the receipt of KEEPALIVE, and/or UPDATE messages by the sender
<br/>
<i>bgp_id</i> BGP identifier of the sender
<br/>
<i>opt_len</i> total length of the optional parameters field in bytes
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_bgp4_update (uint16_t unfeasible_rt_len, const uint8_t * withdrawn_rt, uint16_t total_path_attr_len, const uint8_t * path_attributes, uint16_t info_len, uint8_t * reachability_info, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1771 Border Gateway Protocol 4 (BGP-4) update header. Update messages are used to transfer routing information between BGP peers.</p>
<p><b>Parameters</b></p>
<p><i>unfeasible_rt_len</i> indicates the length of the (next) 'withdrawn routes' field in bytes
<br/>
<i>withdrawn_rt</i> list of IP addresses prefixes for the routes that are being withdrawn; each IP address prefix is built as a 2-tuple &lt;length (1 byte), prefix (variable)&gt;
<br/>
<i>total_path_attr_len</i> indicates the length of the (next) 'path attributes' field in bytes
<br/>
<i>path_attributes</i> each attribute is a 3-tuple &lt;type (2 bytes), length, value&gt;
<br/>
<i>info_len</i> indicates the length of the (next) 'network layer reachability information' field in bytes (needed for internal memory size calculation)
<br/>
<i>reachability_info</i> 2-tuples &lt;length (1 byte), prefix (variable)&gt;.
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_bootpv4 (uint8_t opcode, uint8_t htype, uint8_t hlen, uint8_t hopcount, uint32_t xid, uint16_t secs, uint16_t flags, uint32_t cip, uint32_t yip, uint32_t sip, uint32_t gip, const uint8_t * chaddr, const char * sname, const char * file, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>opcode</i>
<br/>
<i>htype</i>
<br/>
<i>hlen</i>
<br/>
<i>hopcount</i>
<br/>
<i>xid</i>
<br/>
<i>secs</i>
<br/>
<i>flags</i>
<br/>
<i>cip</i>
<br/>
<i>yip</i>
<br/>
<i>sip</i>
<br/>
<i>gip</i>
<br/>
<i>chaddr</i> client hardware address, length is hlen
<br/>
<i>sname</i> server host name, a null terminated string
<br/>
<i>file</i> boot file name, a null terminated string
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_cdp (uint8_t version, uint8_t ttl, uint16_t sum, uint16_t type, uint16_t value_s, const uint8_t * value, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a Cisco Discovery Protocol (CDP) header. Cisco Systems designed CDP to aid in the network management of adjacent Cisco devices. The CDP protocol specifies data by using a type/length/value (TLV) setup. The first TLV can specified by using the functions type, length, and value arguments. To specify additional TLVs, the programmer could either use the payload interface or <b>libnet_build_data()</b> to construct them.</p>
<p><b>Parameters</b></p>
<p><i>version</i> CDP version
<br/>
<i>ttl</i> time to live (time information should be cached by recipient)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>type</i> type of data contained in value
<br/>
<i>value_s</i> length of value argument
<br/>
<i>value</i> the CDP information string
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_data (const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a generic libnet protocol header. This is useful for including an optional payload to a packet that might need to change repeatedly inside of a loop. This won't work for TCP or IP payload, they have special types (this is probably a bug).</p>
<p><b>Parameters</b></p>
<p><i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_dhcpv4 (uint8_t opcode, uint8_t htype, uint8_t hlen, uint8_t hopcount, uint32_t xid, uint16_t secs, uint16_t flags, uint32_t cip, uint32_t yip, uint32_t sip, uint32_t gip, const uint8_t * chaddr, const char * sname, const char * file, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>opcode</i>
<br/>
<i>htype</i>
<br/>
<i>hlen</i>
<br/>
<i>hopcount</i>
<br/>
<i>xid</i>
<br/>
<i>secs</i>
<br/>
<i>flags</i>
<br/>
<i>cip</i>
<br/>
<i>yip</i>
<br/>
<i>sip</i>
<br/>
<i>gip</i>
<br/>
<i>chaddr</i> client hardware address, length is hlen
<br/>
<i>sname</i> server host name, a null terminated string
<br/>
<i>file</i> boot file name, a null terminated string
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_dnsv4 (uint16_t h_len, uint16_t id, uint16_t flags, uint16_t num_q, uint16_t num_anws_rr, uint16_t num_auth_rr, uint16_t num_addi_rr, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1035 version 4 DNS header. Additional DNS payload information should be specified using the payload interface.</p>
<p><b>Parameters</b></p>
<p><i>h_len</i>
<br/>
<i>id</i> DNS packet id
<br/>
<i>flags</i> control flags
<br/>
<i>num_q</i> number of questions
<br/>
<i>num_anws_rr</i> number of answer resource records
<br/>
<i>num_auth_rr</i> number of authority resource records
<br/>
<i>num_addi_rr</i> number of additional resource records
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_egre (uint16_t fv, uint16_t type, uint16_t sum, uint16_t offset, uint32_t key, uint32_t seq, uint16_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Generic Routing Encapsulation (GRE - RFC 1701) is used to encapsulate any protocol. Hence, the IP part of the packet is usually referred as 'delivery header'. It is then followed by the GRE header and finally the encapsulated packet (IP or whatever). As GRE is very modular, the first GRE header describes the structure of the header, using bits and flag to specify which fields will be present in the header.</p>
<p><b>Parameters</b></p>
<p><i>fv</i> the 16 0 to 7: which fields are included in the header (checksum, seq. number, key, ...), bits 8 to 12: flag, bits 13 to 15: version.
<br/>
<i>type</i> which protocol is encapsulated (PPP, IP, ...)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill).
<br/>
<i>offset</i> byte offset from the start of the routing field to the first byte of the SRE
<br/>
<i>key</i> inserted by the encapsulator to authenticate the source
<br/>
<i>seq</i> sequence number used by the receiver to sort the packets
<br/>
<i>len</i> size of the GRE packet
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ethernet (const uint8_t * dst, const uint8_t * src, uint16_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Ethernet header. The RFC 894 Ethernet II header is almost identical to the IEEE 802.3 header, with the exception that the field immediately following the source address holds the layer 3 protocol (as opposed to frame's length). You should only use this function when libnet is initialized with the LIBNET_LINK interface.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> destination ethernet address
<br/>
<i>src</i> source ethernet address
<br/>
<i>type</i> upper layer protocol type
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_fddi (uint8_t fc, const uint8_t * dst, const uint8_t * src, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t * oui, uint16_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a Fiber Distributed Data Interface (FDDI) header.</p>
<p><b>Parameters</b></p>
<p><i>fc</i> class format and priority
<br/>
<i>dst</i> destination fddi address
<br/>
<i>src</i> source fddi address
<br/>
<i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>cf</i> cf
<br/>
<i>oui</i> 3 byte IEEE organizational code
<br/>
<i>type</i> upper layer protocol
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_gre (uint16_t fv, uint16_t type, uint16_t sum, uint16_t offset, uint32_t key, uint32_t seq, uint16_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Generic Routing Encapsulation (GRE - RFC 1701) is used to encapsulate any protocol. Hence, the IP part of the packet is usually referred as 'delivery header'. It is then followed by the GRE header and finally the encapsulated packet (IP or whatever). As GRE is very modular, the first GRE header describes the structure of the header, using bits and flag to specify which fields will be present in the header.</p>
<p><b>Parameters</b></p>
<p><i>fv</i> the 16 0 to 7: which fields are included in the header (checksum, seq. number, key, ...), bits 8 to 12: flag, bits 13 to 15: version.
<br/>
<i>type</i> which protocol is encapsulated (PPP, IP, ...)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill).
<br/>
<i>offset</i> byte offset from the start of the routing field to the first byte of the SRE
<br/>
<i>key</i> inserted by the encapsulator to authenticate the source
<br/>
<i>seq</i> sequence number used by the receiver to sort the packets
<br/>
<i>len</i> size of the GRE packet
<br/>
<i>payload</i>
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_gre_last_sre (libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_gre_sre (uint16_t af, uint8_t offset, uint8_t length, uint8_t * routing, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>af</i>
<br/>
<i>offset</i>
<br/>
<i>length</i>
<br/>
<i>routing</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_hsrp (uint8_t version, uint8_t opcode, uint8_t state, uint8_t hello_time, uint8_t hold_time, uint8_t priority, uint8_t group, uint8_t reserved, uint8_t authdata[HSRP_AUTHDATA_LENGTH], uint32_t virtual_ip, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a HSRP header. HSRP is a Cisco proprietary protocol defined in RFC 2281</p>
<p><b>Parameters</b></p>
<p><i>version</i> version of the HSRP messages
<br/>
<i>opcode</i> type of message
<br/>
<i>state</i> current state of the router
<br/>
<i>hello_time</i> period in seconds between hello messages
<br/>
<i>hold_time</i> seconds that the current hello message is valid
<br/>
<i>priority</i> priority for the election process
<br/>
<i>group</i> standby group
<br/>
<i>reserved</i> reserved field
<br/>
<i>authdata</i> password
<br/>
<i>virtual_ip</i> virtual ip address
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_echo (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>At the moment, this function is not implemented.</p>
<p>This stub may be useful in feature to let to the user build the LLDPDU in one function by passing corresponding arguments. Builds an IP version 4 RFC 792 Internet Control Message Protocol (ICMP) echo request/reply header</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_ECHOREPLY or ICMP_ECHO)
<br/>
<i>code</i> code of ICMP packet (should be 0)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>id</i> identification number
<br/>
<i>seq</i> packet sequence number
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_mask (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint32_t mask, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 4 RFC 792 Internet Control Message Protocol (ICMP) IP netmask request/reply header.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_MASKREQ or ICMP_MASKREPLY)
<br/>
<i>code</i> code of ICMP packet (should be 0)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>id</i> identification number
<br/>
<i>seq</i> packet sequence number
<br/>
<i>mask</i> subnet mask
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_redirect (uint8_t type, uint8_t code, uint16_t sum, uint32_t gateway, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 4 RFC 792 Internet Message Control Protocol (ICMP) redirect header. The IP header that caused the error message should be built by a previous call to <b>libnet_build_ipv4()</b>.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_REDIRECT)
<br/>
<i>code</i> code of ICMP packet (should be one of the four redirect codes)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>gateway</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_timeexceed (uint8_t type, uint8_t code, uint16_t sum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 4 RFC 792 Internet Control Message Protocol (ICMP) time exceeded header. The IP header that caused the error message should be built by a previous call to <b>libnet_build_ipv4()</b>.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_TIMXCEED)
<br/>
<i>code</i> code of ICMP packet (ICMP_TIMXCEED_INTRANS / ICMP_TIMXCEED_REASS)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_timestamp (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint32_t otime, uint32_t rtime, uint32_t ttime, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 4 RFC 792 Internet Control Message Protocol (ICMP) timestamp request/reply header.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_TSTAMP or ICMP_TSTAMPREPLY)
<br/>
<i>code</i> code of ICMP packet (should be 0)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>id</i> identification number
<br/>
<i>seq</i> sequence number
<br/>
<i>otime</i> originate timestamp
<br/>
<i>rtime</i> receive timestamp
<br/>
<i>ttime</i> transmit timestamp
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv4_unreach (uint8_t type, uint8_t code, uint16_t sum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 4 RFC 792 Internet Control Message Protocol (ICMP) unreachable header. The IP header that caused the error message should be built by a previous call to <b>libnet_build_ipv4()</b>.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP_UNREACH)
<br/>
<i>code</i> code of ICMP packet (should be one of the 16 unreachable codes)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv6_echo (uint8_t type, uint8_t code, uint16_t sum, uint16_t id, uint16_t seq, uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 6 RFC 4443 Internet Control Message Protocol (ICMP) echo or echo reply header.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP6_ECHO_REQUEST or ICMP6_ECHO_REPLY)
<br/>
<i>code</i> code of ICMP packet (should be zero)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>id</i> echo id number
<br/>
<i>seq</i> echo sequence number
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_nadv (uint8_t type, uint8_t code, uint16_t sum, uint32_t flags, struct libnet_in6_addr target, uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 6 RFC 2461 Internet Control Message Protocol (ICMP) NDP neighbour advertisement header. Could be used with <b>libnet_build_icmpv6_ndp_opt()</b> and ND_OPT_TARGET_LINKADDR.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ND_NEIGHBOR_ADVERT)
<br/>
<i>code</i> code of ICMP packet (should be zero)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>flags</i> should be a bitwise or of any applicable ND_NA_FLAG_* flags
<br/>
<i>target</i> target ipv6 address
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_nsol (uint8_t type, uint8_t code, uint16_t sum, struct libnet_in6_addr target, uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 6 RFC 2461 Internet Control Message Protocol (ICMP) NDP neighbour solicitation header. Could be used with <b>libnet_build_icmpv6_ndp_opt()</b> and ICMPV6_NDP_OPT_SLLA.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ND_NEIGHBOR_SOLICIT)
<br/>
<i>code</i> code of ICMP packet (should be zero)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>target</i> target ipv6 address
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv6_ndp_opt (uint8_t type, uint8_t * option, uint32_t option_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds ICMPv6 NDP options.</p>
<p><b>Parameters</b></p>
<p><i>type</i> one of ND_OPT_* types
<br/>
<i>option</i> option data
<br/>
<i>option_s</i> size of option data (will be padded out to an 8-byte boundary)
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_icmpv6_unreach (uint8_t type, uint8_t code, uint16_t sum, uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IP version 6 RFC 4443 Internet Control Message Protocol (ICMP) unreachable header. The IP header that caused the error message should be built by a previous call to <b>libnet_build_ipv6()</b>.</p>
<p><b>Parameters</b></p>
<p><i>type</i> type of ICMP packet (should be ICMP6_DST_UNREACH)
<br/>
<i>code</i> code of ICMP packet (should be one of the 5 ICMP6_DST_UNREACH_* codes)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_igmp (uint8_t type, uint8_t reserved, uint16_t sum, uint32_t ip, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 1112 Internet Group Membership Protocol (IGMP) header.</p>
<p><b>Parameters</b></p>
<p><i>type</i> packet type
<br/>
<i>reserved</i> (should be 0 for IGMPv1)
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>ip</i> IPv4 address (in standard/network byte order)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p>
<p><b>Note</b></p>
 <h3>LIBNET_API libnet_ptag_t libnet_build_ipsec_ah (uint8_t nh, uint8_t len, uint16_t res, uint32_t spi, uint32_t seq, uint32_t auth, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Internet Protocol Security Authentication header.</p>
<p><b>Parameters</b></p>
<p><i>nh</i> next header
<br/>
<i>len</i> payload length
<br/>
<i>res</i> reserved
<br/>
<i>spi</i> security parameter index
<br/>
<i>seq</i> sequence number
<br/>
<i>auth</i> authentication data
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipsec_esp_ftr (uint8_t len, uint8_t nh, int8_t * auth, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Internet Protocol Security Encapsulating Security Payload footer.</p>
<p><b>Parameters</b></p>
<p><i>len</i> padding length
<br/>
<i>nh</i> next header
<br/>
<i>auth</i> authentication data
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipsec_esp_hdr (uint32_t spi, uint32_t seq, uint32_t iv, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Internet Protocol Security Encapsulating Security Payload header.</p>
<p><b>Parameters</b></p>
<p><i>spi</i> security parameter index
<br/>
<i>seq</i> ESP sequence number
<br/>
<i>iv</i> initialization vector
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv4 (uint16_t ip_len, uint8_t tos, uint16_t id, uint16_t frag, uint8_t ttl, uint8_t prot, uint16_t sum, uint32_t src, uint32_t dst, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 4 RFC 791 Internet Protocol (IP) header.</p>
<p><b>Parameters</b></p>
<p><i>ip_len</i> total length of the IP packet including all subsequent data (subsequent data includes any IP options and IP options padding)
<br/>
<i>tos</i> type of service bits
<br/>
<i>id</i> IP identification number
<br/>
<i>frag</i> fragmentation bits and offset
<br/>
<i>ttl</i> time to live in the network
<br/>
<i>prot</i> upper layer protocol
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>src</i> source IPv4 address (little endian)
<br/>
<i>dst</i> destination IPv4 address (little endian)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv4_options (const uint8_t * options, uint32_t options_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an version 4 Internet Protocol (IP) options header. The function expects options to be a valid IP options string of size options_s, no larger than 40 bytes (the maximum size of an options string).</p>
<p>When building a chain, the options must be built, then the IPv4 header.</p>
<p>When updating a chain, if the block following the options is an IPv4 header, it's total length and header length will be updated if the options block size changes.</p>
<p><b>Parameters</b></p>
<p><i>options</i> byte string of IP options (it will be padded up to be an integral multiple of 32-bit words).
<br/>
<i>options_s</i> length of options string
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv6 (uint8_t tc, uint32_t fl, uint16_t len, uint8_t nh, uint8_t hl, struct libnet_in6_addr src, struct libnet_in6_addr dst, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 6 RFC 2460 Internet Protocol (IP) header.</p>
<p><b>Parameters</b></p>
<p><i>tc</i> traffic class
<br/>
<i>fl</i> flow label
<br/>
<i>len</i> total length of the IP packet
<br/>
<i>nh</i> next header
<br/>
<i>hl</i> hop limit
<br/>
<i>src</i> source IPv6 address
<br/>
<i>dst</i> destination IPv6 address
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv6_destopts (uint8_t nh, uint8_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 6 RFC 2460 Internet Protocol (IP) destination options header. This function is special in that it uses the payload interface to include the options data. The application programmer will build an IPv6 options byte string and pass it to the function using the payload interface.</p>
<p><b>Parameters</b></p>
<p><i>nh</i> next header
<br/>
<i>len</i> length of the header in 8-byte octets not including the first 8 octets
<br/>
<i>payload</i> options payload
<br/>
<i>payload_s</i> payload length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv6_frag (uint8_t nh, uint8_t reserved, uint16_t frag, uint32_t id, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 6 RFC 2460 Internet Protocol (IP) fragmentation header.</p>
<p><b>Parameters</b></p>
<p><i>nh</i> next header
<br/>
<i>reserved</i> unused value... OR IS IT!
<br/>
<i>frag</i> fragmentation bits (ala ipv4)
<br/>
<i>id</i> packet identification
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv6_hbhopts (uint8_t nh, uint8_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 6 RFC 2460 Internet Protocol (IP) hop by hop options header. This function is special in that it uses the payload interface to include the options data. The application programmer will build an IPv6 hop by hop options byte string and pass it to the function using the payload interface.</p>
<p><b>Parameters</b></p>
<p><i>nh</i> next header
<br/>
<i>len</i> length of the header in 8-byte octets not including the first 8 octets
<br/>
<i>payload</i> options payload
<br/>
<i>payload_s</i> payload length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ipv6_routing (uint8_t nh, uint8_t len, uint8_t rtype, uint8_t segments, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a version 6 RFC 2460 Internet Protocol (IP) routing header. This function is special in that it uses the payload interface to include the 'type-specific data'; that is the routing information. Most often this will be a number of 128-bit IPv6 addresses. The application programmer will build a byte string of IPv6 address and pass them to the function using the payload interface.</p>
<p><b>Parameters</b></p>
<p><i>nh</i> next header
<br/>
<i>len</i> length of the header in 8-byte octets not including the first 8 octets
<br/>
<i>rtype</i> routing header type
<br/>
<i>segments</i> number of routing segments that follow
<br/>
<i>payload</i> optional payload of routing information
<br/>
<i>payload_s</i> payload length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_isl (uint8_t * dhost, uint8_t type, uint8_t user, uint8_t * shost, uint16_t len, const uint8_t * snap, uint16_t vid, uint16_t portindex, uint16_t reserved, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a Cisco Inter-Switch Link (ISL) header.</p>
<p><b>Parameters</b></p>
<p><i>dhost</i> destination address (should be 01:00:0c:00:00)
<br/>
<i>type</i> type of frame
<br/>
<i>user</i> user defined data
<br/>
<i>shost</i> source mac address
<br/>
<i>len</i> total length of the encapsulated packet less 18 bytes
<br/>
<i>snap</i> SNAP information (0xaaaa03 + vendor code)
<br/>
<i>vid</i> 15 bit VLAN ID, 1 bit BPDU or CDP indicator
<br/>
<i>portindex</i> port index
<br/>
<i>reserved</i> used for FDDI and token ring
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_link (const uint8_t * dst, const uint8_t * src, const uint8_t * oui, uint16_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a link layer header for an initialized l. The function determines the proper link layer header format from how l was initialized. The function current supports Ethernet and Token Ring link layers.</p>
<p><b>Parameters</b></p>
<p><i>dst</i> the destination MAC address
<br/>
<i>src</i> the source MAC address
<br/>
<i>oui</i> Organizationally Unique Identifier (unused for Ethernet)
<br/>
<i>type</i> the upper layer protocol type
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_lldp_chassis (const uint8_t subtype, const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a LLDP Chassis ID TLV. The Chassis ID TLV is the <i>first</i> mandatory TLV in the LLDPDU.</p>
<p><b>Parameters</b></p>
<p><i>subtype</i> Chassis ID Subtype
<br/>
<i>value</i> the Chassis ID string
<br/>
<i>value_s</i> length of value argument
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_lldp_end (libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a LLDP End of LLDPDU TLV. The End of LLDPDU TLV used to mark the end of the TLV sequence in LLDPDU. Is a 2 octet all-zero TLV</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_lldp_org_spec (const uint8_t * value, const uint16_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a LLDP Organization Specific TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> the TLV information string
<br/>
<i>value_s</i> length of value argument
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_lldp_port (const uint8_t subtype, const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a LLDP Port ID TLV. The Port ID TLV is the <i>second</i> mandatory TLV in the LLDPDU.</p>
<p><b>Parameters</b></p>
<p><i>subtype</i> Port ID Subtype
<br/>
<i>value</i> the Port ID string
<br/>
<i>value_s</i> length of value argument
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_lldp_ttl (const uint16_t ttl, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a LLDP TTL TLV. The TTL TLV is the <i>third</i> mandatory TLV in the LLDPDU.</p>
<p><b>Parameters</b></p>
<p><i>ttl</i> number of seconds
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_mpls (uint32_t label, uint8_t experimental, uint8_t bos, uint8_t ttl, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 3032 Multi-Protocol Label Switching (MPLS) header.</p>
<p><b>Parameters</b></p>
<p><i>label</i> 20-bit label value
<br/>
<i>experimental</i> 3-bit reserved field
<br/>
<i>bos</i> 1-bit bottom of stack identifier
<br/>
<i>ttl</i> time to live
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ntp (uint8_t leap_indicator, uint8_t version, uint8_t mode, uint8_t stratum, uint8_t poll, uint8_t precision, uint16_t delay_int, uint16_t delay_frac, uint16_t dispersion_int, uint16_t dispersion_frac, uint32_t reference_id, uint32_t ref_ts_int, uint32_t ref_ts_frac, uint32_t orig_ts_int, uint32_t orig_ts_frac, uint32_t rec_ts_int, uint32_t rec_ts_frac, uint32_t xmt_ts_int, uint32_t xmt_ts_frac, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 958 Network Time Protocol (NTP) header.</p>
<p><b>Parameters</b></p>
<p><i>leap_indicator</i> the leap indicator
<br/>
<i>version</i> NTP protocol version
<br/>
<i>mode</i> NTP mode
<br/>
<i>stratum</i> stratum
<br/>
<i>poll</i> polling interval
<br/>
<i>precision</i> precision
<br/>
<i>delay_int</i> delay interval
<br/>
<i>delay_frac</i> delay fraction
<br/>
<i>dispersion_int</i> dispersion interval
<br/>
<i>dispersion_frac</i> dispersion fraction
<br/>
<i>reference_id</i> reference id
<br/>
<i>ref_ts_int</i> reference timestamp integer
<br/>
<i>ref_ts_frac</i> reference timestamp fraction
<br/>
<i>orig_ts_int</i> original timestamp integer
<br/>
<i>orig_ts_frac</i> original timestamp fraction
<br/>
<i>rec_ts_int</i> receiver timestamp integer
<br/>
<i>rec_ts_frac</i> receiver timestamp fraction
<br/>
<i>xmt_ts_int</i> transmit timestamp integer
<br/>
<i>xmt_ts_frac</i> transmit timestamp integer
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2 (uint16_t len, uint8_t type, uint32_t rtr_id, uint32_t area_id, uint16_t sum, uint16_t autype, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>len</i>
<br/>
<i>type</i>
<br/>
<i>rtr_id</i>
<br/>
<i>area_id</i>
<br/>
<i>sum</i>
<br/>
<i>autype</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_dbd (uint16_t dgram_len, uint8_t opts, uint8_t type, uint32_t seqnum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>dgram_len</i>
<br/>
<i>opts</i>
<br/>
<i>type</i>
<br/>
<i>seqnum</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_hello (uint32_t netmask, uint16_t interval, uint8_t opts, uint8_t priority, uint32_t dead_int, uint32_t des_rtr, uint32_t bkup_rtr, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>netmask</i>
<br/>
<i>interval</i>
<br/>
<i>opts</i>
<br/>
<i>priority</i>
<br/>
<i>dead_int</i>
<br/>
<i>des_rtr</i>
<br/>
<i>bkup_rtr</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>libnet_ptag_t libnet_build_ospfv2_hello_neighbor (uint32_t netmask, uint16_t interval, uint8_t opts, uint8_t priority, uint32_t dead_int, uint32_t des_rtr, uint32_t bkup_rtr, uint32_t neighbor, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>netmask</i>
<br/>
<i>interval</i>
<br/>
<i>opts</i>
<br/>
<i>priority</i>
<br/>
<i>dead_int</i>
<br/>
<i>des_rtr</i>
<br/>
<i>bkup_rtr</i>
<br/>
<i>neighbor</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa (uint16_t age, uint8_t opts, uint8_t type, uint32_t lsid, uint32_t advrtr, uint32_t seqnum, uint16_t sum, uint16_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>age</i>
<br/>
<i>opts</i>
<br/>
<i>type</i>
<br/>
<i>lsid</i>
<br/>
<i>advrtr</i>
<br/>
<i>seqnum</i>
<br/>
<i>sum</i>
<br/>
<i>len</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_as (uint32_t nmask, uint32_t metric, uint32_t fwdaddr, uint32_t tag, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>nmask</i>
<br/>
<i>metric</i>
<br/>
<i>fwdaddr</i>
<br/>
<i>tag</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_net (uint32_t nmask, uint32_t rtrid, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>nmask</i>
<br/>
<i>rtrid</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_rtr (uint16_t flags, uint16_t num, uint32_t id, uint32_t data, uint8_t type, uint8_t tos, uint16_t metric, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>flags</i>
<br/>
<i>num</i>
<br/>
<i>id</i>
<br/>
<i>data</i>
<br/>
<i>type</i>
<br/>
<i>tos</i>
<br/>
<i>metric</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsa_sum (uint32_t nmask, uint32_t metric, uint32_t tos, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>nmask</i>
<br/>
<i>metric</i>
<br/>
<i>tos</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsr (uint32_t type, uint32_t lsid, uint32_t advrtr, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>type</i>
<br/>
<i>lsid</i>
<br/>
<i>advrtr</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_ospfv2_lsu (uint32_t num, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p><b>Parameters</b></p>
<p><i>num</i>
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_rip (uint8_t cmd, uint8_t version, uint16_t rd, uint16_t af, uint16_t rt, uint32_t addr, uint32_t mask, uint32_t next_hop, uint32_t metric, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a Routing Information Protocol header (RFCs 1058 and 2453).</p>
<p><b>Parameters</b></p>
<p><i>cmd</i> command
<br/>
<i>version</i> protocol version
<br/>
<i>rd</i> version one: 0, version two: routing domain
<br/>
<i>af</i> address family
<br/>
<i>rt</i> version one: 0, version two: route tag
<br/>
<i>addr</i> IPv4 address
<br/>
<i>mask</i> version one: 0, version two: subnet mask
<br/>
<i>next_hop</i> version one: 0, version two: next hop address
<br/>
<i>metric</i> routing metric
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_rpc_call (uint32_t rm, uint32_t xid, uint32_t prog_num, uint32_t prog_vers, uint32_t procedure, uint32_t cflavor, uint32_t clength, uint8_t * cdata, uint32_t vflavor, uint32_t vlength, const uint8_t * vdata, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an Remote Procedure Call (Version 2) Call message header as specified in RFC 1831. This builder provides the option for specifying the record marking which is required when used with streaming protocols (TCP).</p>
<p><b>Parameters</b></p>
<p><i>rm</i> record marking indicating the position in a stream, 0 otherwise
<br/>
<i>xid</i> transaction identifier used to link calls and replies
<br/>
<i>prog_num</i> remote program specification typically between 0 - 1fffffff
<br/>
<i>prog_vers</i> remote program version specification
<br/>
<i>procedure</i> procedure to be performed by remote program
<br/>
<i>cflavor</i> authentication credential type
<br/>
<i>clength</i> credential length (should be 0)
<br/>
<i>cdata</i> opaque credential data (currently unused)
<br/>
<i>vflavor</i> authentication verifier type
<br/>
<i>vlength</i> verifier length (should be 0)
<br/>
<i>vdata</i> opaque verifier data (currently unused)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_sebek (uint32_t magic, uint16_t version, uint16_t type, uint32_t counter, uint32_t time_sec, uint32_t time_usec, uint32_t pid, uint32_t uid, uint32_t fd, uint8_t cmd[SEBEK_CMD_LENGTH], uint32_t length, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a Sebek header. The Sebek protocol was designed by the Honeynet Project as a transport mechanism for post-intrusion forensic data. More information may be found here: http://www.honeynet.org/papers/sebek.pdf.</p>
<p><b>Parameters</b></p>
<p><i>magic</i> identify packets that should be hidden
<br/>
<i>version</i> protocol version, currently 1
<br/>
<i>type</i> type of record (read data is type 0, write data is type 1)
<br/>
<i>counter</i> PDU counter used to identify when packet are lost
<br/>
<i>time_sec</i> seconds since EPOCH according to the honeypot
<br/>
<i>time_usec</i> residual microseconds
<br/>
<i>pid</i> PID
<br/>
<i>uid</i> UID
<br/>
<i>fd</i> FD
<br/>
<i>cmd</i> 12 first characters of the command
<br/>
<i>length</i> length in bytes of the PDU's body
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_stp_conf (uint16_t id, uint8_t version, uint8_t bpdu_type, uint8_t flags, const uint8_t * root_id, uint32_t root_pc, const uint8_t * bridge_id, uint16_t port_id, uint16_t message_age, uint16_t max_age, uint16_t hello_time, uint16_t f_delay, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.1d Spanning Tree Protocol (STP) configuration header. STP frames are usually encapsulated inside of an 802.2 + 802.3 frame combination.</p>
<p><b>Parameters</b></p>
<p><i>id</i> protocol id
<br/>
<i>version</i> protocol version
<br/>
<i>bpdu_type</i> bridge protocol data unit type
<br/>
<i>flags</i> flags
<br/>
<i>root_id</i> root id
<br/>
<i>root_pc</i> root path cost
<br/>
<i>bridge_id</i> bridge id
<br/>
<i>port_id</i> port id
<br/>
<i>message_age</i> message age
<br/>
<i>max_age</i> max age
<br/>
<i>hello_time</i> hello time
<br/>
<i>f_delay</i> forward delay
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_stp_tcn (uint16_t id, uint8_t version, uint8_t bpdu_type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an IEEE 802.1d Spanning Tree Protocol (STP) topology change notification header. STP frames are usually encapsulated inside of an 802.2 + 802.3 frame combination.</p>
<p><b>Parameters</b></p>
<p><i>id</i> protocol id
<br/>
<i>version</i> protocol version
<br/>
<i>bpdu_type</i> bridge protocol data unit type
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_tcp (uint16_t sp, uint16_t dp, uint32_t seq, uint32_t ack, uint8_t control, uint16_t win, uint16_t sum, uint16_t urg, uint16_t len, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 793 Transmission Control Protocol (TCP) header.</p>
<p><b>Parameters</b></p>
<p><i>sp</i> source port
<br/>
<i>dp</i> destination port
<br/>
<i>seq</i> sequence number
<br/>
<i>ack</i> acknowledgement number
<br/>
<i>control</i> control flags
<br/>
<i>win</i> window size
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>urg</i> urgent pointer
<br/>
<i>len</i> total length of the TCP packet (for checksum calculation)
<br/>
<i>payload</i>
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_tcp_options (const uint8_t * options, uint32_t options_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 793 Transmission Control Protocol (TCP) options header. The function expects options to be a valid TCP options string of size options_s, which is no larger than 40 bytes (the maximum size of an options string). The function checks to ensure that the packet consists of a TCP header preceded by an IPv4 header, and that the addition of the options string would not result in a packet larger than 65,535 bytes (IPMAXPACKET). The function counts up the number of 32-bit words in the options string and adjusts the TCP header length value as necessary.</p>
<p><b>Parameters</b></p>
<p><i>options</i> byte string of TCP options
<br/>
<i>options_s</i> length of options string
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_token_ring (uint8_t ac, uint8_t fc, const uint8_t * dst, const uint8_t * src, uint8_t dsap, uint8_t ssap, uint8_t cf, const uint8_t * oui, uint16_t type, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds a token ring header.</p>
<p><b>Parameters</b></p>
<p><i>ac</i> access control
<br/>
<i>fc</i> frame control
<br/>
<i>dst</i> destination address
<br/>
<i>src</i> source address
<br/>
<i>dsap</i> destination service access point
<br/>
<i>ssap</i> source service access point
<br/>
<i>cf</i> control field
<br/>
<i>oui</i> Organizationally Unique Identifier
<br/>
<i>type</i> upper layer protocol type
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_device_id (const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Device ID TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> device id(ASCII character string)
<br/>
<i>value_s</i> device id(ASCII character string) length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_device_name (const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Device Name TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> device name(ASCII character string)
<br/>
<i>value_s</i> device name length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_echo (const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Echo TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> list of ID pairs
<br/>
<i>value_s</i> ID pairs length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_hdr (uint8_t version, uint8_t opcode, uint8_t flags, uint8_t checksum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) header. UDLD frames are usually encapsulated inside of an 802.2 + 802.3 frame combination.</p>
<p><b>Parameters</b></p>
<p><i>version</i> UDLD PDU version number
<br/>
<i>opcode</i> operation code
<br/>
<i>flags</i> flags
<br/>
<i>checksum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_message_interval (const uint8_t * value, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Message Interval TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> time interval(8-bit unsigned integer)
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_port_id (const uint8_t * value, const uint8_t value_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Port ID TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> port id(ASCII character string)
<br/>
<i>value_s</i> port id(ASCII character string) length
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_sequence_number (const uint8_t * value, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Sequence Number TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> sequence number(32-bit unsigned integer)
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udld_timeout_interval (const uint8_t * value, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an UniDirectional Link Detection(UDLD) Timeout Interval TLV.</p>
<p><b>Parameters</b></p>
<p><i>value</i> timeout interval(8-bit unsigned integer)
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_udp (uint16_t sp, uint16_t dp, uint16_t len, uint16_t sum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 768 User Datagram Protocol (UDP) header.</p>
<p><b>Parameters</b></p>
<p><i>sp</i> source port
<br/>
<i>dp</i> destination port
<br/>
<i>len</i> total length of the UDP packet
<br/>
<i>sum</i> checksum (0 for libnet to auto-fill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API libnet_ptag_t libnet_build_vrrp (uint8_t version, uint8_t type, uint8_t vrouter_id, uint8_t priority, uint8_t ip_count, uint8_t auth_type, uint8_t advert_int, uint16_t sum, const uint8_t * payload, uint32_t payload_s, libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Builds an RFC 2338 Virtual Router Redundacy Protool (VRRP) header. Use the payload interface to specify address and authentication information. To build a 'legal' packet, the destination IPv4 address should be the multicast * address 224.0.0.18, the IP TTL should be set to 255, and the IP protocol should be set to 112.</p>
<p><b>Parameters</b></p>
<p><i>version</i> VRRP version (should be 2)
<br/>
<i>type</i> VRRP packet type (should be 1 -- ADVERTISEMENT)
<br/>
<i>vrouter_id</i> virtual router identification
<br/>
<i>priority</i> priority (higher numbers indicate higher priority)
<br/>
<i>ip_count</i> number of IPv4 addresses contained in this advertisement
<br/>
<i>auth_type</i> type of authentication (0, 1, 2 -- see RFC)
<br/>
<i>advert_int</i> interval between advertisements
<br/>
<i>sum</i> checksum (0 for libnet to autofill)
<br/>
<i>payload</i> optional payload or NULL
<br/>
<i>payload_s</i> payload length or 0
<br/>
<i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> protocol tag to modify an existing header, 0 to build a new one</p>
<p><b>Returns</b></p>
<p>protocol tag value on success</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h3>LIBNET_API void libnet_clear_packet (libnet_t * l)</h3>
<p>Clears the current packet referenced and frees all pblocks. Should be called when the programmer want to send a completely new packet of a different type using the same context.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p> <h3>int libnet_cq_add (libnet_t * l, char * label)</h3>
<p>[Context Queue] Adds a new context to the libnet context queue. If no queue exists, this function will create the queue and add the specified libnet context as the first entry on the list. The functions checks to ensure niether l nor label are NULL, and that label doesn't refer to an existing context already in the queue. Additionally, l should refer to a libnet context previously initialized with a call to <b>libnet_init()</b>. If the context queue in write locked, this function will fail.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>label</i> a canonical name given to recognize the new context, no longer than LIBNET_LABEL_SIZE</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API void libnet_cq_destroy (void)</h3>
<p>[Context Queue] Destroys the entire context queue, calling <b>libnet_destroy()</b> on each member context.</p> <h3>LIBNET_API uint32_t libnet_cq_end_loop (void)</h3>
<p>[Context Queue] Cleanup from iterating through the context queue.</p>
<p><b>Return values</b></p>
<p><i>1</i> Cleanup completed OK
<br/>
<i>0</i> failed clearing the write lock</p> <h3>LIBNET_API libnet_t * libnet_cq_find_by_label (char * label)</h3>
<p>[Context Queue] Locates a libnet context from the queue, indexed by a canonical label.</p>
<p><b>Parameters</b></p>
<p><i>label</i> canonical label of the libnet context to retrieve</p>
<p><b>Returns</b></p>
<p>the expected libnet context</p>
<p><b>Return values</b></p>
<p><i>NULL</i> on failure</p> <h3>LIBNET_API const char * libnet_cq_getlabel (libnet_t * l)</h3>
<p>[Context Queue] Returns the canonical label associated with the context.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>pointer to the libnet context's label</p> <h3>LIBNET_API libnet_t * libnet_cq_head (void)</h3>
<p>[Context Queue] Intiailizes the interator interface and set a write lock on the entire queue. This function is intended to be called just prior to interating through the entire list of contexts (with the probable intent of inject a series of packets in rapid succession). This function is often used as per the following:</p>
<p>for (l = <b>libnet_cq_head()</b>; <b>libnet_cq_last()</b>; l = <b>libnet_cq_next()</b>) { ... }</p>
<p>Much of the time, the application programmer will use the iterator as it is written above; as such, libnet provides a macro to do exactly that, <b>for_each_context_in_cq(l)</b>. Warning: do not call the iterator more than once in a single loop.</p>
<p><b>Returns</b></p>
<p>the head of the context queue</p> <h3>LIBNET_API int libnet_cq_last (void)</h3>
<p>[Context Queue] Check whether the iterator is at the last context in the queue.</p>
<p><b>Return values</b></p>
<p><i>1</i> if at the end of the context queue
<br/>
<i>0</i> otherwise</p> <h3>LIBNET_API libnet_t * libnet_cq_next (void)</h3>
<p>[Context Queue] Get next context from the context queue.</p>
<p><b>Returns</b></p>
<p>the next context from the context queue</p> <h3>LIBNET_API libnet_t * libnet_cq_remove (libnet_t * l)</h3>
<p>[Context Queue] Removes a specified context from the libnet context queue by specifying the libnet context pointer. Note the function will remove the specified context from the context queue and cleanup internal memory from the queue, it is up to the application programmer to free the returned libnet context with a call to <b>libnet_destroy()</b>. Also, as it is not necessary to keep the libnet context pointer when initially adding it to the context queue, most application programmers will prefer to refer to entries on the context queue by canonical name and would use <b>libnet_cq_remove_by_label()</b>. If the context queue is write locked, this function will fail.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>the pointer to the removed libnet context</p>
<p><b>Return values</b></p>
<p><i>NULL</i> on failure</p> <h3>LIBNET_API libnet_t * libnet_cq_remove_by_label (char * label)</h3>
<p>[Context Queue] Removes a specified context from the libnet context queue by specifying the canonical name. Note the function will remove the specified context from the context queue and cleanup internal memory from the queue, it is up to the application programmer to free the returned libnet context with a call to <b>libnet_destroy()</b>. If the context queue is write locked, this function will fail.</p>
<p><b>Parameters</b></p>
<p><i>label</i> canonical name of the context to remove</p>
<p><b>Returns</b></p>
<p>the pointer to the removed libnet context</p>
<p><b>Return values</b></p>
<p><i>NULL</i> on failure</p> <h3>LIBNET_API uint32_t libnet_cq_size (void)</h3>
<p>[Context Queue] Function returns the number of libnet contexts that are in the queue.</p>
<p><b>Returns</b></p>
<p>the number of libnet contexts currently in the queue</p> <h3>LIBNET_API void libnet_destroy (libnet_t * l)</h3>
<p>Shuts down the libnet session referenced by l. It closes the network interface and frees all internal memory structures associated with l.</p>

<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p> <h3>LIBNET_API void libnet_diag_dump_context (libnet_t * l)</h3>
<p>[Diagnostic] Prints the contents of the given context.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p> <h3>void libnet_diag_dump_hex (const uint8_t * packet, uint32_t len, int swap, FILE * stream)</h3>
<p>[Diagnostic] Function prints the contents of the supplied buffer to the supplied stream pointer. Will swap endianness based disposition of mode variable. Useful to be used in conjunction with the advanced interface and a culled packet.</p>
<p><b>Parameters</b></p>
<p><i>packet</i> the packet to print
<br/>
<i>len</i> length of the packet in bytes
<br/>
<i>swap</i> 1 to swap byte order, 0 to not. Counter-intuitively, it is necessary to swap in order to see the byte order as it is on the wire (this may be a bug).
<br/>
<i>stream</i> a stream pointer to print to</p> <h3>LIBNET_API void libnet_diag_dump_pblock (libnet_t * l)</h3>
<p>[Diagnostic] Prints the contents of every pblock.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p> <h3>LIBNET_API char * libnet_diag_dump_pblock_type (uint8_t type)</h3>
<p>[Diagnostic] Returns the canonical name of the pblock type.</p>
<p><b>Parameters</b></p>
<p><i>type</i> pblock type</p>
<p><b>Returns</b></p>
<p>a string representing the pblock type type</p>
<p><b>Return values</b></p>
<p><i>unknown</i> for an unknown value</p> <h3>LIBNET_API struct libnet_ether_addr * libnet_get_hwaddr (libnet_t * l)</h3>
<p>Returns the MAC address for the device libnet was initialized with. If libnet was initialized without a device the function will attempt to find one. If the function fails and returns NULL a call to <b>libnet_geterror()</b> will tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>a pointer to the MAC address or NULL</p> <h3>LIBNET_API uint32_t libnet_get_ipaddr4 (libnet_t * l)</h3>
<p>Returns the IP address for the device libnet was initialized with. If libnet was initialized without a device (in raw socket mode) the function will attempt to find one. If the function fails and returns -1 a call to libnet_geterrror() will tell you why.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>a big endian IP address suitable for use in a libnet_build function</p>
<p><b>Return values</b></p>
<p><i>-1</i></p> <h3>LIBNET_API struct libnet_in6_addr libnet_get_ipaddr6 (libnet_t * l)</h3>
<p>Returns the IPv6 address for the device libnet was initialized with. If libnet was initialized without a device (in raw socket mode) the function will attempt to find one. If the function fails and returns in6addr_error, a call to libnet_geterrror() will tell you why. This function is not yet implemented for Win32 platforms.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Return values</b></p>
<p><i>in6addr_error</i> on failure</p> <h3>LIBNET_API uint32_t libnet_get_prand (int mod)</h3>
<p>Generates an unsigned pseudo-random value within the range specified by mod. LIBNET_PR2 0 - 1 LIBNET_PR8 0 - 255 LIBNET_PR16 0 - 32767 LIBNET_PRu16 0 - 65535 LIBNET_PR32 0 - 2147483647 LIBNET_PRu32 0 - 4294967295</p>
<p><b>Parameters</b></p>
<p><i>mod</i> one the of LIBNET_PR* constants</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API const char * libnet_getdevice (libnet_t * l)</h3>
<p>Returns the canonical name of the device used for packet injection.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>the canonical name of the device used for packet injection. Note it can be NULL without being an error.</p> <h3>LIBNET_API char * libnet_geterror (libnet_t * l)</h3>
<p>Returns the last error set inside of the referenced libnet context. This function should be called anytime a function fails or an error condition is detected inside of libnet.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>an error string or NULL if no error has occurred</p> <h3>LIBNET_API int libnet_getfd (libnet_t * l)</h3>
<p>Returns the FILENO of the file descriptor used for packet injection.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>the file number of the file descriptor used for packet injection</p> <h3>LIBNET_API uint32_t libnet_getgre_length (uint16_t fv)</h3>
<p><b>Parameters</b></p>
<p><i>fv</i> see <b>libnet_build_gre()</b>.</p>
<p><b>Returns</b></p>
<p>size</p>
<p><b>See also</b></p>
<p><b>libnet_build_gre()</b>.</p> <h3>LIBNET_API uint32_t libnet_getpacket_size (libnet_t * l)</h3>
<p>Returns the sum of the size of all of the pblocks inside of l (this should be the resulting packet size).</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>the size of the packet in l</p> <h3>LIBNET_API uint8_t * libnet_getpbuf (libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Returns the pblock buffer contents for the specified ptag; a subsequent call to <b>libnet_getpbuf_size()</b> should be made to determine the size of the buffer.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> the ptag reference number</p>
<p><b>Returns</b></p>
<p>a pointer to the pblock buffer or NULL on error</p> <h3>LIBNET_API uint32_t libnet_getpbuf_size (libnet_t * l, libnet_ptag_t ptag)</h3>
<p>Returns the pblock buffer size for the specified ptag; a previous call to <b>libnet_getpbuf()</b> should be made to pull the actual buffer contents.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> the ptag reference number</p>
<p><b>Returns</b></p>
<p>the size of the pblock buffer</p> <h3>LIBNET_API uint8_t * libnet_hex_aton (const char * s, int * len)</h3>
<p>Takes a colon separated hexidecimal address (from the command line) and returns a bytestring suitable for use in a libnet_build function. Note this function performs an implicit malloc and the return value should be freed after its use.</p>
<p><b>Parameters</b></p>
<p><i>s</i> the string to be parsed
<br/>
<i>len</i> the resulting size of the returned byte string</p>
<p><b>Returns</b></p>
<p>a byte string or NULL on failure</p> <h3>LIBNET_API int libnet_in6_is_error (struct libnet_in6_addr addr)</h3>
<p>Check a libnet_in6_addr structure for identity with in6addr_error.</p>
<p><b>Parameters</b></p>
<p><i>addr</i> address to check</p>
<p><b>Return values</b></p>
<p><i>1</i> if addr is in6addr_error
<br/>
<i>0</i> if it is not</p> <h3>LIBNET_API libnet_t * libnet_init (int injection_type, const char * device, char * err_buf)</h3>
<p>Creates the libnet environment. It initializes the library and returns a libnet context. If the injection_type is LIBNET_LINK or LIBNET_LINK_ADV, the function initializes the injection primitives for the link-layer interface enabling the application programmer to build packets starting at the data-link layer (which also provides more granular control over the IP layer). If libnet uses the link-layer and the device argument is non-NULL, the function attempts to use the specified network device for packet injection. This is either a canonical string that references the device (such as 'eth0' for a 100MB Ethernet card on Linux or 'fxp0' for a 100MB Ethernet card on OpenBSD) or the dots and decimals representation of the device's IP address (192.168.0.1). If device is NULL, libnet attempts to find a suitable device to use. If the injection_type is LIBNET_RAW4 or LIBNET_RAW4_ADV, the function initializes the injection primitives for the IPv4 raw socket interface. The final argument, err_buf, should be a buffer of size LIBNET_ERRBUF_SIZE and holds an error message if the function fails. This function requires root privileges to execute successfully. Upon success, the function returns a valid libnet context for use in later function calls; upon failure, the function returns NULL.</p>
<p><b>Parameters</b></p>
<p><i>injection_type</i> packet injection type (LIBNET_LINK, LIBNET_LINK_ADV, LIBNET_RAW4, LIBNET_RAW4_ADV, LIBNET_RAW6, LIBNET_RAW6_ADV)
<br/>
<i>device</i> the interface to use (NULL and libnet will choose one)
<br/>
<i>err_buf</i> will contain an error message on failure</p>
<p><b>Returns</b></p>
<p>libnet context ready for use or NULL on error.</p> <h3>LIBNET_API uint32_t libnet_name2addr4 (libnet_t * l, const char * host_name, uint8_t use_name)</h3>
<p>Takes a dotted decimal string or a canonical DNS name and returns a network byte ordered IPv4 address. This may incur a DNS lookup if mode is set to LIBNET_RESOLVE and host_name refers to a canonical DNS name. If mode is set to LIBNET_DONT_RESOLVE no DNS lookup will occur. The function can fail if DNS lookup fails or if mode is set to LIBNET_DONT_RESOLVE and host_name refers to a canonical DNS name.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>host_name</i> pointer to a string containing a presentation format host name
<br/>
<i>use_name</i> LIBNET_RESOLVE or LIBNET_DONT_RESOLVE</p>
<p><b>Returns</b></p>
<p>address in network byte order</p>
<p><b>Return values</b></p>
<p><i>-1</i> (2^32 - 1) on error</p> <h3>LIBNET_API struct libnet_in6_addr libnet_name2addr6 (libnet_t * l, const char * host_name, uint8_t use_name)</h3>
<p>Takes a dotted decimal string or a canonical DNS name and returns a network byte ordered IPv6 address. This may incur a DNS lookup if mode is set to LIBNET_RESOLVE and host_name refers to a canonical DNS name. If mode is set to LIBNET_DONT_RESOLVE no DNS lookup will occur. The function can fail if DNS lookup fails or if mode is set to LIBNET_DONT_RESOLVE and host_name refers to a canonical DNS name.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>host_name</i> pointer to a string containing a presentation format host name
<br/>
<i>use_name</i> LIBNET_RESOLVE or LIBNET_DONT_RESOLVE</p>
<p><b>Returns</b></p>
<p>network byte ordered IPv6 address structure</p> <h3>LIBNET_API int libnet_plist_chain_dump (libnet_plist_t * plist)</h3>
<p>Runs through the port list and prints the contents of the port list chain list to stdout.</p>
<p><b>Parameters</b></p>
<p><i>plist</i> previously created portlist</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API char * libnet_plist_chain_dump_string (libnet_plist_t * plist)</h3>
<p>Runs through the port list and prints the contents of the port list chain list to string. This function uses strdup and is not re-entrant. It also has a memory leak and should not really be used.</p>
<p><b>Parameters</b></p>
<p><i>plist</i> previously created portlist</p>
<p><b>Returns</b></p>
<p>a printable string containing the port list contents on success or NULL on error</p> <h3>LIBNET_API int libnet_plist_chain_free (libnet_plist_t * plist)</h3>
<p>Frees all memory associated with port list chain.</p>
<p><b>Parameters</b></p>
<p><i>plist</i> previously created portlist</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API int libnet_plist_chain_new (libnet_t * l, libnet_plist_t ** plist, char * token_list)</h3>
<p>Creates a new port list. Port list chains are useful for TCP and UDP-based applications that need to send packets to a range of ports (contiguous or otherwise). The port list chain, which token_list points to, should contain a series of int8_tacters from the following list: '0123456789,-' of the general format 'x - y, z', where 'xyz' are port numbers between 0 and 65,535. plist points to the front of the port list chain list for use in further libnet_plist_chain() functions. Upon success, the function returns</p>
<dl> 
<dt>1.</dt> 
<dd>Upon failure, the function returns -1 and <b>libnet_geterror()</b> can tell you why.</dd>
</dl>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>plist</i> if successful, will refer to the portlist, if not, NULL
<br/>
<i>token_list</i> string containing the port list primitive</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API int libnet_plist_chain_next_pair (libnet_plist_t * plist, uint16_t * bport, uint16_t * eport)</h3>
<p>Returns the next port list chain pair from the port list chain plist. bport and eport contain the starting port number and ending port number, respectively. Upon success, the function returns 1 and fills in the port variables; however, if the list is empty, the function returns 0 and sets both port variables to 0. Upon failure, the function returns -1.</p>
<p><b>Parameters</b></p>
<p><i>plist</i> previously created portlist
<br/>
<i>bport</i> will contain the beginning port number or 0
<br/>
<i>eport</i> will contain the ending port number or 0</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>0</i> if empty
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API int libnet_seed_prand (libnet_t * l)</h3>
<p>Seeds the pseudo-random number generator.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API void libnet_stats (libnet_t * l, struct libnet_stats * ls)</h3>
<p>Fills in a libnet_stats structure with packet injection statistics (packets written, bytes written, packet sending errors).</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ls</i> pointer to a libnet statistics structure</p> <h3>LIBNET_API int libnet_toggle_checksum (libnet_t * l, libnet_ptag_t ptag, int mode)</h3>
<p>If a given protocol header is built with the checksum field set to '0', by default libnet will calculate the header checksum prior to injection. If the header is set to any other value, by default libnet will not calculate the header checksum. To over-ride this behavior, use <b>libnet_toggle_checksum()</b>. Switches auto-checksumming on or off for the specified ptag. If mode is set to LIBNET_ON, libnet will mark the specified ptag to calculate a checksum for the ptag prior to injection. This assumes that the ptag refers to a protocol that has a checksum field. If mode is set to LIBNET_OFF, libnet will clear the checksum flag and no checksum will be computed prior to injection. This assumes that the programmer will assign a value (zero or otherwise) to the checksum field. Often times this is useful if a precomputed checksum or some other predefined value is going to be used. Note that when libnet is initialized with LIBNET_RAW4, the IPv4 header checksum will always be computed by the kernel prior to injection, regardless of what the programmer sets.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context
<br/>
<i>ptag</i> the ptag reference number
<br/>
<i>mode</i> LIBNET_ON or LIBNET_OFF</p>
<p><b>Return values</b></p>
<p><i>1</i> on success
<br/>
<i>-1</i> on failure</p> <h3>LIBNET_API const char * libnet_version (void)</h3>
<p>Returns the version of libnet.</p>
<p><b>Returns</b></p>
<p>the libnet version</p> <h3>LIBNET_API int libnet_write (libnet_t * l)</h3>
<p>Writes a prebuilt packet to the network. The function assumes that l was previously initialized (via a call to <b>libnet_init()</b>) and that a previously constructed packet has been built inside this context (via one or more calls to the libnet_build* family of functions) and is ready to go. Depending on how libnet was initialized, the function will write the packet to the wire either via the raw or link layer interface. The function will also bump up the internal libnet stat counters which are retrievable via <b>libnet_stats()</b>.</p>
<p><b>Parameters</b></p>
<p><i>l</i> pointer to a libnet context</p>
<p><b>Returns</b></p>
<p>the number of bytes written</p>
<p><b>Return values</b></p>
<p><i>-1</i> on error</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p> <h2>SEE ALSO</h2>
<p>libnet(3)</p> <h2>AUTHORS</h2>
<p>The original author of libnet is Mike D. Schiffman.</p>
<p>libnet has been maintained and extensively enhanced since 2009 by Sam Roberts.</p>
<p>It is maintained by the Libnet Developer Community at GitHub.</p>
<p> &lt;https://github.com/libnet/libnet&gt;</p> <h2>BUGS</h2>
<p>Suggestions, bug reports/fixes, and pull requests, see:</p>
<p> &lt;https://github.com/libnet/libnet/issues&gt;</p> <h2>COPYRIGHT</h2>
<p>libnet is licensed under the 2-Clause BSD License.</p>

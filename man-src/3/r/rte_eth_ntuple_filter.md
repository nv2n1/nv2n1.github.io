---
title: "rte_eth_ntuple_filter(3)"
name: "rte_eth_ntuple_filter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_ntuple_filter/"
description: "rte_eth_ntuple_filter"
---

<p>rte_eth_ntuple_filter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_eth_ctrl.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t flags uint32_t dst_ip uint32_t dst_ip_mask uint32_t src_ip uint32_t src_ip_mask uint16_t dst_port uint16_t dst_port_mask uint16_t src_port uint16_t src_port_mask uint8_t proto uint8_t proto_mask uint8_t tcp_flags uint16_t priority uint16_t queue</p><h2>Detailed Description</h2>
<p>A structure used to define the ntuple filter entry to support RTE_ETH_FILTER_NTUPLE data representation.</p>
<p>Definition at line <b>50</b> of file <b>rte_eth_ctrl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t flags</h3>
<p>Flags from RTE_NTUPLE_FLAGS_*</p>
<p>Definition at line <b>51</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t dst_ip</h3>
<p>Destination IP address in big endian.</p>
<p>Definition at line <b>52</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t dst_ip_mask</h3>
<p>Mask of destination IP address.</p>
<p>Definition at line <b>53</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t src_ip</h3>
<p>Source IP address in big endian.</p>
<p>Definition at line <b>54</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint32_t src_ip_mask</h3>
<p>Mask of destination IP address.</p>
<p>Definition at line <b>55</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t dst_port</h3>
<p>Destination port in big endian.</p>
<p>Definition at line <b>56</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t dst_port_mask</h3>
<p>Mask of destination port.</p>
<p>Definition at line <b>57</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t src_port</h3>
<p>Source Port in big endian.</p>
<p>Definition at line <b>58</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t src_port_mask</h3>
<p>Mask of source port.</p>
<p>Definition at line <b>59</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t proto</h3>
<p>L4 protocol.</p>
<p>Definition at line <b>60</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t proto_mask</h3>
<p>Mask of L4 protocol.</p>
<p>Definition at line <b>61</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint8_t tcp_flags</h3>
<p>tcp_flags only meaningful when the proto is TCP. The packet matched above ntuple fields and contain any set bit in tcp_flags will hit this filter.</p>
<p>Definition at line <b>65</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t priority</h3>
<p>seven levels (001b-111b), 111b is highest, used when more than one filter matches.</p>
<p>Definition at line <b>66</b> of file <b>rte_eth_ctrl.h</b>.</p> <h3>uint16_t queue</h3>
<p>Queue assigned to when match</p>
<p>Definition at line <b>68</b> of file <b>rte_eth_ctrl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

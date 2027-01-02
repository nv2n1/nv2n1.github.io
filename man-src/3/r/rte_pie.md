---
title: "rte_pie(3)"
name: "rte_pie"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pie/"
description: "rte_pie"
---

<p>rte_pie</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pie.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t active uint16_t in_measurement uint32_t departed_bytes_count uint64_t start_measurement uint64_t last_measurement uint64_t qlen uint64_t qlen_bytes uint64_t avg_dq_time uint32_t burst_allowance uint64_t qdelay_old double drop_prob double accu_prob</p><h2>Detailed Description</h2>
<p>PIE run-time data</p>
<p>Definition at line <b>55</b> of file <b>rte_pie.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t active</h3>
<p>Flag for activating/deactivating pie</p>
<p>Definition at line <b>56</b> of file <b>rte_pie.h</b>.</p> <h3>uint16_t in_measurement</h3>
<p>Flag for activation of measurement cycle</p>
<p>Definition at line <b>57</b> of file <b>rte_pie.h</b>.</p> <h3>uint32_t departed_bytes_count</h3>
<p>Number of bytes departed in current measurement cycle</p>
<p>Definition at line <b>58</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t start_measurement</h3>
<p>Time to start to measurement cycle (in cpu cycles)</p>
<p>Definition at line <b>59</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t last_measurement</h3>
<p>Time of last measurement (in cpu cycles)</p>
<p>Definition at line <b>60</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t qlen</h3>
<p>Queue length (packets count)</p>
<p>Definition at line <b>61</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t qlen_bytes</h3>
<p>Queue length (bytes count)</p>
<p>Definition at line <b>62</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t avg_dq_time</h3>
<p>Time averaged dequeue rate (in cpu cycles)</p>
<p>Definition at line <b>63</b> of file <b>rte_pie.h</b>.</p> <h3>uint32_t burst_allowance</h3>
<p>Current burst allowance (bytes)</p>
<p>Definition at line <b>64</b> of file <b>rte_pie.h</b>.</p> <h3>uint64_t qdelay_old</h3>
<p>Old queue delay (bytes)</p>
<p>Definition at line <b>65</b> of file <b>rte_pie.h</b>.</p> <h3>double drop_prob</h3>
<p>Current packet drop probability</p>
<p>Definition at line <b>66</b> of file <b>rte_pie.h</b>.</p> <h3>double accu_prob</h3>
<p>Accumulated packet drop probability</p>
<p>Definition at line <b>67</b> of file <b>rte_pie.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "iflib(4)"
name: "iflib"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iflib/"
description: "iflib – Network Interface Driver Framework"
---

<p><code>iflib</code> – Network Interface Driver Framework</p> <h2>SYNOPSIS</h2>
<pre><code>device pci
device iflib</code></pre><h2>DESCRIPTION</h2>
<p><code>iflib</code> is a framework for network interface drivers for FreeBSD. It is designed to remove a large amount of the boilerplate that is often needed for modern network interface devices, allowing driver authors to focus on the specific code needed for their hardware. This allows for a shared set of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) names, rather than each driver naming them individually.</p> <h2>SYSCTL VARIABLES</h2>
<p>These variables must be set before loading the driver, either via <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or through the use of kenv(1). They are all prefixed by <var>dev.X.Y.iflib.</var> where X is the driver name, and Y is the instance number.</p>
<dl> 
<dt><var>override_nrxds</var></dt> 
<dd>Override the number of RX descriptors for each queue. The value is a comma separated list of positive integers. Some drivers only use a single value, but others may use more. These numbers must be powers of two, and zero means to use the default. Individual drivers may have additional restrictions on allowable values. Defaults to all zeros.</dd> 
<dt><var>override_ntxds</var></dt> 
<dd>Override the number of TX descriptors for each queue. The value is a comma separated list of positive integers. Some drivers only use a single value, but others may use more. These numbers must be powers of two, and zero means to use the default. Individual drivers may have additional restrictions on allowable values. Defaults to all zeros.</dd> 
<dt><var>override_qs_enable</var></dt> 
<dd>When set, allows the number of transmit and receive queues to be different. If not set, the lower of the number of TX or RX queues will be used for both.</dd> 
<dt><var>override_nrxqs</var></dt> 
<dd>Set the number of RX queues. If zero, the number of RX queues is derived from the number of cores on the socket connected to the controller. Defaults to 0.</dd> 
<dt><var>override_ntxqs</var></dt> 
<dd>Set the number of TX queues. If zero, the number of TX queues is derived from the number of cores on the socket connected to the controller.</dd> 
<dt><var>disable_msix</var></dt> 
<dd>Disables MSI-X interrupts for the device.</dd> 
<dt><var>core_offset</var></dt> 
<dd>Specifies a starting core offset to assign queues to. If the value is unspecified or 65535, cores are assigned sequentially across controllers.</dd> 
<dt><var>separate_txrx</var></dt> 
<dd>Requests that RX and TX queues not be paired on the same core. If this is zero or not set, an RX and TX queue pair will be assigned to each core. When set to a non-zero value, TX queues are assigned to cores following the last RX queue.</dd>
</dl>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables can be changed at any time:</p>
<dl> 
<dt><var>tx_abdicate</var></dt> 
<dd>Controls how the transmit ring is serviced. If set to zero, when a frame is submitted to the transmission ring, the same task that is submitting it will service the ring unless there's already a task servicing the TX ring. This ensures that whenever there is a pending transmission, the transmit ring is being serviced. This results in higher transmit throughput. If set to a non-zero value, task returns immediately and the transmit ring is serviced by a different task. This returns control to the caller faster and under high receive load, may result in fewer dropped RX frames.</dd> 
<dt><var>rx_budget</var></dt> 
<dd>Sets the maximum number of frames to be received at a time. Zero (the default) indicates the default (currently 16) should be used.</dd>
</dl>
<p>There are also some global sysctls which can change behaviour for all drivers, and may be changed at any time.</p>
<dl> 
<dt><var>net.iflib.min_tx_latency</var></dt> 
<dd>If this is set to a non-zero value, iflib will avoid any attempt to combine multiple transmits, and notify the hardware as quickly as possible of new descriptors. This will lower the maximum throughput, but will also lower transmit latency.</dd> 
<dt><var>net.iflib.no_tx_batch</var></dt> 
<dd>Some NICs allow processing completed transmit descriptors in batches. Doing so usually increases the transmit throughput by reducing the number of transmit interrupts. Setting this to a non-zero value will disable the use of this feature.</dd>
</dl>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are read-only:</p>
<dl> 
<dt><var>driver_version</var></dt> 
<dd>A string indicating the internal version of the driver.</dd>
</dl>
<p>There are a number of queue state <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables as well:</p>
<dl> 
<dt><var>txqZ</var></dt> 
<dd>The following are repeated for each transmit queue, where Z is the transmit queue instance number: <dl> 
<dt><var>r_abdications</var></dt> 
<dd>Number of consumer abdications in the MP ring for this queue. An abdication occurs on every ring submission when tx_abdicate is true.</dd> 
<dt><var>r_restarts</var></dt> 
<dd>Number of consumer restarts in the MP ring for this queue. A restart occurs when an attempt to drain a non-empty ring fails, and the ring is already in the STALLED state.</dd> 
<dt><var>r_stalls</var></dt> 
<dd>Number of consumer stalls in the MP ring for this queue. A stall occurs when an attempt to drain a non-empty ring fails.</dd> 
<dt><var>r_starts</var></dt> 
<dd>Number of normal consumer starts in the MP ring for this queue. A start occurs when the MP ring transitions from IDLE to BUSY.</dd> 
<dt><var>r_drops</var></dt> 
<dd>Number of drops in the MP ring for this queue. A drop occurs when there is an attempt to add an entry to an MP ring with no available space.</dd> 
<dt><var>r_enqueues</var></dt> 
<dd>Number of entries which have been enqueued to the MP ring for this queue.</dd> 
<dt><var>ring_state</var></dt> 
<dd>MP (soft) ring state. This privides a snapshot of the current MP ring state, including the producer head and tail indexes, the consumer index, and the state. The state is one of &quot;IDLE&quot;, &quot;BUSY&quot;, &quot;STALLED&quot;, or &quot;ABDICATED&quot;.</dd> 
<dt><var>txq_cleaned</var></dt> 
<dd>The number of transmit descriptors which have been reclaimed. Total cleaned.</dd> 
<dt><var>txq_processed</var></dt> 
<dd>The number of transmit descriptors which have been processed, but may not yet have been reclaimed.</dd> 
<dt><var>txq_in_use</var></dt> 
<dd>Descriptors which have been added to the transmit queue, but have not yet been cleaned. This value will include both untransmitted descriptors as well as descriptors which have been processed.</dd> 
<dt><var>txq_cidx_processed</var></dt> 
<dd>The transmit queue consumer index of the next descriptor to process.</dd> 
<dt><var>txq_cidx</var></dt> 
<dd>The transmit queue consumer index of the oldest descriptor to reclaim.</dd> 
<dt><var>txq_pidx</var></dt> 
<dd>The transmit queue producer index where the next descriptor to transmit will be inserted.</dd> 
<dt><var>no_tx_dma_setup</var></dt> 
<dd>Number of times DMA mapping a transmit mbuf failed for reasons other than <code>EFBIG</code>.</dd> 
<dt><var>txd_encap_efbig</var></dt> 
<dd>Number of times DMA mapping a transmit mbuf failed due to requiring too many segments.</dd> 
<dt><var>tx_map_failed</var></dt> 
<dd>Number of times DMA mapping a transmit mbuf failed for any reason (sum of no_tx_dma_setup and txd_encap_efbig)</dd> 
<dt><var>no_desc_avail</var></dt> 
<dd>Number of times a descriptor couldn't be added to the transmit ring because the transmit ring was full.</dd> 
<dt><var>mbuf_defrag_failed</var></dt> 
<dd>Number of times both m_collapse(9) and m_defrag(9) failed after an <code>EFBIG</code> error result from DMA mapping a transmit mbuf.</dd> 
<dt><var>m_pullups</var></dt> 
<dd>Number of times m_pullup(9) was called attempting to parse a header.</dd> 
<dt><var>mbuf_defrag</var></dt> 
<dd>Number of times m_defrag(9) was called.</dd> </dl> </dd> 
<dt><var>rxqZ</var></dt> 
<dd>The following are repeated for each receive queue, where Z is the receive queue instance number: <dl> 
<dt><var>rxq_fl0.credits</var></dt> 
<dd>Credits currently available in the receive ring.</dd> 
<dt><var>rxq_fl0.cidx</var></dt> 
<dd>Current receive ring consumer index.</dd> 
<dt><var>rxq_fl0.pidx</var></dt> 
<dd>Current receive ring producer index.</dd> </dl> </dd>
</dl>
<p>Additional OIDs useful for driver and iflib development are exposed when the INVARIANTS and/or WITNESS options are enabled in the kernel.</p> <h2>SEE ALSO</h2>
<p>iflib(9)</p> <h2>HISTORY</h2>
<p>This framework was introduced in FreeBSD 11.0.</p>

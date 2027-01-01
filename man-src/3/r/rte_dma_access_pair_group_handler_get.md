---
title: "rte_dma_access_pair_group_handler_get(3)"
name: "rte_dma_access_pair_group_handler_get"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dma_access_pair_group_handler_get/"
description: "rte_dmadev.h"
---

<p>rte_dmadev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;errno.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_uuid.h&gt;
#include 'rte_dmadev_core.h'
#include 'rte_dmadev_trace_fp.h'</code></pre><h3>Data Structures</h3><p>struct rte_dma_info struct rte_dma_conf struct rte_dma_port_param struct rte_dma_auto_free_param struct rte_dma_inter_domain_param struct rte_dma_vchan_conf struct rte_dma_stats struct rte_dma_sge struct rte_dma_op</p><h3>Macros</h3><pre><code>#define RTE_DMADEV_DEFAULT_MAX 64
#define RTE_DMA_FOREACH_DEV(p)
#define RTE_DMA_CFG_FLAG_SILENT RTE_BIT64(0)
#define RTE_DMA_CFG_FLAG_ENQ_DEQ RTE_BIT64(1)
#define RTE_DMA_ALL_VCHAN 0xFFFFu</code></pre><p>DMA capability</p><p>See also</p><p>struct rte_dma_info::dev_capa</p><pre><code>#define RTE_DMA_CAPA_MEM_TO_MEM RTE_BIT64(0)
#define RTE_DMA_CAPA_MEM_TO_DEV RTE_BIT64(1)
#define RTE_DMA_CAPA_DEV_TO_MEM RTE_BIT64(2)
#define RTE_DMA_CAPA_DEV_TO_DEV RTE_BIT64(3)
#define RTE_DMA_CAPA_SVA RTE_BIT64(4)
#define RTE_DMA_CAPA_SILENT RTE_BIT64(5)
#define RTE_DMA_CAPA_HANDLES_ERRORS RTE_BIT64(6)
#define RTE_DMA_CAPA_M2D_AUTO_FREE RTE_BIT64(7)
#define RTE_DMA_CAPA_PRI_POLICY_SP RTE_BIT64(8)
#define RTE_DMA_CAPA_INTER_PROCESS_DOMAIN RTE_BIT64(9)
#define RTE_DMA_CAPA_INTER_OS_DOMAIN RTE_BIT64(10)
#define RTE_DMA_CAPA_OPS_COPY RTE_BIT64(32)
#define RTE_DMA_CAPA_OPS_COPY_SG RTE_BIT64(33)
#define RTE_DMA_CAPA_OPS_FILL RTE_BIT64(34)
#define RTE_DMA_CAPA_OPS_ENQ_DEQ RTE_BIT64(35)</code></pre><p>DMA operation flag</p><p>See also</p><pre><code>rte_dma_copy()
rte_dma_copy_sg()
rte_dma_fill()
#define RTE_DMA_OP_FLAG_FENCE RTE_BIT64(0)
#define RTE_DMA_OP_FLAG_SUBMIT RTE_BIT64(1)
#define RTE_DMA_OP_FLAG_LLC RTE_BIT64(2)
#define RTE_DMA_OP_FLAG_AUTO_FREE RTE_BIT64(3)</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_dma_access_pair_group_event_cb_t) (int16_t dev_id, int16_t group_id, rte_uuid_t domain_id, enum rte_dma_access_pair_group_event_type event)</code></pre><h3>Enumerations</h3><p>enum rte_dma_direction { RTE_DMA_DIR_MEM_TO_MEM, RTE_DMA_DIR_MEM_TO_DEV, RTE_DMA_DIR_DEV_TO_MEM, RTE_DMA_DIR_DEV_TO_DEV } enum rte_dma_port_type { } enum rte_dma_inter_domain_type { RTE_DMA_INTER_DOMAIN_NONE, RTE_DMA_INTER_PROCESS_DOMAIN, RTE_DMA_INTER_OS_DOMAIN } enum rte_dma_vchan_status { RTE_DMA_VCHAN_IDLE, RTE_DMA_VCHAN_ACTIVE, RTE_DMA_VCHAN_HALTED_ERROR } enum rte_dma_access_pair_group_event_type { RTE_DMA_GROUP_EVENT_MEMBER_LEFT, RTE_DMA_GROUP_EVENT_GROUP_DESTROYED } enum rte_dma_status_code { RTE_DMA_STATUS_SUCCESSFUL, RTE_DMA_STATUS_USER_ABORT, RTE_DMA_STATUS_NOT_ATTEMPTED, RTE_DMA_STATUS_INVALID_SRC_ADDR, RTE_DMA_STATUS_INVALID_DST_ADDR, RTE_DMA_STATUS_INVALID_ADDR, RTE_DMA_STATUS_INVALID_LENGTH, RTE_DMA_STATUS_INVALID_OPCODE, RTE_DMA_STATUS_BUS_READ_ERROR, RTE_DMA_STATUS_BUS_WRITE_ERROR, RTE_DMA_STATUS_BUS_ERROR, RTE_DMA_STATUS_DATA_POISION, RTE_DMA_STATUS_DESCRIPTOR_READ_ERROR, RTE_DMA_STATUS_DEV_LINK_ERROR, RTE_DMA_STATUS_PAGE_FAULT, RTE_DMA_STATUS_ERROR_UNKNOWN = 0x100 }</p><h3>Functions</h3><pre><code>int rte_dma_dev_max (size_t dev_max)
int rte_dma_get_dev_id_by_name (const char *name)
bool rte_dma_is_valid (int16_t dev_id)
uint16_t rte_dma_count_avail (void)
int16_t rte_dma_next_dev (int16_t start_dev_id)
int rte_dma_info_get (int16_t dev_id, struct rte_dma_info *dev_info)
int rte_dma_configure (int16_t dev_id, const struct rte_dma_conf *dev_conf)
int rte_dma_start (int16_t dev_id)
int rte_dma_stop (int16_t dev_id)
int rte_dma_close (int16_t dev_id)
int rte_dma_vchan_setup (int16_t dev_id, uint16_t vchan, const struct rte_dma_vchan_conf *conf)
int rte_dma_stats_get (int16_t dev_id, uint16_t vchan, struct rte_dma_stats *stats)
int rte_dma_stats_reset (int16_t dev_id, uint16_t vchan)
int rte_dma_vchan_status (int16_t dev_id, uint16_t vchan, enum rte_dma_vchan_status *status)
int rte_dma_dump (int16_t dev_id, FILE *f)
__rte_experimental int rte_dma_access_pair_group_create (int16_t dev_id, rte_uuid_t domain_id, rte_uuid_t token, int16_t *group_id, rte_dma_access_pair_group_event_cb_t cb)
__rte_experimental int rte_dma_access_pair_group_destroy (int16_t dev_id, int16_t group_id)
__rte_experimental int rte_dma_access_pair_group_join (int16_t dev_id, rte_uuid_t domain_id, rte_uuid_t token, int16_t group_id, rte_dma_access_pair_group_event_cb_t cb)
__rte_experimental int rte_dma_access_pair_group_leave (int16_t dev_id, int16_t group_id)
__rte_experimental int rte_dma_access_pair_group_handler_get (int16_t dev_id, int16_t group_id, rte_uuid_t domain_id, uint16_t *handler)
static int rte_dma_copy (int16_t dev_id, uint16_t vchan, rte_iova_t src, rte_iova_t dst, uint32_t length, uint64_t flags)
static int rte_dma_copy_sg (int16_t dev_id, uint16_t vchan, struct rte_dma_sge *src, struct rte_dma_sge *dst, uint16_t nb_src, uint16_t nb_dst, uint64_t flags)
static int rte_dma_fill (int16_t dev_id, uint16_t vchan, uint64_t pattern, rte_iova_t dst, uint32_t length, uint64_t flags)
static int rte_dma_submit (int16_t dev_id, uint16_t vchan)
static uint16_t rte_dma_completed (int16_t dev_id, uint16_t vchan, const uint16_t nb_cpls, uint16_t *last_idx, bool *has_error)
static uint16_t rte_dma_completed_status (int16_t dev_id, uint16_t vchan, const uint16_t nb_cpls, uint16_t *last_idx, enum rte_dma_status_code *status)
static uint16_t rte_dma_burst_capacity (int16_t dev_id, uint16_t vchan)
static uint16_t rte_dma_enqueue_ops (int16_t dev_id, uint16_t vchan, struct rte_dma_op **ops, uint16_t nb_ops)
static uint16_t rte_dma_dequeue_ops (int16_t dev_id, uint16_t vchan, struct rte_dma_op **ops, uint16_t nb_ops)</code></pre><h2>Detailed Description</h2>
<p>DMA (Direct Memory Access) device API.</p>

<p>The DMA framework is built on the following model:</p>

<pre>---------------   ---------------       ---------------
| virtual DMA |   | virtual DMA |       | virtual DMA |
| channel     |   | channel     |       | channel     |
---------------   ---------------       ---------------
       |                |                      |
       ------------------                      |
                |                              |
          ------------                    ------------
          |  dmadev  |                    |  dmadev  |
          ------------                    ------------
                |                              |
       ------------------               ------------------
       | HW DMA channel |               | HW DMA channel |
       ------------------               ------------------
                |                              |
                --------------------------------
                                |
                      ---------------------
                      | HW DMA Controller |
                      ---------------------
</pre>
<p>The DMA controller could have multiple HW-DMA-channels (aka. HW-DMA-queues), each HW-DMA-channel should be represented by a dmadev.</p>

<p>The dmadev could create multiple virtual DMA channels, each virtual DMA channel represents a different transfer context. The DMA operation request must be submitted to the virtual DMA channel. e.g. Application could create virtual DMA channel 0 for memory-to-memory transfer scenario, and create virtual DMA channel 1 for memory-to-device transfer scenario.</p>

<p>This framework uses 'int16_t dev_id' as the device identifier of a dmadev, and 'uint16_t vchan' as the virtual DMA channel identifier in one dmadev.</p>

<p>The functions exported by the dmadev API to setup a device designated by its device identifier must be invoked in the following order:</p>
<ul> <li><b>rte_dma_configure()</b></li> <li><b>rte_dma_vchan_setup()</b></li> <li><b>rte_dma_start()</b></li>
</ul>
<p>Then, the application can invoke dataplane functions to process jobs.</p>

<p>If the application wants to change the configuration (i.e. invoke <b>rte_dma_configure()</b> or <b>rte_dma_vchan_setup()</b>), it must invoke <b>rte_dma_stop()</b> first to stop the device and then do the reconfiguration before invoking <b>rte_dma_start()</b> again. The dataplane functions should not be invoked when the device is stopped.</p>

<p>Finally, an application can close a dmadev by invoking the <b>rte_dma_close()</b> function.</p>

<p>The dataplane APIs include two parts: The first part is the submission of operation requests:</p>
<ul> <li><b>rte_dma_copy()</b></li> <li><b>rte_dma_copy_sg()</b></li> <li><b>rte_dma_fill()</b></li> <li><b>rte_dma_submit()</b></li>
</ul>
<p>These APIs could work with different virtual DMA channels which have different contexts.</p>

<p>The first three APIs are used to submit the operation request to the virtual DMA channel, if the submission is successful, a positive ring_idx &lt;= UINT16_MAX is returned, otherwise a negative number is returned.</p>

<p>The last API is used to issue doorbell to hardware, and also there are flags (</p>
<p><b>See also</b></p>
<p><b>RTE_DMA_OP_FLAG_SUBMIT</b>) parameter of the first three APIs could do the same work.</p>
<p><b>Note</b></p>
<p>When enqueuing a set of jobs to the device, having a separate submit outside a loop makes for clearer code than having a check for the last iteration inside the loop to set a special submit flag. However, for cases where one item alone is to be submitted or there is a small set of jobs to be submitted sequentially, having a submit flag provides a lower-overhead way of doing the submission while still keeping the code clean.</p>
<p>The second part is to obtain the result of requests:</p>
<dl> 
<dt>•</dt> 
<dd><b>rte_dma_completed()</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>return the number of operation requests completed successfully.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>rte_dma_completed_status()</b></dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>return the number of operation requests completed.</dd>
</dl>
<p><b>Note</b></p>
<p>If the dmadev works in silent mode (</p>
<p><b>See also</b></p>
<p><b>RTE_DMA_CAPA_SILENT</b>), application does not invoke the above two completed APIs.</p>
<p>About the ring_idx which enqueue APIs (e.g. <b>rte_dma_copy()</b>, <b>rte_dma_fill()</b>) return, the rules are as follows:</p>
<ul> <li>ring_idx for each virtual DMA channel are independent.</li> <li>For a virtual DMA channel, the ring_idx is monotonically incremented, when it reach UINT16_MAX, it wraps back to zero.</li> <li>This ring_idx can be used by applications to track per-operation metadata in an application-defined circular ring.</li> <li>The initial ring_idx of a virtual DMA channel is zero, after the device is stopped, the ring_idx needs to be reset to zero.</li>
</ul>
<p>One example:</p>
<ul> <li>step-1: start one dmadev</li> <li>step-2: enqueue a copy operation, the ring_idx return is 0</li> <li>step-3: enqueue a copy operation again, the ring_idx return is 1</li> <li>...</li> <li>step-101: stop the dmadev</li> <li>step-102: start the dmadev</li> <li>step-103: enqueue a copy operation, the ring_idx return is 0</li> <li>...</li> <li>step-x+0: enqueue a fill operation, the ring_idx return is 65535</li> <li>step-x+1: enqueue a copy operation, the ring_idx return is 0</li> <li>...</li>
</ul>
<p>The DMA operation address used in enqueue APIs (i.e. <b>rte_dma_copy()</b>, <b>rte_dma_copy_sg()</b>, <b>rte_dma_fill()</b>) is defined as <b>rte_iova_t</b> type.</p>

<p>The dmadev supports two types of address: memory address and device address.</p>

<dl> 
<dt>•</dt> 
<dd>memory address: the source and destination address of the memory-to-memory transfer type, or the source address of the memory-to-device transfer type, or the destination address of the device-to-memory transfer type.</dd>
</dl>
<p><b>Note</b></p>
<p>If the device support SVA (</p>
<p><b>See also</b></p>
<p><b>RTE_DMA_CAPA_SVA</b>), the memory address can be any VA address, otherwise it must be an IOVA address.</p>
<dl> 
<dt>•</dt> 
<dd>device address: the source and destination address of the device-to-device transfer type, or the source address of the device-to-memory transfer type, or the destination address of the memory-to-device transfer type.</dd>
</dl>
<p>About MT-safe, all the functions of the dmadev API implemented by a PMD are lock-free functions which assume to not be invoked in parallel on different logical cores to work on the same target dmadev object.</p>
<p><b>Note</b></p>
<p>Different virtual DMA channels on the same dmadev <i>DO NOT</i> support parallel invocation because these virtual DMA channels share the same HW-DMA-channel.</p>
<p>Definition in file <b>rte_dmadev.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DMADEV_DEFAULT_MAX 64</h3>
<p>Maximum number of devices if <b>rte_dma_dev_max()</b> is not called.</p>
<p>Definition at line <b>159</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_FOREACH_DEV( p)</h3>
<p><b>Value:</b></p>
<pre>    for (p = rte_dma_next_dev(0); \
         p != -1; \
         p = rte_dma_next_dev(p + 1))</pre>

<p>Utility macro to iterate over all available dmadevs</p>
<p>Definition at line <b>218</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_MEM_TO_MEM <b>RTE_BIT64</b>(0)</h3>
<p>Support memory-to-memory transfer</p>
<p>Definition at line <b>228</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_MEM_TO_DEV <b>RTE_BIT64</b>(1)</h3>
<p>Support memory-to-device transfer.</p>
<p>Definition at line <b>230</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_DEV_TO_MEM <b>RTE_BIT64</b>(2)</h3>
<p>Support device-to-memory transfer.</p>
<p>Definition at line <b>232</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_DEV_TO_DEV <b>RTE_BIT64</b>(3)</h3>
<p>Support device-to-device transfer.</p>
<p>Definition at line <b>234</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_SVA <b>RTE_BIT64</b>(4)</h3>
<p>Support SVA which could use VA as DMA address. If device support SVA then application could pass any VA address like memory from <b>rte_malloc()</b>, <b>rte_memzone()</b>, malloc, stack memory. If device don't support SVA, then application should pass IOVA address which from <b>rte_malloc()</b>, <b>rte_memzone()</b>.</p>
<p>Definition at line <b>241</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_SILENT <b>RTE_BIT64</b>(5)</h3>
<p>Support work in silent mode. In this mode, application don't required to invoke rte_dma_completed*() API.</p>
<p><b>See also</b></p>
<p>struct rte_dma_conf::silent_mode</p>
<p>Definition at line <b>247</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_HANDLES_ERRORS <b>RTE_BIT64</b>(6)</h3>
<p>Supports error handling</p>

<p>With this bit set, invalid input addresses will be reported as operation failures to the user but other operations can continue. Without this bit set, invalid data is not handled by either HW or driver, so user must ensure that all memory addresses are valid and accessible by HW.</p>
<p>Definition at line <b>255</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_M2D_AUTO_FREE <b>RTE_BIT64</b>(7)</h3>
<p>Support auto free for source buffer once mem to dev transfer is completed.</p>

<p><b>Note</b></p>
<p>Even though the DMA driver has this capability, it may not support all mempool drivers. If the mempool is not supported by the DMA driver, <b>rte_dma_vchan_setup()</b> will fail.</p>
<p>Definition at line <b>262</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_PRI_POLICY_SP <b>RTE_BIT64</b>(8)</h3>
<p>Support strict priority scheduling.</p>

<p>Application could assign fixed priority to the DMA device using 'priority' field in struct <b>rte_dma_conf</b>. Number of supported priority levels will be known from 'nb_priorities' field in struct <b>rte_dma_info</b>.</p>
<p>Definition at line <b>269</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_INTER_PROCESS_DOMAIN <b>RTE_BIT64</b>(9)</h3>
<p>Support inter-process DMA transfers.</p>

<p>When this bit is set, the DMA device can perform memory transfers between different process memory spaces.</p>
<p>Definition at line <b>275</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_INTER_OS_DOMAIN <b>RTE_BIT64</b>(10)</h3>
<p>Support inter-OS domain DMA transfers.</p>

<p>The DMA device can perform memory transfers across different operating system domains.</p>
<p>Definition at line <b>281</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_OPS_COPY <b>RTE_BIT64</b>(32)</h3>
<p>Support copy operation. This capability start with index of 32, so that it could leave gap between normal capability and ops capability.</p>
<p>Definition at line <b>287</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_OPS_COPY_SG <b>RTE_BIT64</b>(33)</h3>
<p>Support scatter-gather list copy operation.</p>
<p>Definition at line <b>289</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_OPS_FILL <b>RTE_BIT64</b>(34)</h3>
<p>Support fill operation.</p>
<p>Definition at line <b>291</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CAPA_OPS_ENQ_DEQ <b>RTE_BIT64</b>(35)</h3>
<p>Support enqueue and dequeue operations.</p>
<p>Definition at line <b>293</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CFG_FLAG_SILENT <b>RTE_BIT64</b>(0)</h3>
<p>DMA device configuration flags.</p>
<p><b>See also</b></p>
<p>struct <b>rte_dma_conf::flags</b> Operate in silent mode</p>
<p><b>RTE_DMA_CAPA_SILENT</b></p> <p>Definition at line <b>302</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_CFG_FLAG_ENQ_DEQ <b>RTE_BIT64</b>(1)</h3>
<p>Enable enqueue and dequeue operations</p>
<p><b>See also</b></p>
<p><b>RTE_DMA_CAPA_OPS_ENQ_DEQ</b></p>
<p>Definition at line <b>306</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_ALL_VCHAN 0xFFFFu</h3>
<p>Special ID, which is used to represent all virtual DMA channels.</p>

<p><b>See also</b></p>
<p><b>rte_dma_stats_get</b></p>
<p><b>rte_dma_stats_reset</b></p> <p>Definition at line <b>733</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_OP_FLAG_FENCE <b>RTE_BIT64</b>(0)</h3>
<p>Fence flag. It means the operation with this flag must be processed only after all previous operations are completed. If the specify DMA HW works in-order (it means it has default fence between operations), this flag could be NOP.</p>
<p>Definition at line <b>1131</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_OP_FLAG_SUBMIT <b>RTE_BIT64</b>(1)</h3>
<p>Submit flag. It means the operation with this flag must issue doorbell to hardware after enqueued jobs.</p>
<p>Definition at line <b>1136</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_OP_FLAG_LLC <b>RTE_BIT64</b>(2)</h3>
<p>Write data to low level cache hint. Used for performance optimization, this is just a hint, and there is no capability bit for this, driver should not return error if this flag was set.</p>
<p>Definition at line <b>1141</b> of file <b>rte_dmadev.h</b>.</p> <h3>#define RTE_DMA_OP_FLAG_AUTO_FREE <b>RTE_BIT64</b>(3)</h3>
<p>Auto free buffer flag. Operation with this flag must issue command to hardware to free the DMA buffer after DMA transfer is completed.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::auto_free</b></p>
<p>Definition at line <b>1148</b> of file <b>rte_dmadev.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_dma_access_pair_group_event_cb_t) (int16_t dev_id, int16_t group_id, <b>rte_uuid_t</b> domain_id, enum <b>rte_dma_access_pair_group_event_type</b> event)</h3>
<p>This callback is used to notify interested parties (either the group creator or group joiners) about significant events related to the lifecycle of a DMA access pair group.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>It can be registered by:</p>
<ul> <li><b>Group creators or group joiners</b> to be notified when a member leaves the group.</li> <li><b>Group joiners</b> to be notified when the group is destroyed.</li>
</ul>
<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the DMA device.
<br/>
<i>group_id</i> Identifier of the access pair group where the event occurred.
<br/>
<i>domain_id</i> UUID of the domain_id associated with the event. For member leave events, this is the domain_id of the member that left. For group destruction events, this may refer to the domain_id of the respective member.
<br/>
<i>event</i> Type of event that occurred.</p>
<p><b>See also</b></p>
<p><b>rte_dma_access_pair_group_event_type</b></p>
<p>Definition at line <b>856</b> of file <b>rte_dmadev.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_dma_direction</b></h3>
<p>DMA transfer direction defines.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::direction</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_DIR_MEM_TO_MEM </i></b></dt> 
<dd>DMA transfer direction - from memory to memory. When the device supports inter-process or inter-OS domain transfers, the field type in struct <b>rte_dma_vchan_conf::domain</b><b> specifies the type of domain. For memory-to-memory transfers within the same domain or process, </b>type<b> should be set to </b><b>RTE_DMA_INTER_DOMAIN_NONE</b><b>.</b>  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::direction</b></p>
<p>struct <b>rte_dma_inter_domain_param::type</b></p> <dl> 
<dt><b><i>RTE_DMA_DIR_MEM_TO_DEV </i></b></dt> 
<dd>DMA transfer direction - from memory to device. In a typical scenario, the SoCs are installed on host servers as iNICs through the PCIe interface. In this case, the SoCs works in EP(endpoint) mode, it could initiate a DMA move request from memory (which is SoCs memory) to device (which is host memory).  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::direction</b></p>
<dl> 
<dt><b><i>RTE_DMA_DIR_DEV_TO_MEM </i></b></dt> 
<dd>DMA transfer direction - from device to memory. In a typical scenario, the SoCs are installed on host servers as iNICs through the PCIe interface. In this case, the SoCs works in EP(endpoint) mode, it could initiate a DMA move request from device (which is host memory) to memory (which is SoCs memory).  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::direction</b></p>
<dl> 
<dt><b><i>RTE_DMA_DIR_DEV_TO_DEV </i></b></dt> 
<dd>DMA transfer direction - from device to device. In a typical scenario, the SoCs are installed on host servers as iNICs through the PCIe interface. In this case, the SoCs works in EP(endpoint) mode, it could initiate a DMA move request from device (which is host memory) to the device (which is another host memory).  </dd>
</dl>
<p><b>See also</b></p>
<p>struct <b>rte_dma_vchan_conf::direction</b></p>
<p>Definition at line <b>441</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_port_type</b></h3>
<p>DMA access port type defines.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_port_param::port_type</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_PORT_PCIE </i></b></dt> 
<dd>The DMA access port is PCIe.</dd>
</dl>
<p>Definition at line <b>487</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_inter_domain_type</b></h3>
<p>Inter-DMA transfer domain type.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This enum defines the types of transfer domains applicable to DMA operations. It helps categorize whether a DMA transfer is occurring within the same domain, across different processes, or between distinct operating system domains.</p>

<p><b>See also</b></p>
<p>struct <b>rte_dma_inter_domain_param</b>:type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_INTER_DOMAIN_NONE </i></b></dt> 
<dd>No inter-domain transfer; standard DMA within same domain.</dd> 
<dt><b><i>RTE_DMA_INTER_PROCESS_DOMAIN </i></b></dt> 
<dd>Transfer occurs between different user-space processes.</dd> 
<dt><b><i>RTE_DMA_INTER_OS_DOMAIN </i></b></dt> 
<dd>Transfer spans across different operating system domains.</dd>
</dl>
<p>Definition at line <b>607</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_vchan_status</b></h3>
<p>device vchannel status</p>

<p>Enum with the options for the channel status, either idle, active or halted due to error</p>
<p><b>See also</b></p>
<p><b>rte_dma_vchan_status</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_VCHAN_IDLE </i></b></dt> 
<dd>not processing, awaiting ops</dd> 
<dt><b><i>RTE_DMA_VCHAN_ACTIVE </i></b></dt> 
<dd>currently processing jobs</dd> 
<dt><b><i>RTE_DMA_VCHAN_HALTED_ERROR </i></b></dt> 
<dd>not processing due to error, cannot accept new ops</dd>
</dl>
<p>Definition at line <b>773</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_access_pair_group_event_type</b></h3>
<p>Event types for DMA access pair group notifications.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>When the event type is RTE_DMA_GROUP_EVENT_MEMBER_LEFT, the handler associated with the departing member's domain is no longer valid. Inter-domain DMA operations targeting that domain should be avoided.</p>

<p>When the event type is RTE_DMA_GROUP_EVENT_GROUP_DESTROYED, all handlers associated with the group become invalid. No further inter-domain DMA operations should be initiated using those handlers.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_GROUP_EVENT_MEMBER_LEFT </i></b></dt> 
<dd>A member left the group (notifies creator and joiners).</dd> 
<dt><b><i>RTE_DMA_GROUP_EVENT_GROUP_DESTROYED </i></b></dt> 
<dd>Group was destroyed (notifies joiners).</dd>
</dl>
<p>Definition at line <b>824</b> of file <b>rte_dmadev.h</b>.</p> <h3>enum <b>rte_dma_status_code</b></h3>
<p>DMA transfer result status code defines.</p>

<p><b>See also</b></p>
<p><b>rte_dma_completed_status</b></p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_DMA_STATUS_SUCCESSFUL </i></b></dt> 
<dd>The operation completed successfully.</dd> 
<dt><b><i>RTE_DMA_STATUS_USER_ABORT </i></b></dt> 
<dd>The operation failed to complete due abort by user. This is mainly used when processing dev_stop, user could modify the descriptors (e.g. change one bit to tell hardware abort this job), it allows outstanding requests to be complete as much as possible, so reduce the time to stop the device.</dd> 
<dt><b><i>RTE_DMA_STATUS_NOT_ATTEMPTED </i></b></dt> 
<dd>The operation failed to complete due to following scenarios: The jobs in a particular batch are not attempted because they appeared after a fence where a previous job failed. In some HW implementation it's possible for jobs from later batches would be completed, though, so report the status from the not attempted jobs before reporting those newer completed jobs.</dd> 
<dt><b><i>RTE_DMA_STATUS_INVALID_SRC_ADDR </i></b></dt> 
<dd>The operation failed to complete due invalid source address.</dd> 
<dt><b><i>RTE_DMA_STATUS_INVALID_DST_ADDR </i></b></dt> 
<dd>The operation failed to complete due invalid destination address.</dd> 
<dt><b><i>RTE_DMA_STATUS_INVALID_ADDR </i></b></dt> 
<dd>The operation failed to complete due invalid source or destination address, cover the case that only knows the address error, but not sure which address error.</dd> 
<dt><b><i>RTE_DMA_STATUS_INVALID_LENGTH </i></b></dt> 
<dd>The operation failed to complete due invalid length.</dd> 
<dt><b><i>RTE_DMA_STATUS_INVALID_OPCODE </i></b></dt> 
<dd>The operation failed to complete due invalid opcode. The DMA descriptor could have multiple format, which are distinguished by the opcode field.</dd> 
<dt><b><i>RTE_DMA_STATUS_BUS_READ_ERROR </i></b></dt> 
<dd>The operation failed to complete due bus read error.</dd> 
<dt><b><i>RTE_DMA_STATUS_BUS_WRITE_ERROR </i></b></dt> 
<dd>The operation failed to complete due bus write error.</dd> 
<dt><b><i>RTE_DMA_STATUS_BUS_ERROR </i></b></dt> 
<dd>The operation failed to complete due bus error, cover the case that only knows the bus error, but not sure which direction error.</dd> 
<dt><b><i>RTE_DMA_STATUS_DATA_POISION </i></b></dt> 
<dd>The operation failed to complete due data poison.</dd> 
<dt><b><i>RTE_DMA_STATUS_DESCRIPTOR_READ_ERROR </i></b></dt> 
<dd>The operation failed to complete due descriptor read error.</dd> 
<dt><b><i>RTE_DMA_STATUS_DEV_LINK_ERROR </i></b></dt> 
<dd>The operation failed to complete due device link error. Used to indicates that the link error in the memory-to-device/ device-to-memory/device-to-device transfer scenario.</dd> 
<dt><b><i>RTE_DMA_STATUS_PAGE_FAULT </i></b></dt> 
<dd>The operation failed to complete due lookup page fault.</dd> 
<dt><b><i>RTE_DMA_STATUS_ERROR_UNKNOWN </i></b></dt> 
<dd>The operation failed to complete due unknown reason. The initial value is 256, which reserves space for future errors.</dd>
</dl>
<p>Definition at line <b>983</b> of file <b>rte_dmadev.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_dma_dev_max (size_t dev_max)</h3>
<p>Configure the maximum number of dmadevs.</p>
<p><b>Note</b></p>
<p>This function can be invoked before the primary process <b>rte_eal_init()</b> to change the maximum number of dmadevs. If not invoked, the maximum number of dmadevs is</p>
<p><b>See also</b></p>
<p><b>RTE_DMADEV_DEFAULT_MAX</b></p>
<p><b>Parameters</b></p>
<p><i>dev_max</i> maximum number of dmadevs.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_get_dev_id_by_name (const char * name)</h3>
<p>Get the device identifier for the named DMA device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> DMA device name.</p>
<p><b>Returns</b></p>
<p>Returns DMA device identifier on success.</p><dl> 
<dt>•</dt> 
<dd>&lt;0: Failure to find named DMA device.</dd>
</dl> <h3>bool rte_dma_is_valid (int16_t dev_id)</h3>
<p>Check whether the dev_id is valid.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> DMA device index.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>If the device index is valid (true) or not (false).</dd>
</dl> <h3>uint16_t rte_dma_count_avail (void )</h3>
<p>Get the total number of DMA devices that have been successfully initialised.</p>

<p><b>Returns</b></p>
<p>The total number of usable DMA devices.</p> <h3>int16_t rte_dma_next_dev (int16_t start_dev_id)</h3>
<p>Iterates over valid dmadev instances.</p>

<p><b>Parameters</b></p>
<p><i>start_dev_id</i> The id of the next possible dmadev.</p>
<p><b>Returns</b></p>
<p>Next valid dmadev, UINT16_MAX if there is none.</p> <h3>int rte_dma_info_get (int16_t dev_id, struct <b>rte_dma_info</b> * dev_info)</h3>
<p>Retrieve information of a DMA device.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>dev_info</i> A pointer to a structure of type <i></i><b>rte_dma_info</b><i></i><b> to be filled with the information of the device.</b></p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_configure (int16_t dev_id, const struct <b>rte_dma_conf</b> * dev_conf)</h3>
<p>Configure a DMA device.</p>

<p>This function must be invoked first before any other function in the API. This function can also be re-invoked when a device is in the stopped state.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device to configure.
<br/>
<i>dev_conf</i> The DMA device configuration structure encapsulated into <b>rte_dma_conf</b> object.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_start (int16_t dev_id)</h3>
<p>Start a DMA device.</p>

<p>The device start step is the last one and consists of setting the DMA to start accepting jobs.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_stop (int16_t dev_id)</h3>
<p>Stop a DMA device.</p>

<p>The device can be restarted with a call to <b>rte_dma_start()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_close (int16_t dev_id)</h3>
<p>Close a DMA device.</p>

<p>The device cannot be restarted after this call.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_vchan_setup (int16_t dev_id, uint16_t vchan, const struct <b>rte_dma_vchan_conf</b> * conf)</h3>
<p>Allocate and set up a virtual DMA channel.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel. The value must be in the range [0, nb_vchans - 1] previously supplied to <b>rte_dma_configure()</b>.
<br/>
<i>conf</i> The virtual DMA channel configuration structure encapsulated into <b>rte_dma_vchan_conf</b> object.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_stats_get (int16_t dev_id, uint16_t vchan, struct <b>rte_dma_stats</b> * stats)</h3>
<p>Retrieve basic statistics of a or all virtual DMA channel(s).</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel. If equal RTE_DMA_ALL_VCHAN means all channels.
<br/>
<i>stats</i> The basic statistics structure encapsulated into <b>rte_dma_stats</b> object.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int rte_dma_stats_reset (int16_t dev_id, uint16_t vchan)</h3>
<p>Reset basic statistics of a or all virtual DMA channel(s).</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel. If equal RTE_DMA_ALL_VCHAN means all channels.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>int <b>rte_dma_vchan_status</b> (int16_t dev_id, uint16_t vchan, enum <b>rte_dma_vchan_status</b> * status)</h3>
<p>Determine if all jobs have completed on a device channel. This function is primarily designed for testing use, as it allows a process to check if all jobs are completed, without actually gathering completions from those jobs.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>status</i> The vchan status</p>
<p><b>Returns</b></p>
<p>0 - call completed successfully &lt; 0 - error code indicating there was a problem calling the API</p> <h3>int rte_dma_dump (int16_t dev_id, FILE * f)</h3>
<p>Dump DMA device info.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>f</i> The file to write the output to.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p> <h3>__rte_experimental int rte_dma_access_pair_group_create (int16_t dev_id, <b>rte_uuid_t</b> domain_id, <b>rte_uuid_t</b> token, int16_t * group_id, <b>rte_dma_access_pair_group_event_cb_t</b> cb)</h3>
<p>Create an access pair group to enable secure DMA transfers between devices across different processes or operating system domains.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the DMA device initiating the group.
<br/>
<i>domain_id</i> Unique identifier representing the current process or OS domain.
<br/>
<i>token</i> Authentication token used to establish the access group.
<br/>
<i>group_id</i> Pointer to store the ID of the newly created access group.
<br/>
<i>cb</i> Callback function to be invoked when a member leaves the group.</p>
<p><b>Returns</b></p>
<p>0 on success, negative error code on failure.</p> <h3>__rte_experimental int rte_dma_access_pair_group_destroy (int16_t dev_id, int16_t group_id)</h3>
<p>Destroy an access pair group if all participating devices have exited.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This operation is only permitted by the device that originally created the group; attempts by other devices will result in failure.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the device requesting group destruction.
<br/>
<i>group_id</i> ID of the access group to be destroyed.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure indicating the error code.</p> <h3>__rte_experimental int rte_dma_access_pair_group_join (int16_t dev_id, <b>rte_uuid_t</b> domain_id, <b>rte_uuid_t</b> token, int16_t group_id, <b>rte_dma_access_pair_group_event_cb_t</b> cb)</h3>
<p>Join an existing access group to enable secure DMA transfers between devices across different processes or OS domains.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the DMA device attempting to join the group.
<br/>
<i>domain_id</i> Unique identifier representing the current process or OS domain.
<br/>
<i>token</i> Authentication token used to validate group membership.
<br/>
<i>group_id</i> ID of the access group to join.
<br/>
<i>cb</i> Callback function to be invoked when the device leaves the group or when the group is destroyed due to some exception or failure.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure indicating the error code.</p> <h3>__rte_experimental int rte_dma_access_pair_group_leave (int16_t dev_id, int16_t group_id)</h3>
<p>Leave an access group, removing the device's entry from the group table and disabling inter-domain DMA transfers to and from this device.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This operation is not permitted for the device that originally created the group.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the device requesting to leave the group.
<br/>
<i>group_id</i> ID of the access group to leave.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure indicating the error code.</p> <h3>__rte_experimental int rte_dma_access_pair_group_handler_get (int16_t dev_id, int16_t group_id, <b>rte_uuid_t</b> domain_id, uint16_t * handler)</h3>
<p>Retrieve the handler associated with a specific domain ID, which is used by the application to query source or destinationin handler to initiate inter-process or inter-OS DMA transfers.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>dev_id</i> Identifier of the DMA device requesting the handler.
<br/>
<i>group_id</i> ID of the access group to query.
<br/>
<i>domain_id</i> Unique identifier of the target process or OS domain.
<br/>
<i>handler</i> Pointer to store the retrieved handler value.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value on failure indicating the error code.</p> <h3>int rte_dma_copy (int16_t dev_id, uint16_t vchan, <b>rte_iova_t</b> src, <b>rte_iova_t</b> dst, uint32_t length, uint64_t flags) [inline], [static]</h3>
<p>Enqueue a copy operation onto the virtual DMA channel.</p>

<p>This queues up a copy operation to be performed by hardware, if the 'flags' parameter contains RTE_DMA_OP_FLAG_SUBMIT then trigger doorbell to begin this operation, otherwise do not trigger doorbell.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>src</i> The address of the source buffer.
<br/>
<i>dst</i> The address of the destination buffer.
<br/>
<i>length</i> The length of the data to be copied.
<br/>
<i>flags</i> An flags for this operation.</p>
<p><b>See also</b></p>
<p>RTE_DMA_OP_FLAG_*</p>
<p><b>Returns</b></p> <ul> <li>0..UINT16_MAX: index of enqueued job.</li> <li>-ENOSPC: if no space left to enqueue.</li> <li>other values &lt; 0 on failure.</li>
</ul> <p>Definition at line <b>1178</b> of file <b>rte_dmadev.h</b>.</p> <h3>int rte_dma_copy_sg (int16_t dev_id, uint16_t vchan, struct <b>rte_dma_sge</b> * src, struct <b>rte_dma_sge</b> * dst, uint16_t nb_src, uint16_t nb_dst, uint64_t flags) [inline], [static]</h3>
<p>Enqueue a scatter-gather list copy operation onto the virtual DMA channel.</p>

<p>This queues up a scatter-gather list copy operation to be performed by hardware, if the 'flags' parameter contains RTE_DMA_OP_FLAG_SUBMIT then trigger doorbell to begin this operation, otherwise do not trigger doorbell.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>src</i> The pointer of source scatter-gather entry array.
<br/>
<i>dst</i> The pointer of destination scatter-gather entry array.
<br/>
<i>nb_src</i> The number of source scatter-gather entry.</p>
<p><b>See also</b></p>
<p>struct <b>rte_dma_info::max_sges</b></p>
<p><b>Parameters</b></p>
<p><i>nb_dst</i> The number of destination scatter-gather entry.</p>
<p><b>See also</b></p>
<p>struct <b>rte_dma_info::max_sges</b></p>
<p><b>Parameters</b></p>
<p><i>flags</i> An flags for this operation.</p>
<p><b>See also</b></p>
<p>RTE_DMA_OP_FLAG_*</p>
<p><b>Returns</b></p> <ul> <li>0..UINT16_MAX: index of enqueued job.</li> <li>-ENOSPC: if no space left to enqueue.</li> <li>other values &lt; 0 on failure.</li>
</ul> <p>Definition at line <b>1228</b> of file <b>rte_dmadev.h</b>.</p> <h3>int rte_dma_fill (int16_t dev_id, uint16_t vchan, uint64_t pattern, <b>rte_iova_t</b> dst, uint32_t length, uint64_t flags) [inline], [static]</h3>
<p>Enqueue a fill operation onto the virtual DMA channel.</p>

<p>This queues up a fill operation to be performed by hardware, if the 'flags' parameter contains RTE_DMA_OP_FLAG_SUBMIT then trigger doorbell to begin this operation, otherwise do not trigger doorbell.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>pattern</i> The pattern to populate the destination buffer with.
<br/>
<i>dst</i> The address of the destination buffer.
<br/>
<i>length</i> The length of the destination buffer.
<br/>
<i>flags</i> An flags for this operation.</p>
<p><b>See also</b></p>
<p>RTE_DMA_OP_FLAG_*</p>
<p><b>Returns</b></p> <ul> <li>0..UINT16_MAX: index of enqueued job.</li> <li>-ENOSPC: if no space left to enqueue.</li> <li>other values &lt; 0 on failure.</li>
</ul> <p>Definition at line <b>1277</b> of file <b>rte_dmadev.h</b>.</p> <h3>int rte_dma_submit (int16_t dev_id, uint16_t vchan) [inline], [static]</h3>
<p>Trigger hardware to begin performing enqueued operations.</p>

<p>Writes the &quot;doorbell&quot; to the hardware to trigger it to begin the operations previously enqueued by rte_dma_copy/fill().</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.</p>
<p><b>Returns</b></p>
<p>0 on success. Otherwise negative value is returned.</p>
<p>Definition at line <b>1311</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t rte_dma_completed (int16_t dev_id, uint16_t vchan, const uint16_t nb_cpls, uint16_t * last_idx, bool * has_error) [inline], [static]</h3>
<p>Return the number of operations that have completed successfully, starting from the current ring position.</p>

<p>This function reports a contiguous run of successfully completed operations. It stops at the first operation that either failed or has not yet completed. Once an operation is reported as successfully completed, the results of that operation are visible to all cores on the system.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of the virtual DMA channel.
<br/>
<i>nb_cpls</i> The maximum number of completed operations to report.
<br/>
<i>last_idx</i> The ring_idx of the last successfully completed operation reported by this call. The function stops at the first failed or incomplete operation, and reports at most nb_cpls operations, so this may not be the last successful operation the device has actually completed. If not required, NULL can be passed in.
<br/>
<i>has_error</i> When set to true, a failed operation was encountered among the completed operations on the device (within the nb_cpls limit), causing the function to stop early. The returned count covers only the successful completions preceding that first failure. When false, all operations reported by this call succeeded; the function stopped either because nb_cpls operations have been reported, or because no more completed operations are available on the device. If not required, NULL can be passed in.</p>
<p><b>Returns</b></p>
<p>The number of operations that successfully completed. This return value is less than or equal to the value of nb_cpls.</p>
<p>Definition at line <b>1367</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t rte_dma_completed_status (int16_t dev_id, uint16_t vchan, const uint16_t nb_cpls, uint16_t * last_idx, enum <b>rte_dma_status_code</b> * status) [inline], [static]</h3>
<p>Return the number of operations that have completed (successfully or with error), starting from the current ring position.</p>

<p>This function reports all completed operations up to nb_cpls, regardless of whether each individual operation succeeded or failed. Once an operation has been reported as completed successfully, the results of that operation are visible to all cores on the system.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of the virtual DMA channel.
<br/>
<i>nb_cpls</i> The size of the status array, i.e. the maximum number of completed operations to report.
<br/>
<i>last_idx</i> The ring_idx of the last completed operation reported by this call, whether successful or failed. The function reports up to nb_cpls completed operations without stopping on errors, so this may not be the last operation the device has actually completed. If not required, NULL can be passed in.
<br/>
<i>status</i> Pointer to an array of length 'nb_cpls' that receives the completion status code of each reported operation.</p>
<p><b>See also</b></p>
<p>enum <b>rte_dma_status_code</b></p>
<p><b>Returns</b></p>
<p>The number of operations that completed. This return value is less than or equal to the value of nb_cpls. If this number is n (n &gt; 0), the first n entries in the status array are valid.</p>
<p>Definition at line <b>1436</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t rte_dma_burst_capacity (int16_t dev_id, uint16_t vchan) [inline], [static]</h3>
<p>Check remaining capacity in descriptor ring for the current burst.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.</p>
<p><b>Returns</b></p> <ul> <li>Remaining space in the descriptor ring for the current burst.</li> <li>0 on error</li>
</ul> <p>Definition at line <b>1473</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t rte_dma_enqueue_ops (int16_t dev_id, uint16_t vchan, struct <b>rte_dma_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Enqueue rte_dma_ops to DMA device, can only be used underlying supports RTE_DMA_CAPA_OPS_ENQ_DEQ and rte_dma_conf::enable_enq_deq is enabled in <b>rte_dma_configure()</b>. The ops enqueued will be immediately submitted to the DMA device. The enqueue should be coupled with dequeue to retrieve completed ops, calls to <b>rte_dma_submit()</b>, <b>rte_dma_completed()</b> and <b>rte_dma_completed_status()</b> are not valid.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>ops</i> Pointer to <b>rte_dma_op</b> array.
<br/>
<i>nb_ops</i> Number of <b>rte_dma_op</b> in the ops array</p>
<p><b>Returns</b></p>
<p>uint16_t Number of successfully submitted ops.</p>
<p>Definition at line <b>1511</b> of file <b>rte_dmadev.h</b>.</p> <h3>uint16_t rte_dma_dequeue_ops (int16_t dev_id, uint16_t vchan, struct <b>rte_dma_op</b> ** ops, uint16_t nb_ops) [inline], [static]</h3>
<p>Dequeue completed rte_dma_ops submitted to the DMA device, can only be used underlying supports RTE_DMA_CAPA_OPS_ENQ_DEQ and rte_dma_conf::enable_enq_deq is enabled in <b>rte_dma_configure()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the device.
<br/>
<i>vchan</i> The identifier of virtual DMA channel.
<br/>
<i>ops</i> Pointer to <b>rte_dma_op</b> array.
<br/>
<i>nb_ops</i> Size of <b>rte_dma_op</b> array.</p>
<p><b>Returns</b></p>
<p>Number of successfully completed ops. Should be less or equal to nb_ops.</p>
<p>Definition at line <b>1546</b> of file <b>rte_dmadev.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

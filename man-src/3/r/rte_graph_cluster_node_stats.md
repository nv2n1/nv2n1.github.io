---
title: "rte_graph_cluster_node_stats(3)"
name: "rte_graph_cluster_node_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_cluster_node_stats/"
description: "rte_graph_cluster_node_stats"
---

<p>rte_graph_cluster_node_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_graph.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t ts uint64_t calls uint64_t objs uint64_t cycles uint64_t prev_ts uint64_t prev_calls uint64_t prev_objs uint64_t prev_cycles uint64_t realloc_count uint8_t xstat_cntrs char(* xstat_desc )[RTE_NODE_XSTAT_DESC_SIZE] uint64_t * xstat_count rte_node_t id uint64_t hz char name [RTE_NODE_NAMESIZE]</p><h2>Detailed Description</h2>
<p>Node cluster stats data structure.</p>

<p><b>See also</b></p>
<p>struct <b>rte_graph_cluster_stats_param::fn</b></p>
<p>Definition at line <b>217</b> of file <b>rte_graph.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t ts</h3>
<p>Current timestamp.</p>
<p>Definition at line <b>218</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t calls</h3>
<p>Current number of calls made.</p>
<p>Definition at line <b>219</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t objs</h3>
<p>Current number of objs processed.</p>
<p>Definition at line <b>220</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t cycles</h3>
<p>Current number of cycles.</p>
<p>Definition at line <b>221</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t prev_ts</h3>
<p>Previous call timestamp.</p>
<p>Definition at line <b>223</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t prev_calls</h3>
<p>Previous number of calls.</p>
<p>Definition at line <b>224</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t prev_objs</h3>
<p>Previous number of processed objs.</p>
<p>Definition at line <b>225</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t prev_cycles</h3>
<p>Previous number of cycles.</p>
<p>Definition at line <b>226</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t sched_objs</h3>
<p>Previous number of scheduled objs for dispatch model.</p>
<p>Definition at line <b>230</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t sched_fail</h3>
<p>Previous number of failed schedule objs for dispatch model.</p>
<p>Definition at line <b>232</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t realloc_count</h3>
<p>Realloc count.</p>
<p>Definition at line <b>237</b> of file <b>rte_graph.h</b>.</p> <h3>uint8_t xstat_cntrs</h3>
<p>Number of Node xstat counters.</p>
<p>Definition at line <b>239</b> of file <b>rte_graph.h</b>.</p> <h3>char(* xstat_desc)[<b>RTE_NODE_XSTAT_DESC_SIZE</b>]</h3>
<p>Names of the Node xstat counters.</p>
<p>Definition at line <b>240</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t* xstat_count</h3>
<p>Total stat count per each xstat.</p>
<p>Definition at line <b>241</b> of file <b>rte_graph.h</b>.</p> <h3><b>rte_node_t</b> id</h3>
<p>Node identifier of stats.</p>
<p>Definition at line <b>243</b> of file <b>rte_graph.h</b>.</p> <h3>uint64_t hz</h3>
<p>Cycles per seconds.</p>
<p>Definition at line <b>244</b> of file <b>rte_graph.h</b>.</p> <h3>char name[<b>RTE_NODE_NAMESIZE</b>]</h3>
<p>Name of the node.</p>
<p>Definition at line <b>245</b> of file <b>rte_graph.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

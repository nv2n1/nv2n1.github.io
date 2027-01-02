---
title: "rte_seqlock_write_unlock(3)"
name: "rte_seqlock_write_unlock"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_seqlock_write_unlock/"
description: "rte_seqlock.h"
---

<p>rte_seqlock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_seqcount.h&gt;
#include &lt;rte_spinlock.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_seqlock_t</p><h3>Macros</h3><pre><code>#define RTE_SEQLOCK_INITIALIZER</code></pre><h3>Functions</h3><pre><code>static void rte_seqlock_init (rte_seqlock_t *seqlock)
static uint32_t rte_seqlock_read_begin (const rte_seqlock_t *seqlock)
static bool rte_seqlock_read_retry (const rte_seqlock_t *seqlock, uint32_t begin_sn)
static void rte_seqlock_write_lock (rte_seqlock_t *seqlock)
static void rte_seqlock_write_unlock (rte_seqlock_t *seqlock)</code></pre><h2>Detailed Description</h2>
<p>RTE Seqlock</p>

<p>A sequence lock (seqlock) is a synchronization primitive allowing multiple, parallel, readers to efficiently and safely (i.e., in a data-race free manner) access lock-protected data. The RTE seqlock permits multiple writers as well. A spinlock is used for writer-writer synchronization.</p>

<p>A reader never blocks a writer. Very high frequency writes may prevent readers from making progress.</p>

<p>A seqlock is not preemption-safe on the writer side. If a writer is preempted, it may block readers until the writer thread is allowed to continue. Heavy computations should be kept out of the writer-side critical section, to avoid delaying readers.</p>

<p>Seqlocks are useful for data which are read by many cores, at a high frequency, and relatively infrequently written to.</p>

<p>One way to think about seqlocks is that they provide means to perform atomic operations on objects larger than what the native machine instructions allow for.</p>

<p>To avoid resource reclamation issues, the data protected by a seqlock should typically be kept self-contained (e.g., no pointers to mutable, dynamically allocated data).</p>

<p>Example usage:</p>

<pre>#define MAX_Y_LEN 16
// Application-defined example data structure, protected by a seqlock.
struct config {
        rte_seqlock_t lock;
        int param_x;
        char param_y[MAX_Y_LEN];
};
// Accessor function for reading config fields.
void
config_read(const struct config *config, int *param_x, char *param_y)
{
        uint32_t sn;
        do {
                sn = rte_seqlock_read_begin(&amp;config-&gt;lock);
                // Loads may be atomic or non-atomic, as in this example.
                *param_x = config-&gt;param_x;
                strcpy(param_y, config-&gt;param_y);
                // An alternative to an immediate retry is to abort and
                // try again at some later time, assuming progress is
                // possible without the data.
        } while (rte_seqlock_read_retry(&amp;config-&gt;lock, sn));
}
// Accessor function for writing config fields.
void
config_update(struct config *config, int param_x, const char *param_y)
{
        rte_seqlock_write_lock(&amp;config-&gt;lock);
        // Stores may be atomic or non-atomic, as in this example.
        config-&gt;param_x = param_x;
        strcpy(config-&gt;param_y, param_y);
        rte_seqlock_write_unlock(&amp;config-&gt;lock);
}
</pre>
<p>In case there is only a single writer, or writer-writer serialization is provided by other means, the use of sequence lock (i.e., <b>rte_seqlock_t</b>) can be replaced with the use of the &quot;raw&quot; <b>rte_seqcount_t</b> type instead.</p>

<p><b>See also</b></p>
<p>https://en.wikipedia.org/wiki/Seqlock.</p>
<p>Definition in file <b>rte_seqlock.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SEQLOCK_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>    {                           \
        .count = RTE_SEQCOUNT_INITIALIZER,      \
        .lock = RTE_SPINLOCK_INITIALIZER        \
    }</pre>

<p>A static seqlock initializer.</p>
<p>Definition at line <b>109</b> of file <b>rte_seqlock.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_seqlock_init (<b>rte_seqlock_t</b> * seqlock) [inline], [static]</h3>
<p>Initialize the seqlock.</p>

<p>This function initializes the seqlock, and leaves the writer-side spinlock unlocked.</p>

<p><b>Parameters</b></p>
<p><i>seqlock</i> A pointer to the seqlock.</p>
<p>Definition at line <b>125</b> of file <b>rte_seqlock.h</b>.</p> <h3>uint32_t rte_seqlock_read_begin (const <b>rte_seqlock_t</b> * seqlock) [inline], [static]</h3>
<p>Begin a read-side critical section.</p>

<p>See <b>rte_seqcount_read_retry()</b> for details.</p>

<p><b>Parameters</b></p>
<p><i>seqlock</i> A pointer to the seqlock.</p>
<p><b>Returns</b></p>
<p>The seqlock sequence number for this critical section, to later be passed to <b>rte_seqlock_read_retry()</b>.</p>
<p><b>See also</b></p>
<p><b>rte_seqlock_read_retry()</b></p>
<p><b>rte_seqcount_read_retry()</b></p> <p>Definition at line <b>146</b> of file <b>rte_seqlock.h</b>.</p> <h3>bool rte_seqlock_read_retry (const <b>rte_seqlock_t</b> * seqlock, uint32_t begin_sn) [inline], [static]</h3>
<p>End a read-side critical section.</p>

<p>See <b>rte_seqcount_read_retry()</b> for details.</p>

<p><b>Parameters</b></p>
<p><i>seqlock</i> A pointer to the seqlock.
<br/>
<i>begin_sn</i> The seqlock sequence number returned by <b>rte_seqlock_read_begin()</b>.</p>
<p><b>Returns</b></p>
<p>true or false, if the just-read seqlock-protected data was inconsistent or consistent, respectively, at the time it was read.</p>
<p><b>See also</b></p>
<p><b>rte_seqlock_read_begin()</b></p>
<p>Definition at line <b>168</b> of file <b>rte_seqlock.h</b>.</p> <h3>void rte_seqlock_write_lock (<b>rte_seqlock_t</b> * seqlock) [inline], [static]</h3>
<p>Begin a write-side critical section.</p>

<p>A call to this function acquires the write lock associated seqlock, and marks the beginning of a write-side critical section.</p>

<p>After having called this function, the caller may go on to modify (both read and write) the protected data, in an atomic or non-atomic manner.</p>

<p>After the necessary updates have been performed, the application calls <b>rte_seqlock_write_unlock()</b>.</p>

<p>This function is not preemption-safe in the sense that preemption of the calling thread may block reader progress until the writer thread is rescheduled.</p>

<p>Unlike <b>rte_seqlock_read_begin()</b>, each call made to <b>rte_seqlock_write_lock()</b> must be matched with an unlock call.</p>

<p><b>Parameters</b></p>
<p><i>seqlock</i> A pointer to the seqlock.</p>
<p><b>See also</b></p>
<p><b>rte_seqlock_write_unlock()</b></p>
<p>Definition at line <b>199</b> of file <b>rte_seqlock.h</b>.</p> <h3>void rte_seqlock_write_unlock (<b>rte_seqlock_t</b> * seqlock) [inline], [static]</h3>
<p>End a write-side critical section.</p>

<p>A call to this function marks the end of the write-side critical section, for seqlock. After this call has been made, the protected data may no longer be modified.</p>

<p><b>Parameters</b></p>
<p><i>seqlock</i> A pointer to the seqlock.</p>
<p><b>See also</b></p>
<p><b>rte_seqlock_write_lock()</b></p>
<p>Definition at line <b>221</b> of file <b>rte_seqlock.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

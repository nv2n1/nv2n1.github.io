---
title: "rte_seqcount_write_begin(3)"
name: "rte_seqcount_write_begin"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_seqcount_write_begin/"
description: "rte_seqcount.h"
---

<p>rte_seqcount.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_seqcount_t</p><h3>Macros</h3><pre><code>#define RTE_SEQCOUNT_INITIALIZER { .sn = 0 }</code></pre><h3>Functions</h3><pre><code>static void rte_seqcount_init (rte_seqcount_t *seqcount)
static uint32_t rte_seqcount_read_begin (const rte_seqcount_t *seqcount)
static bool rte_seqcount_read_retry (const rte_seqcount_t *seqcount, uint32_t begin_sn)
static void rte_seqcount_write_begin (rte_seqcount_t *seqcount)
static void rte_seqcount_write_end (rte_seqcount_t *seqcount)</code></pre><h2>Detailed Description</h2>
<p>RTE Seqcount</p>

<p>The sequence counter synchronizes a single writer with multiple, parallel readers. It is used as the basis for the RTE sequence lock.</p>

<p><b>See also</b></p>
<p><b>rte_seqlock.h</b></p>
<p>Definition in file <b>rte_seqcount.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SEQCOUNT_INITIALIZER { .sn = 0 }</h3>
<p>A static seqcount initializer.</p>
<p>Definition at line <b>40</b> of file <b>rte_seqcount.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_seqcount_init (<b>rte_seqcount_t</b> * seqcount) [inline], [static]</h3>
<p>Initialize the sequence counter.</p>

<p><b>Parameters</b></p>
<p><i>seqcount</i> A pointer to the sequence counter.</p>
<p>Definition at line <b>49</b> of file <b>rte_seqcount.h</b>.</p> <h3>uint32_t rte_seqcount_read_begin (const <b>rte_seqcount_t</b> * seqcount) [inline], [static]</h3>
<p>Begin a read-side critical section.</p>

<p>A call to this function marks the beginning of a read-side critical section, for seqcount.</p>

<p><b>rte_seqcount_read_begin()</b> returns a sequence number, which is later used in <b>rte_seqcount_read_retry()</b> to check if the protected data underwent any modifications during the read transaction.</p>

<p>After (in program order) <b>rte_seqcount_read_begin()</b> has been called, the calling thread reads the protected data, for later use. The protected data read <i>must</i> be copied (either in pristine form, or in the form of some derivative), since the caller may only read the data from within the read-side critical section (i.e., after <b>rte_seqcount_read_begin()</b> and before <b>rte_seqcount_read_retry()</b>), but must not act upon the retrieved data while in the critical section, since it does not yet know if it is consistent.</p>

<p>The protected data may be read using atomic and/or non-atomic operations.</p>

<p>After (in program order) all required data loads have been performed, <b>rte_seqcount_read_retry()</b> should be called, marking the end of the read-side critical section.</p>

<p>If <b>rte_seqcount_read_retry()</b> returns true, the just-read data is inconsistent and should be discarded. The caller has the option to either restart the whole procedure right away (i.e., calling <b>rte_seqcount_read_begin()</b> again), or do the same at some later time.</p>

<p>If <b>rte_seqcount_read_retry()</b> returns false, the data was read atomically and the copied data is consistent.</p>

<p><b>Parameters</b></p>
<p><i>seqcount</i> A pointer to the sequence counter.</p>
<p><b>Returns</b></p>
<p>The seqcount sequence number for this critical section, to later be passed to <b>rte_seqcount_read_retry()</b>.</p>
<p><b>See also</b></p>
<p><b>rte_seqcount_read_retry()</b></p>
<p>Definition at line <b>97</b> of file <b>rte_seqcount.h</b>.</p> <h3>bool rte_seqcount_read_retry (const <b>rte_seqcount_t</b> * seqcount, uint32_t begin_sn) [inline], [static]</h3>
<p>End a read-side critical section.</p>

<p>A call to this function marks the end of a read-side critical section, for seqcount. The application must supply the sequence number produced by the corresponding <b>rte_seqcount_read_begin()</b> call.</p>

<p>After this function has been called, the caller should not access the protected data.</p>

<p>In case <b>rte_seqcount_read_retry()</b> returns true, the just-read data was modified as it was being read and may be inconsistent, and thus should be discarded.</p>

<p>In case this function returns false, the data is consistent and the set of atomic and non-atomic load operations performed between <b>rte_seqcount_read_begin()</b> and <b>rte_seqcount_read_retry()</b> were atomic, as a whole.</p>

<p><b>Parameters</b></p>
<p><i>seqcount</i> A pointer to the sequence counter.
<br/>
<i>begin_sn</i> The sequence number returned by <b>rte_seqcount_read_begin()</b>.</p>
<p><b>Returns</b></p>
<p>true or false, if the just-read seqcount-protected data was inconsistent or consistent, respectively, at the time it was read.</p>
<p><b>See also</b></p>
<p><b>rte_seqcount_read_begin()</b></p>
<p>Definition at line <b>137</b> of file <b>rte_seqcount.h</b>.</p> <h3>void rte_seqcount_write_begin (<b>rte_seqcount_t</b> * seqcount) [inline], [static]</h3>
<p>Begin a write-side critical section.</p>

<p>A call to this function marks the beginning of a write-side critical section, after which the caller may go on to modify (both read and write) the protected data, in an atomic or non-atomic manner.</p>

<p>After the necessary updates have been performed, the application calls <b>rte_seqcount_write_end()</b>.</p>

<p>Multiple, parallel writers must use some external serialization.</p>

<p>This function is not preemption-safe in the sense that preemption of the calling thread may block reader progress until the writer thread is rescheduled.</p>

<p><b>Parameters</b></p>
<p><i>seqcount</i> A pointer to the sequence counter.</p>
<p><b>See also</b></p>
<p><b>rte_seqcount_write_end()</b></p>
<p>Definition at line <b>182</b> of file <b>rte_seqcount.h</b>.</p> <h3>void rte_seqcount_write_end (<b>rte_seqcount_t</b> * seqcount) [inline], [static]</h3>
<p>End a write-side critical section.</p>

<p>A call to this function marks the end of the write-side critical section, for seqcount. After this call has been made, the protected data may no longer be modified.</p>

<p><b>Parameters</b></p>
<p><i>seqcount</i> A pointer to the sequence counter.</p>
<p><b>See also</b></p>
<p><b>rte_seqcount_write_begin()</b></p>
<p>Definition at line <b>209</b> of file <b>rte_seqcount.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

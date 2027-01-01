---
title: "Gc.Memprof(3)"
name: "gc-memprof"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gc-memprof/"
description: "Gc.Memprof – Memprof is a profiling engine which randomly samples allocated memory words."
---

<p>Gc.Memprof – Memprof is a profiling engine which randomly samples allocated memory words.</p> <h2>Module</h2>
<p>Module Gc.Memprof</p> <h2>Documentation</h2>
<p>Module <b>Memprof</b> <br/> : <b>sig end</b></p>

<p><b>Memprof</b> is a profiling engine which randomly samples allocated memory words. Every allocated word has a probability of being sampled equal to a configurable sampling rate. Once a block is sampled, it becomes tracked. A tracked block triggers a user-defined callback as soon as it is allocated, promoted or deallocated.</p>
<p>Since blocks are composed of several words, a block can potentially be sampled several times. If a block is sampled several times, then each of the callbacks is called once for each event of this block: the multiplicity is given in the <b>n_samples</b> field of the <b>allocation</b> structure.</p>
<p>This engine makes it possible to implement a low-overhead memory profiler as an OCaml library.</p>
<p>Note: this API is EXPERIMENTAL. It may change without prior notice.</p>

<p><i>type t</i></p>

<p>the type of a profile</p>

<p><i>type allocation_source</i> = <br/> | Normal <br/> | Marshal <br/> | Custom <br/> | Map_file</p>

<p><i>val string_of_allocation_source</i> : <b>allocation_source -&gt; string</b></p>

<p><i>type allocation</i> = private { <br/> n_samples : <b>int</b> ; (* The number of samples in this block (&gt;= 1). <br/> *) <br/> size : <b>int</b> ; (* The size of the block, in words, excluding the header. <br/> *) <br/> source : <b>allocation_source</b> ; (* The cause of the allocation. <br/> *) <br/> callstack : <b>Printexc.raw_backtrace</b> ; (* The callstack for the allocation. <br/> *) <br/> }</p>

<p>The type of metadata associated with allocations. This is the type of records passed to the callback triggered by the sampling of an allocation.</p>

<p><i>type</i> <b>('minor, 'major)</b> <i>tracker</i> = { <br/> alloc_minor : <b>allocation -&gt; 'minor option</b> ; <br/> alloc_major : <b>allocation -&gt; 'major option</b> ; <br/> promote : <b>'minor -&gt; 'major option</b> ; <br/> dealloc_minor : <b>'minor -&gt; unit</b> ; <br/> dealloc_major : <b>'major -&gt; unit</b> ; <br/> }</p>

<p>A <b>('minor, 'major) tracker</b> describes how memprof should track sampled blocks over their lifetime, keeping a user-defined piece of metadata for each of them: <b>'minor</b> is the type of metadata to keep for minor blocks, and <b>'major</b> the type of metadata for major blocks.</p>
<p>The member functions in a <b>tracker</b> are called callbacks.</p>
<p>If an allocation or promotion callback raises an exception or returns <b>None</b> , memprof stops tracking the corresponding block.</p>

<p><i>val null_tracker</i> : <b>('minor, 'major) tracker</b></p>
<p>Default callbacks simply return <b>None</b> or <b>()</b></p>

<p><i>val start</i> : <b>sampling_rate:float -&gt;</b> <b>?callstack_size:int -&gt; ('minor, 'major) tracker -&gt; t</b></p>
<p>Start a profile with the given parameters. Raises an exception if a profile is already sampling in the current domain.</p>
<p>Sampling begins immediately. The parameter <b>sampling_rate</b> is the sampling rate in samples per word (including headers). Usually, with cheap callbacks, a rate of 1e-4 has no visible effect on performance, and 1e-3 causes the program to run a few percent slower. 0.0 &lt;= sampling_rate &lt;= 1.0.</p>
<p>The parameter <b>callstack_size</b> is the length of the callstack recorded at every sample. Its default is <b>max_int</b> .</p>
<p>The parameter <b>tracker</b> determines how to track sampled blocks over their lifetime in the minor and major heap.</p>
<p>Sampling and running callbacks are temporarily disabled on the current thread when calling a callback, so callbacks do not need to be re-entrant if the program is single-threaded and single-domain. However, if threads or multiple domains are used, it is possible that several callbacks will run in parallel. In this case, callback functions must be re-entrant.</p>
<p>Note that a callback may be postponed slightly after the actual event. The callstack passed to an allocation callback always accurately reflects the allocation, but the program state may have evolved between the allocation and the call to the callback.</p>
<p>If a new thread or domain is created when the current domain is sampling for a profile, the child thread or domain joins that profile (using the same <b>sampling_rate</b> , <b>callstack_size</b> , and <b>tracker</b> callbacks).</p>
<p>An allocation callback is always run by the thread which allocated the block. If the thread exits or the profile is stopped before the callback is called, the allocation callback is not called and the block is not tracked.</p>
<p>Each subsequent callback is generally run by the domain which allocated the block. If the domain terminates or the profile is stopped before the callback is called, the callback may be run by a different domain.</p>
<p>Different domains may sample for different profiles simultaneously.</p>

<p><i>val stop</i> : <b>unit -&gt; unit</b></p>
<p>Stop sampling for the current profile. Fails if no profile is sampling in the current domain. Stops sampling in all threads and domains sharing the profile.</p>
<p>Promotion and deallocation callbacks from a profile may run after <b>stop</b> is called, until <b>discard</b> is applied to the profile.</p>
<p>A profile is implicitly stopped (but not discarded) if all domains and threads sampling for it are terminated.</p>

<p><i>val discard</i> : <b>t -&gt; unit</b></p>
<p>Discards all profiling state for a stopped profile, which prevents any more callbacks for it. Raises an exception if called on a profile which has not been stopped.</p>

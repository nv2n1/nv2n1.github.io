---
title: "Stdlib.Gc(3)"
name: "stdlib-gc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdlib-gc/"
description: "Stdlib.Gc – no description"
---

<p>Stdlib.Gc – no description</p> <h2>Module</h2>
<p>Module Stdlib.Gc</p> <h2>Documentation</h2>
<p>Module <b>Gc</b> <br/> : <b>(module Stdlib__Gc)</b></p>

<p><i>type stat</i> = { <br/> minor_words : <b>float</b> ; (* Number of words allocated in the minor heap since the program was started. <br/> *) <br/> promoted_words : <b>float</b> ; (* Number of words allocated in the minor heap that survived a minor collection and were moved to the major heap since the program was started. <br/> *) <br/> major_words : <b>float</b> ; (* Number of words allocated in the major heap, including the promoted words, since the program was started. <br/> *) <br/> minor_collections : <b>int</b> ; (* Number of minor collections since the program was started. <br/> *) <br/> major_collections : <b>int</b> ; (* Number of major collection cycles completed since the program was started. <br/> *) <br/> heap_words : <b>int</b> ; (* Total size of the major heap, in words. <br/> *) <br/> heap_chunks : <b>int</b> ; (* Number of contiguous pieces of memory that make up the major heap. This metric is currently not available in OCaml 5: the field value is always <b>0</b> . <br/> *) <br/> live_words : <b>int</b> ; (* Number of words of live data in the major heap, including the header words.</p>
<p>Note that &quot;live&quot; words refers to every word in the major heap that isn't currently known to be collectable, which includes words that have become unreachable by the program after the start of the previous gc cycle. It is typically much simpler and more predictable to call <b>Gc.full_major</b> (or <b>Gc.compact</b> ) then computing gc stats, as then &quot;live&quot; words has the simple meaning of &quot;reachable by the program&quot;. One caveat is that a single call to <b>Gc.full_major</b> will not reclaim values that have a finaliser from <b>Gc.finalise</b> (this does not apply to <b>Gc.finalise_last</b> ). If this caveat matters, simply call <b>Gc.full_major</b> twice instead of once. <br/> *) <br/> live_blocks : <b>int</b> ; (* Number of live blocks in the major heap.</p>
<p>See <b>live_words</b> for a caveat about what &quot;live&quot; means. <br/> *) <br/> free_words : <b>int</b> ; (* Number of words in the free list. <br/> *) <br/> free_blocks : <b>int</b> ; (* Number of blocks in the free list. This metric is currently not available in OCaml 5: the field value is always <b>0</b> . <br/> *) <br/> largest_free : <b>int</b> ; (* Size (in words) of the largest block in the free list. This metric is currently not available in OCaml 5: the field value is always <b>0</b> . <br/> *) <br/> fragments : <b>int</b> ; (* Number of wasted words due to fragmentation. These are 1-words free blocks placed between two live blocks. They are not available for allocation. <br/> *) <br/> compactions : <b>int</b> ; (* Number of heap compactions since the program was started. <br/> *) <br/> top_heap_words : <b>int</b> ; (* Maximum size reached by the major heap, in words. <br/> *) <br/> stack_size : <b>int</b> ; (* Current size of the stack, in words. This metric is currently not available in OCaml 5: the field value is always <b>0</b> .</p>

<p><b>Since</b> 3.12 <br/> *) <br/> forced_major_collections : <b>int</b> ; (* Number of forced full major collections completed since the program was started.</p>

<p><b>Since</b> 4.12 <br/> *) <br/> }</p>

<p>The memory management counters are returned in a <b>stat</b> record. These counters give values for the whole program.</p>
<p>The total amount of memory allocated by the program since it was started is (in words) <b>minor_words + major_words - promoted_words</b> . Multiply by the word size (4 on a 32-bit machine, 8 on a 64-bit machine) to get the number of bytes.</p>

<p><i>type control</i> = { <br/> minor_heap_size : <b>int</b> ; (* The size (in words) of the minor heap. Changing this parameter will trigger a minor collection. The total size of the minor heap used by this program is the sum of the heap sizes of the active domains. Default: 256k. <br/> *) <br/> major_heap_increment : <b>int</b> ; (* How much to add to the major heap when increasing it. If this number is less than or equal to 1000, it is a percentage of the current heap size (i.e. setting it to 100 will double the heap size at each increase). If it is more than 1000, it is a fixed number of words that will be added to the heap.</p>
<p>This field is currently not available in OCaml 5: the field value is always <b>0</b> . <br/> *) <br/> space_overhead : <b>int</b> ; (* The major GC speed is computed from this parameter. This is the memory that will be &quot;wasted&quot; because the GC does not immediately collect unreachable blocks. It is expressed as a percentage of the memory used for live data. The GC will work more (use more CPU time and collect blocks more eagerly) if <b>space_overhead</b> is smaller. Default: 120. <br/> *) <br/> verbose : <b>int</b> ; (* This value controls the GC messages on standard error output. It is a sum of some of the following flags, to print messages on the corresponding events:</p>
<p>- <b>0x0001</b> Start and end of major GC cycle.</p>
<p>- <b>0x0002</b> Minor collection and major GC slice.</p>
<p>- <b>0x0004</b> Growing and shrinking of the heap.</p>
<p>- <b>0x0008</b> Resizing of stacks and memory manager tables.</p>
<p>- <b>0x0010</b> Heap compaction.</p>
<p>- <b>0x0020</b> Change of GC parameters.</p>
<p>- <b>0x0040</b> Computation of major GC slice size.</p>
<p>- <b>0x0080</b> Calling of finalisation functions.</p>
<p>- <b>0x0100</b> Bytecode executable and shared library search at start-up.</p>
<p>- <b>0x0200</b> Computation of compaction-triggering condition.</p>
<p>- <b>0x0400</b> Output GC statistics at program exit.</p>
<p>- <b>0x0800</b> GC debugging messages.</p>
<p>- <b>0x1000</b> Address space reservation changes. Default: 0.</p>
<p> <br/> *) <br/> max_overhead : <b>int</b> ; (* Heap compaction is triggered when the estimated amount of &quot;wasted&quot; memory is more than <b>max_overhead</b> percent of the amount of live data. If <b>max_overhead</b> is set to 0, heap compaction is triggered at the end of each major GC cycle (this setting is intended for testing purposes only). If <b>max_overhead &gt;= 1000000</b> , compaction is never triggered.</p>
<p>This field is currently not available in OCaml 5: the field value is always <b>0</b> . <br/> *) <br/> stack_limit : <b>int</b> ; (* The maximum size of the fiber stacks (in words). Default: 128M. <br/> *) <br/> allocation_policy : <b>int</b> ; (* The policy used for allocating in the major heap.</p>
<p>This field is currently not available in OCaml 5: the field value is always <b>0</b> .</p>
<p>Prior to OCaml 5.0, possible values were 0, 1 and 2.</p>

<p>-0 was the next-fit policy</p>

<p>-1 was the first-fit policy (since OCaml 3.11)</p>

<p>-2 was the best-fit policy (since OCaml 4.10)</p>

<p><b>Since</b> 3.11 <br/> *) <br/> window_size : <b>int</b> ; (* The size of the window used by the major GC for smoothing out variations in its workload. This is an integer between 1 and 50.</p>

<p><b>Since</b> 4.03</p>
<p> <br/> This field is currently not available in OCaml 5: the field value is <br/> always [0]. <br/> *) <br/> custom_major_ratio : <b>int</b> ; (* Target ratio of floating garbage to major heap size for out-of-heap memory held by custom values located in the major heap. The GC speed is adjusted to try to use this much memory for dead values that are not yet collected. Expressed as a percentage of major heap size. The default value keeps the out-of-heap floating garbage about the same size as the in-heap overhead. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 44.</p>

<p><b>Since</b> 4.08 <br/> *) <br/> custom_minor_ratio : <b>int</b> ; (* Bound on floating garbage for out-of-heap memory held by custom values in the minor heap. A minor GC is triggered when this much memory is held by custom values located in the minor heap. Expressed as a percentage of minor heap size. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 100.</p>

<p><b>Since</b> 4.08 <br/> *) <br/> custom_minor_max_size : <b>int</b> ; (* Maximum amount of out-of-heap memory for each custom value allocated in the minor heap. Custom values that hold more than this many bytes are allocated on the major heap. Note: this only applies to values allocated with <b>caml_alloc_custom_mem</b> (e.g. bigarrays). Default: 70000 bytes.</p>

<p><b>Since</b> 4.08 <br/> *) <br/> }</p>

<p>The GC parameters are given as a <b>control</b> record. Note that these parameters can also be initialised by setting the OCAMLRUNPARAM environment variable. See the documentation of <b>ocamlrun</b> .</p>

<p><i>val stat</i> : <b>unit -&gt; stat</b></p>
<p>Return the current values of the memory management counters in a <b>stat</b> record that represents the program's total memory stats. The <b>heap_chunks</b> , <b>free_blocks</b> , <b>largest_free</b> , and <b>stack_size</b> metrics are currently not available in OCaml 5: their returned field values are therefore <b>0</b> . This function causes a full major collection.</p>

<p><i>val quick_stat</i> : <b>unit -&gt; stat</b></p>
<p>Returns a record with the current values of the memory management counters like <b>stat</b> . Unlike <b>stat</b> , <b>quick_stat</b> does not perform a full major collection, and hence, is much faster. However, <b>quick_stat</b> reports the counters sampled at the last minor collection or at the end of the last major collection cycle (whichever is the latest). Hence, the memory stats returned by <b>quick_stat</b> are not instantaneously accurate.</p>

<p><i>val counters</i> : <b>unit -&gt; float * float * float</b></p>
<p>Return <b>(minor_words, promoted_words, major_words)</b> for the current domain or potentially previous domains. This function is as fast as <b>quick_stat</b> .</p>

<p><i>val minor_words</i> : <b>unit -&gt; float</b></p>
<p>Number of words allocated in the minor heap by this domain or potentially previous domains. This number is accurate in byte-code programs, but only an approximation in programs compiled to native code.</p>
<p>In native code this function does not allocate.</p>

<p><b>Since</b> 4.04</p>

<p><i>val get</i> : <b>unit -&gt; control</b></p>
<p>Return the current values of the GC parameters in a <b>control</b> record.</p>
<p>The <b>major_heap_increment</b> , <b>max_overhead</b> , <b>allocation_policy</b> , and <b>window_size</b> fields are currently not available in OCaml 5: their returned field values are therefore <b>0</b> .</p>

<p><b>Alert unsynchronized_access.</b> GC parameters are a mutable global state.</p>

<p><i>val set</i> : <b>control -&gt; unit</b></p>

<p><b>set r</b> changes the GC parameters according to the <b>control</b> record <b>r</b> . The normal usage is: <b>Gc.set { (Gc.get()) with Gc.verbose = 0x00d }</b></p>
<p>The <b>major_heap_increment</b> , <b>max_overhead</b> , <b>allocation_policy</b> , and <b>window_size</b> fields are currently not available in OCaml 5: setting them therefore has no effect.</p>

<p><b>Alert unsynchronized_access.</b> GC parameters are a mutable global state.</p>

<p><i>val minor</i> : <b>unit -&gt; unit</b></p>
<p>Trigger a minor collection.</p>

<p><i>val major_slice</i> : <b>int -&gt; int</b></p>

<p><b>major_slice n</b> Do a minor collection and a slice of major collection. <b>n</b> is the size of the slice: the GC will do enough work to free (on average) <b>n</b> words of memory. If <b>n</b> = 0, the GC will try to do enough work to ensure that the next automatic slice has no work to do. This function returns an unspecified integer (currently: 0).</p>

<p><i>val major</i> : <b>unit -&gt; unit</b></p>
<p>Do a minor collection and finish the current major collection cycle.</p>

<p><i>val full_major</i> : <b>unit -&gt; unit</b></p>
<p>Do a minor collection, finish the current major collection cycle, and perform a complete new cycle. This will collect all currently unreachable blocks.</p>

<p><i>val compact</i> : <b>unit -&gt; unit</b></p>
<p>Perform a full major collection and compact the heap. Note that heap compaction is a lengthy operation.</p>

<p><i>val print_stat</i> : <b>out_channel -&gt; unit</b></p>
<p>Print the current values of the memory management counters (in human-readable form) of the total program into the channel argument.</p>

<p><i>val allocated_bytes</i> : <b>unit -&gt; float</b></p>
<p>Return the number of bytes allocated by this domain and potentially a previous domain. It is returned as a <b>float</b> to avoid overflow problems with <b>int</b> on 32-bit machines.</p>

<p><i>val get_minor_free</i> : <b>unit -&gt; int</b></p>
<p>Return the current size of the free space inside the minor heap of this domain.</p>

<p><b>Since</b> 4.03</p>

<p><i>val finalise</i> : <b>('a -&gt; unit) -&gt; 'a -&gt; unit</b></p>

<p><b>finalise f v</b> registers <b>f</b> as a finalisation function for <b>v</b> . <b>v</b> must be heap-allocated. <b>f</b> will be called with <b>v</b> as argument at some point between the first time <b>v</b> becomes unreachable (including through weak pointers) and the time <b>v</b> is collected by the GC. Several functions can be registered for the same value, or even several instances of the same function. Each instance will be called once (or never, if the program terminates before <b>v</b> becomes unreachable).</p>
<p>The GC will call the finalisation functions in the order of deallocation. When several values become unreachable at the same time (i.e. during the same GC cycle), the finalisation functions will be called in the reverse order of the corresponding calls to <b>finalise</b> . If <b>finalise</b> is called in the same order as the values are allocated, that means each value is finalised before the values it depends upon. Of course, this becomes false if additional dependencies are introduced by assignments.</p>
<p>In the presence of multiple OCaml threads it should be assumed that any particular finaliser may be executed in any of the threads.</p>
<p>Anything reachable from the closure of finalisation functions is considered reachable, so the following code will not work as expected:</p>
<p>- <b>let v = ... in Gc.finalise (fun _ -&gt; ...v...) v</b></p>
<p>Instead you should make sure that <b>v</b> is not in the closure of the finalisation function by writing:</p>
<p>- <b>let f = fun x -&gt; ... let v = ... in Gc.finalise f v</b></p>
<p>The <b>f</b> function can use all features of OCaml, including assignments that make the value reachable again. It can also loop forever (in this case, the other finalisation functions will not be called during the execution of f, unless it calls <b>finalise_release</b> ). It can call <b>finalise</b> on <b>v</b> or other values to register other functions or even itself. It can raise an exception; in this case the exception will interrupt whatever the program was doing when the function was called.</p>

<p><b>finalise</b> will raise <b>Invalid_argument</b> if <b>v</b> is not guaranteed to be heap-allocated. Some examples of values that are not heap-allocated are integers, constant constructors, booleans, the empty array, the empty list, the unit value. The exact list of what is heap-allocated or not is implementation-dependent. Some constant values can be heap-allocated but never deallocated during the lifetime of the program, for example a list of integer constants; this is also implementation-dependent. Note that values of types <b>float</b> are sometimes allocated and sometimes not, so finalising them is unsafe, and <b>finalise</b> will also raise <b>Invalid_argument</b> for them. Values of type <b>'a Lazy.t</b> (for any <b>'a</b> ) are like <b>float</b> in this respect, except that the compiler sometimes optimizes them in a way that prevents <b>finalise</b> from detecting them. In this case, it will not raise <b>Invalid_argument</b> , but you should still avoid calling <b>finalise</b> on lazy values.</p>
<p>The results of calling <b>String.make</b> , <b>Bytes.make</b> , <b>Bytes.create</b> , <b>Array.make</b> , and <b>ref</b> are guaranteed to be heap-allocated and non-constant except when the length argument is <b>0</b> .</p>

<p><i>val finalise_last</i> : <b>(unit -&gt; unit) -&gt; 'a -&gt; unit</b></p>
<p>same as <b>Gc.finalise</b> except the value is not given as argument. So you can't use the given value for the computation of the finalisation function. The benefit is that the function is called after the value is unreachable for the last time instead of the first time. So contrary to <b>Gc.finalise</b> the value will never be reachable again or used again. In particular every weak pointer and ephemeron that contained this value as key or data is unset before running the finalisation function. Moreover the finalisation functions attached with <b>Gc.finalise</b> are always called before the finalisation functions attached with <b>Gc.finalise_last</b> .</p>

<p><b>Since</b> 4.04</p>

<p><i>val finalise_release</i> : <b>unit -&gt; unit</b></p>
<p>A finalisation function may call <b>finalise_release</b> to tell the GC that it can launch the next finalisation function without waiting for the current one to return.</p>

<p><i>type alarm</i></p>

<p>An alarm is a piece of data that calls a user function at the end of major GC cycle. The following functions are provided to create and delete alarms.</p>

<p><i>val create_alarm</i> : <b>(unit -&gt; unit) -&gt; alarm</b></p>

<p><b>create_alarm f</b> will arrange for <b>f</b> to be called at the end of major GC cycles, not caused by <b>f</b> itself, starting with the current cycle or the next one. <b>f</b> will run on the same domain that created the alarm, until the domain exits or <b>delete_alarm</b> is called. A value of type <b>alarm</b> is returned that you can use to call <b>delete_alarm</b> .</p>
<p>It is not guaranteed that the Gc alarm runs at the end of every major GC cycle, but it is guaranteed that it will run eventually.</p>
<p>As an example, here is a crude way to interrupt a function if the memory consumption of the program exceeds a given <b>limit</b> in MB, suitable for use in the toplevel:</p>

<pre>let run_with_memory_limit (limit : int) (f : unit -&gt; 'a) : 'a =
  let limit_memory () =
    let mem = Gc.(quick_stat ()).heap_words in
    if mem / (1024 * 1024) &gt; limit / (Sys.word_size / 8) then
      raise Out_of_memory
  in
  let alarm = Gc.create_alarm limit_memory in
  Fun.protect f ~finally:(fun () -&gt; Gc.delete_alarm alarm ; Gc.compact ())
   
</pre>

<p><i>val delete_alarm</i> : <b>alarm -&gt; unit</b></p>

<p><b>delete_alarm a</b> will stop the calls to the function associated to <b>a</b> . Calling <b>delete_alarm a</b> again has no effect.</p>

<p><i>val eventlog_pause</i> : <b>unit -&gt; unit</b></p>
<p><b>Deprecated.</b> Use Runtime_events.pause instead.</p>

<p><i>val eventlog_resume</i> : <b>unit -&gt; unit</b></p>
<p><b>Deprecated.</b> Use Runtime_events.resume instead.</p>

<p><i>module Memprof :</i> <b>sig end</b></p>

<p><b>Memprof</b> is a profiling engine which randomly samples allocated memory words. Every allocated word has a probability of being sampled equal to a configurable sampling rate. Once a block is sampled, it becomes tracked. A tracked block triggers a user-defined callback as soon as it is allocated, promoted or deallocated.</p>
<p>Since blocks are composed of several words, a block can potentially be sampled several times. If a block is sampled several times, then each of the callbacks is called once for each event of this block: the multiplicity is given in the <b>n_samples</b> field of the <b>allocation</b> structure.</p>
<p>This engine makes it possible to implement a low-overhead memory profiler as an OCaml library.</p>
<p>Note: this API is EXPERIMENTAL. It may change without prior notice.</p>

<p><i>type suspended_collection_work</i></p>

<p><i>val ramp_up</i> : <b>(unit -&gt; 'a) -&gt; 'a * suspended_collection_work</b></p>
<p>In general, the OCaml GC assumes that the program runs in a &quot;steady state&quot; where peak memory usage remains constant: for each newly allocated work, it assumes that one work has become unreachable and will try to collect it during the next GC slice.</p>
<p>This assumption is incorrect at the points during program execution where the live memory increases instead of remaining stable: the steady-state assumption will make the GC work harder at no benefit as it will not find more memory to collect.</p>

<p><b>ramp_up f</b> puts the current domain in a &quot;ramp-up&quot; phase for the duration of the evaluation of <b>f ()</b> , letting the GC know that the steady-state assumption does not hold; it should be used when you know that the live memory of the program will increase significantly.</p>
<p>During a ramp-up phase, the GC will not try to work harder for new allocations: the corresponding collection work is &quot;suspended&quot;. The total amount of suspended collection work is returned by <b>ramp_up</b> along with the result of the function.</p>
<p>If the user discards this suspended work (by doing nothing with it), the GC will never accelerate to recover the corresponding amount of memory. This is appropriate if the ramp-up work allocates long-lived memory that remains live until the end of the program execution.</p>
<p>If the user knows that at a certain point in the program the live memory consumption has been reduced by the corresponding amount -- typically, because the memory allocated during <b>ramp_up</b> has become unused -- then they should call <b>Gc.ramp_down</b> below to have the GC &quot;resume&quot; this collection work.</p>
<p>If <b>f ()</b> raises an exception, the ramp-up phase terminates, the collection work that was suspended is resumed, and the exception is re-raised.</p>
<p>If <b>f ()</b> performs an effect, the effect is not handled and an <b>Effect.Unhandled</b> exception is thrown instead.</p>

<p><i>val ramp_down</i> : <b>suspended_collection_work -&gt; unit</b></p>
<p>Notify the GC about some amount of collection work that was suspended during a ramp-up phase, to be resumed now.</p>

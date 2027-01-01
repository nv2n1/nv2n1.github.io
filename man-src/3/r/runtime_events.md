---
title: "Runtime_events(3)"
name: "runtime_events"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runtime_events/"
description: "Runtime_events – Runtime events - ring buffer-based runtime tracing"
---

<p>Runtime_events – Runtime events - ring buffer-based runtime tracing</p> <h2>Module</h2>
<p>Module Runtime_events</p> <h2>Documentation</h2>
<p>Module <b>Runtime_events</b> <br/> : <b>sig end</b></p>

<p>Runtime events - ring buffer-based runtime tracing</p>
<p>This module enables users to enable and subscribe to tracing events from the Garbage Collector and other parts of the OCaml runtime. This can be useful for diagnostic or performance monitoring purposes. This module can be used to subscribe to events for the current process or external processes asynchronously.</p>
<p>When enabled (either via setting the OCAML_RUNTIME_EVENTS_START environment variable or calling Runtime_events.start) a file with the pid of the process and extension .events will be created. By default this is in the current directory but can be over-ridden by the OCAML_RUNTIME_EVENTS_DIR environment variable. Each domain maintains its own ring buffer in a section of the larger file into which it emits events.</p>
<p>There is additionally a set of C APIs in runtime_events.h that can enable zero-impact monitoring of the current process or bindings for other languages.</p>
<p>The runtime events system's behaviour can be controlled by the following environment variables:</p>

<p>-OCAML_RUNTIME_EVENTS_START if set will cause the runtime events system to be started as part of the OCaml runtime initialization.</p>

<p>-OCAML_RUNTIME_EVENTS_DIR sets the directory where the runtime events ring buffers will be located. If not present the program's working directory will be used.</p>

<p>-OCAML_RUNTIME_EVENTS_PRESERVE if set will prevent the OCaml runtime from removing its ring buffers when it terminates. This can help if monitoring very short running programs.</p>

<p><i>type runtime_counter</i> = <br/> | EV_C_FORCE_MINOR_ALLOC_SMALL (* Triggering of a minor collection due to a full minor heap.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_FORCE_MINOR_MAKE_VECT (* Triggering of a minor collection due to Array.make.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_FORCE_MINOR_SET_MINOR_HEAP_SIZE (* Triggering of a minor collection due to Gc.minor_heap_size.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_FORCE_MINOR_MEMPROF (* Triggering of a minor collection during memprof young sampling.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MINOR_PROMOTED (* Total words promoted from the minor heap to the major in the last minor collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_MINOR_ALLOCATED (* Total bytes allocated in the minor heap in the last minor collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_REQUEST_MAJOR_ALLOC_SHR (* Major slice requested due to allocation in major heap.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_REQUEST_MAJOR_ADJUST_GC_SPEED (* Major slice requested by <b>caml_adjust_gc_speed</b> .</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_REQUEST_MINOR_REALLOC_REF_TABLE (* Triggering of a minor collection due to ref table reallocation.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_REQUEST_MINOR_REALLOC_EPHE_REF_TABLE (* Triggering of a minor collection due to ephe_ref table reallocation.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_REQUEST_MINOR_REALLOC_CUSTOM_TABLE (* Triggering of a minor collection due to custom table reallocation.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_C_MAJOR_HEAP_POOL_WORDS (* Total words in a Domain's major heap pools. This is the sum of unallocated and live words in each pool.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_POOL_LIVE_WORDS (* Current live words in a Domain's major heap pools.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_LARGE_WORDS (* Total words of a Domain's major heap large allocations. A large allocation is an allocation larger than the largest sized pool.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_POOL_FRAG_WORDS (* Words in a Domain's major heap pools lost to fragmentation. This is due to there not being a pool with the exact size of an allocation and a larger sized pool needing to be used.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_POOL_LIVE_BLOCKS (* Live blocks of a Domain's major heap pools.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_LARGE_BLOCKS (* Live blocks of a Domain's major heap large allocations.</p>

<p><b>Since</b> 5.1 <br/> *) <br/> | EV_C_MAJOR_HEAP_WORDS (* Major heap size in words of a Domain.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_ALLOCATED_WORDS (* Allocations to the major heap of this Domain in words, since the last major slice.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_ALLOCATED_WORK (* The amount of major GC 'work' needing to be done as a result of allocations to the major heap of this Domain in words, since the last major slice.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_DEPENDENT_WORK (* The amount of major GC 'work' needing to be done as a result of dependent allocations to the major heap of this Domain in words, since the last major slice. Dependent memory is non-heap memory that depends on heap memory being collected in order to be freed.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_EXTRA_WORK (* The amount of major GC 'work' needing to be done as a result of extra non-memory resources that are dependent on heap memory being collected in order to be freed.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_WORK_COUNTER (* The global amount of major GC 'work' done by all domains since the program began.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_ALLOC_COUNTER (* The global words of major GC allocations done by all domains since the program began.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_SLICE_TARGET (* The target amount of global 'work' that should be done by all domains at the end of the major slice (see EV_C_MAJOR_SLICE_COUNTER).</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_C_MAJOR_SLICE_BUDGET (* The budget in 'work' that a domain has to do during the major slice.</p>

<p><b>Since</b> 5.3 <br/> *)</p>

<p>The type for counter events emitted by the runtime. Counter events are used to measure a quantity at a point in time or record the occurence of an event. In the latter case their value will be one.</p>

<p><i>type runtime_phase</i> = <br/> | EV_EXPLICIT_GC_SET (* Event spanning a call to Gc.set.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_STAT (* Event spanning a call to Gc.stat.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_MINOR (* Event spanning a call to Gc.minor, which forces a minor collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_MAJOR (* Event spanning a call to Gc.major, which forces a major collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_FULL_MAJOR (* Event spanning a call to Gc.full_major, which forces a full major collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_COMPACT (* Event spanning a call to Gc.compact, which triggers a compaction.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR (* Event spanning any major GC work.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_SWEEP (* Event spanning the sweeping work of a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_MARK_ROOTS (* Event spanning the marking of roots in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_MEMPROF_ROOTS (* Event spanning the marking of memprof roots in a major GC.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_MAJOR_MARK (* Event spanning the marking of the heap in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR (* Event spanning any minor GC work.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_LOCAL_ROOTS (* Event spanning the scanning and major allocation of local roots during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_MEMPROF_ROOTS (* Event spanning the scanning and promotion of memprof roots in a minor GC.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_MINOR_MEMPROF_CLEAN (* Event spanning cleaning and updating of memprof structures at the end of a minor GC.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_MINOR_FINALIZED (* Event spanning the running of finalisers for dead custom blocks at the end of a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_EXPLICIT_GC_MAJOR_SLICE (* Event spanning a call to Gc.major_slice.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_FINALISE_UPDATE_FIRST (* Event spanning time spent in the first phase of finalisation at the end of a major GC cycle.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_FINALISE_UPDATE_LAST (* Event spanning time spent in the last phase of finalisation at the end of a major GC cycle.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_INTERRUPT_REMOTE (* Event spanning work triggered by an interrupt from another domain. This is usually a stop-the-world request.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_EPHE_MARK (* Event spanning the marking of ephemeron tables in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_EPHE_SWEEP (* Event spanning the sweeping of ephemeron tables in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_FINISH_MARKING (* Event spanning work done at the end of marking in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_GC_CYCLE_DOMAINS (* Event spanning work done at the end of a major GC cycle. This includes a minor collection.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_GC_PHASE_CHANGE (* Event spanning the change of phase in the major GC which involves a global barrier.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_GC_STW (* Event spanning the stop-the-world phase done at the end of a major GC cycle.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_MARK_OPPORTUNISTIC (* Event spanning the work done during opportunistic marking in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_SLICE (* Event spanning the work done during a major slice in a major GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_FINISH_CYCLE (* Event spanning attempts to drive all domains to the end of a major GC cycle.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_CLEAR (* Event spanning the cleaning of the minor heap and supporting structures at the end of a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_FINALIZERS_OLDIFY (* Event spanning the promotion of finalisers during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_GLOBAL_ROOTS (* Event spanning the scanning and major allocation of global roots during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_LEAVE_BARRIER (* Event spanning the time spent in the barrier at the end of a minor GC, waiting for all domains to finish their work.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_STW_API_BARRIER (* Event spanning the time spent waiting for all other domains to reach the stop-the-world entry barrier.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_STW_HANDLER (* Event spanning the time spent in the stop-the-world handler, including time spent in the stop-the-world callback itself.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_STW_LEADER (* Event spanning the time spent as the leader of a stop-the-world.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_FINISH_SWEEPING (* Event spanning the time spent finishing sweeping when forced to as part of domain termination.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MAJOR_MEMPROF_CLEAN (* Event spanning the time spent cleaning memprof structures at the end of a major GC.</p>

<p><b>Since</b> 5.3 <br/> *) <br/> | EV_MINOR_FINALIZERS_ADMIN (* Event spanning finalisers book-keeping at the end of a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_REMEMBERED_SET (* Event spanning the scanning and major allocation of remembered sets during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_REMEMBERED_SET_PROMOTE (* Event spanning the promotion of blocks in the remembered set and global roots during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_MINOR_LOCAL_ROOTS_PROMOTE (* Event spanning the promotion of local roots during a minor GC.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_DOMAIN_CONDITION_WAIT (* Event spanning waiting in Condition.wait.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_DOMAIN_RESIZE_HEAP_RESERVATION (* Event spanning resizing the domain heap reservation, as a result of minor heap size changes.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_COMPACT (* Event spanning compaction of the heap during a call to Gc.compact.</p>

<p><b>Since</b> 5.2 <br/> *) <br/> | EV_COMPACT_EVACUATE (* Event spanning evacuating major GC pools during a compaction.</p>

<p><b>Since</b> 5.2 <br/> *) <br/> | EV_COMPACT_FORWARD (* Event spanning the walking of the heap to update changed pointers after an evacuation during a compaction.</p>

<p><b>Since</b> 5.2 <br/> *) <br/> | EV_COMPACT_RELEASE (* Event spanning releasing the evacuated pools at the end of a compaction.</p>

<p><b>Since</b> 5.2 <br/> *) <br/> | EV_EMPTY_MINOR (* Event spanning a domain needing to empty its minor heap for a new allocation. This includes time spent trying to become stop-the-world leader.</p>

<p><b>Since</b> 5.4 <br/> *)</p>

<p>The type for span events emitted by the runtime.</p>

<p><i>type lifecycle</i> = <br/> | EV_RING_START (* Event indicating that the Runtime_events ring buffer has been started. Includes the PID of the process as an argument.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_RING_STOP (* Event indicating that the Runtime_events ring buffer has been stopped.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_RING_PAUSE (* Event indicating that the Runtime_events ring buffer has been paused.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_RING_RESUME (* Event indicating that the Runtime_events ring buffer has been resumed.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_FORK_PARENT (* Event indicating that a fork has occurred and the current domain is the parent. Includes the PID of the child as an argument.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_FORK_CHILD (* Event indicating that a fork has occurred and the current domain is the child.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_DOMAIN_SPAWN (* Event indicating that a new domain has been spawned. Includes the PID of the new domain as an argument.</p>

<p><b>Since</b> 5.0 <br/> *) <br/> | EV_DOMAIN_TERMINATE (* Event indicating that a domain has terminated. Includes the PID of the domain as an argument.</p>

<p><b>Since</b> 5.0 <br/> *)</p>

<p>Lifecycle events for Runtime_events and domains.</p>

<p><i>val lifecycle_name</i> : <b>lifecycle -&gt; string</b></p>
<p>Return a string representation of a given lifecycle event type.</p>

<p><i>val runtime_phase_name</i> : <b>runtime_phase -&gt; string</b></p>
<p>Return a string representation of a given runtime phase event type.</p>

<p><i>val runtime_counter_name</i> : <b>runtime_counter -&gt; string</b></p>
<p>Return a string representation of a given runtime counter type.</p>

<p><i>type cursor</i></p>

<p>Type of the cursor used when consuming.</p>

<p><i>module Timestamp :</i> <b>sig end</b></p>

<p><i>module Type :</i> <b>sig end</b></p>

<p><i>module User :</i> <b>sig end</b></p>

<p><i>module Callbacks :</i> <b>sig end</b></p>

<p><i>val start</i> : <b>unit -&gt; unit</b></p>

<p><b>start ()</b> will start the collection of events in the runtime if not already started.</p>
<p>Events can be consumed by creating a cursor with <b>create_cursor</b> and providing a set of callbacks to be called for each type of event.</p>

<p><i>val path</i> : <b>unit -&gt; string option</b></p>
<p>If runtime events are being collected, <b>path ()</b> returns <b>Some p</b> where <b>p</b> is a path to the runtime events file. Otherwise, it returns None.</p>

<p><i>val pause</i> : <b>unit -&gt; unit</b></p>

<p><b>pause ()</b> will pause the collection of events in the runtime. Traces are collected if the program has called <b>Runtime_events.start ()</b> or the OCAML_RUNTIME_EVENTS_START environment variable has been set.</p>

<p><i>val resume</i> : <b>unit -&gt; unit</b></p>

<p><b>resume ()</b> will resume the collection of events in the runtime. Traces are collected if the program has called <b>Runtime_events.start ()</b> or the OCAML_RUNTIME_EVENTS_START environment variable has been set.</p>

<p><i>val create_cursor</i> : <b>(string * int) option -&gt; cursor</b></p>

<p><b>create_cursor path_pid</b> creates a cursor to read from an runtime_events. Cursors can be created for runtime_events in and out of process. A runtime_events ring-buffer may have multiple cursors reading from it at any point in time and a program may have multiple cursors open concurrently (for example if multiple consumers want different sets of events). If <b>path_pid</b> is None then a cursor is created for the current process. Otherwise the pair contains a string <b>path</b> to the directory that contains the <b>pid</b> .events file and int <b>pid</b> for the runtime_events of an external process to monitor.</p>

<p><i>val free_cursor</i> : <b>cursor -&gt; unit</b></p>
<p>Free a previously created runtime_events cursor.</p>

<p><i>val read_poll</i> : <b>cursor -&gt; Callbacks.t -&gt; int option -&gt; int</b></p>

<p><b>read_poll cursor callbacks max_option</b> calls the corresponding functions on <b>callbacks</b> for up to <b>max_option</b> events read off <b>cursor</b> 's runtime_events and returns the number of events read.</p>

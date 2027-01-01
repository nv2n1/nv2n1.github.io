---
title: "Printexc(3)"
name: "printexc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printexc/"
description: "Printexc – Facilities for printing exceptions and inspecting current call stack."
---

<p>Printexc – Facilities for printing exceptions and inspecting current call stack.</p> <h2>Module</h2>
<p>Module Printexc</p> <h2>Documentation</h2>
<p>Module <b>Printexc</b> <br/> : <b>sig end</b></p>

<p>Facilities for printing exceptions and inspecting current call stack.</p>

<p><i>type t</i> = <b>exn</b> = ..</p>

<p>The type of exception values.</p>

<p><i>val to_string</i> : <b>exn -&gt; string</b></p>

<p><b>Printexc.to_string e</b> returns a string representation of the exception <b>e</b> .</p>

<p><i>val to_string_default</i> : <b>exn -&gt; string</b></p>

<p><b>Printexc.to_string_default e</b> returns a string representation of the exception <b>e</b> , ignoring all registered exception printers.</p>

<p><b>Since</b> 4.09</p>

<p><i>val print</i> : <b>('a -&gt; 'b) -&gt; 'a -&gt; 'b</b></p>

<p><b>Printexc.print fn x</b> applies <b>fn</b> to <b>x</b> and returns the result. If the evaluation of <b>fn x</b> raises any exception, the name of the exception is printed on standard error output, and the exception is raised again. The typical use is to catch and report exceptions that escape a function application.</p>

<p><i>val catch</i> : <b>('a -&gt; 'b) -&gt; 'a -&gt; 'b</b></p>
<p><b>Deprecated.</b> This function is no longer needed.</p>

<p><b>Printexc.catch fn x</b> is similar to <b>Printexc.print</b> , but aborts the program with exit code 2 after printing the uncaught exception. This function is deprecated: the runtime system is now able to print uncaught exceptions as precisely as <b>Printexc.catch</b> does. Moreover, calling <b>Printexc.catch</b> makes it harder to track the location of the exception using the debugger or the stack backtrace facility. So, do not use <b>Printexc.catch</b> in new code.</p>

<p><i>val print_backtrace</i> : <b>out_channel -&gt; unit</b></p>

<p><b>Printexc.print_backtrace oc</b> prints an exception backtrace on the output channel <b>oc</b> . The backtrace lists the program locations where the most-recently raised exception was raised and where it was propagated through function calls.</p>
<p>If the call is not inside an exception handler, the returned backtrace is unspecified. If the call is after some exception-catching code (before in the handler, or in a when-guard during the matching of the exception handler), the backtrace may correspond to a later exception than the handled one.</p>

<p><b>Since</b> 3.11</p>

<p><i>val get_backtrace</i> : <b>unit -&gt; string</b></p>

<p><b>Printexc.get_backtrace ()</b> returns a string containing the same exception backtrace that <b>Printexc.print_backtrace</b> would print. Same restriction usage than <b>Printexc.print_backtrace</b> .</p>

<p><b>Since</b> 3.11</p>

<p><i>val record_backtrace</i> : <b>bool -&gt; unit</b></p>

<p><b>Printexc.record_backtrace b</b> turns recording of exception backtraces on (if <b>b = true</b> ) or off (if <b>b = false</b> ). Initially, backtraces are not recorded, unless the <b>b</b> flag is given to the program through the <b>OCAMLRUNPARAM</b> variable.</p>

<p><b>Since</b> 3.11</p>

<p><i>val backtrace_status</i> : <b>unit -&gt; bool</b></p>

<p><b>Printexc.backtrace_status()</b> returns <b>true</b> if exception backtraces are currently recorded, <b>false</b> if not.</p>

<p><b>Since</b> 3.11</p>

<p><i>val register_printer</i> : <b>(exn -&gt; string option) -&gt; unit</b></p>

<p><b>Printexc.register_printer fn</b> registers <b>fn</b> as an exception printer. The printer should return <b>None</b> or raise an exception if it does not know how to convert the passed exception, and <b>Some</b> <br/> s with <b>s</b> the resulting string if it can convert the passed exception. Exceptions raised by the printer are ignored.</p>
<p>When converting an exception into a string, the printers will be invoked in the reverse order of their registrations, until a printer returns a <b>Some s</b> value (if no such printer exists, the runtime will use a generic printer).</p>
<p>When using this mechanism, one should be aware that an exception backtrace is attached to the thread that saw it raised, rather than to the exception itself. Practically, it means that the code related to <b>fn</b> should not use the backtrace if it has itself raised an exception before.</p>

<p><b>Since</b> 3.11.2</p>

<p><i>val use_printers</i> : <b>exn -&gt; string option</b></p>

<p><b>Printexc.use_printers e</b> returns <b>None</b> if there are no registered printers and <b>Some s</b> with <b>s</b> the resulting string otherwise.</p>

<p><b>Since</b> 4.09</p>

 <h3>Raw backtraces</h3>
<p><i>type raw_backtrace</i></p>

<p>The type <b>raw_backtrace</b> stores a backtrace in a low-level format, which can be converted to usable form using <b>raw_backtrace_entries</b> and <b>backtrace_slots_of_raw_entry</b> below.</p>
<p>Converting backtraces to <b>backtrace_slot</b> s is slower than capturing the backtraces. If an application processes many backtraces, it can be useful to use <b>raw_backtrace</b> to avoid or delay conversion.</p>
<p>Raw backtraces cannot be marshalled. If you need marshalling, you should use the array returned by the <b>backtrace_slots</b> function of the next section.</p>

<p><b>Since</b> 4.01</p>

<p><i>type raw_backtrace_entry</i> = private <b>int</b></p>

<p>A <b>raw_backtrace_entry</b> is an element of a <b>raw_backtrace</b> .</p>
<p>Each <b>raw_backtrace_entry</b> is an opaque integer, whose value is not stable between different programs, or even between different runs of the same binary.</p>
<p>A <b>raw_backtrace_entry</b> can be converted to a usable form using <b>backtrace_slots_of_raw_entry</b> below. Note that, due to inlining, a single <b>raw_backtrace_entry</b> may convert to several <b>backtrace_slot</b> s. Since the values of a <b>raw_backtrace_entry</b> are not stable, they cannot be marshalled. If they are to be converted, the conversion must be done by the process that generated them.</p>
<p>Again due to inlining, there may be multiple distinct raw_backtrace_entry values that convert to equal <b>backtrace_slot</b> s. However, if two <b>raw_backtrace_entry</b> s are equal as integers, then they represent the same <b>backtrace_slot</b> s.</p>

<p><b>Since</b> 4.12</p>

<p><i>val raw_backtrace_entries</i> : <b>raw_backtrace -&gt; raw_backtrace_entry array</b></p>
<p><b>Since</b> 4.12</p>

<p><i>val get_raw_backtrace</i> : <b>unit -&gt; raw_backtrace</b></p>

<p><b>Printexc.get_raw_backtrace ()</b> returns the same exception backtrace that <b>Printexc.print_backtrace</b> would print, but in a raw format. Same restriction usage than <b>Printexc.print_backtrace</b> .</p>

<p><b>Since</b> 4.01</p>

<p><i>val print_raw_backtrace</i> : <b>out_channel -&gt; raw_backtrace -&gt; unit</b></p>
<p>Print a raw backtrace in the same format <b>Printexc.print_backtrace</b> uses.</p>

<p><b>Since</b> 4.01</p>

<p><i>val raw_backtrace_to_string</i> : <b>raw_backtrace -&gt; string</b></p>
<p>Return a string from a raw backtrace, in the same format <b>Printexc.get_backtrace</b> uses.</p>

<p><b>Since</b> 4.01</p>

<p><i>val raise_with_backtrace</i> : <b>exn -&gt; raw_backtrace -&gt; 'a</b></p>
<p>Reraise the exception using the given raw_backtrace for the origin of the exception</p>

<p><b>Since</b> 4.05</p>

 <h3>Current call stack</h3>
<p><i>val get_callstack</i> : <b>int -&gt; raw_backtrace</b></p>

<p><b>Printexc.get_callstack n</b> returns a description of the top of the call stack on the current program point (for the current thread), with at most <b>n</b> entries. (Note: this function is not related to exceptions at all, despite being part of the <b>Printexc</b> module.)</p>

<p><b>Since</b> 4.01</p>

 <h3>Uncaught exceptions</h3>
<p><i>val default_uncaught_exception_handler</i> : <b>exn -&gt; raw_backtrace -&gt; unit</b></p>

<p><b>Printexc.default_uncaught_exception_handler</b> prints the exception and backtrace on standard error output.</p>

<p><b>Since</b> 4.11</p>

<p><i>val set_uncaught_exception_handler</i> : <b>(exn -&gt; raw_backtrace -&gt; unit) -&gt; unit</b></p>

<p><b>Printexc.set_uncaught_exception_handler fn</b> registers <b>fn</b> as the handler for uncaught exceptions. The default handler is <b>Printexc.default_uncaught_exception_handler</b> .</p>
<p>Note that when <b>fn</b> is called all the functions registered with <b>at_exit</b> have already been called. Because of this you must make sure any output channel <b>fn</b> writes on is flushed.</p>
<p>Also note that exceptions raised by user code in the interactive toplevel are not passed to this function as they are caught by the toplevel itself.</p>
<p>If <b>fn</b> raises an exception, both the exceptions passed to <b>fn</b> and raised by <b>fn</b> will be printed with their respective backtrace.</p>

<p><b>Since</b> 4.02</p>

 <h3>Manipulation of backtrace information</h3>
<p>These functions are used to traverse the slots of a raw backtrace and extract information from them in a programmer-friendly format.</p>
<p><i>type backtrace_slot</i></p>

<p>The abstract type <b>backtrace_slot</b> represents a single slot of a backtrace.</p>

<p><b>Since</b> 4.02</p>

<p><i>val backtrace_slots</i> : <b>raw_backtrace -&gt; backtrace_slot array option</b></p>
<p>Returns the slots of a raw backtrace, or <b>None</b> if none of them contain useful information.</p>
<p>In the return array, the slot at index <b>0</b> corresponds to the most recent function call, raise, or primitive <b>get_backtrace</b> call in the trace.</p>
<p>Some possible reasons for returning <b>None</b> are as follow:</p>
<p>-none of the slots in the trace come from modules compiled with debug information ( <b>-g</b> )</p>
<p>-the program is a bytecode program that has not been linked with debug information enabled ( <b>ocamlc -g</b> )</p>

<p><b>Since</b> 4.02</p>

<p><i>val backtrace_slots_of_raw_entry</i> : <b>raw_backtrace_entry -&gt; backtrace_slot array option</b></p>
<p>Returns the slots of a single raw backtrace entry, or <b>None</b> if this entry lacks debug information.</p>
<p>Slots are returned in the same order as <b>backtrace_slots</b> : the slot at index <b>0</b> is the most recent call, raise, or primitive, and subsequent slots represent callers.</p>

<p><b>Since</b> 4.12</p>

<p><i>type location</i> = { <br/> filename : <b>string</b> ; <br/> line_number : <b>int</b> ; <br/> start_char : <b>int</b> ; <br/> end_char : <b>int</b> ; <br/> end_line : <b>int</b> ; (* .B &quot;Since&quot; 5.2 <br/> *) <br/> end_col : <b>int</b> ; (* .B &quot;Since&quot; 5.2 <br/> *) <br/> }</p>

<p>The type of location information found in backtraces. <b>start_char</b> and <b>end_char</b> are positions relative to the beginning of <b>line_number</b> . <b>end_col</b> is relative to the beginning of <b>end_line</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>module Slot :</i> <b>sig end</b></p>

<p><b>Since</b> 4.02</p>

 <h3>Raw backtrace slots</h3>
<p><i>type raw_backtrace_slot</i></p>

<p>This type is used to iterate over the slots of a <b>raw_backtrace</b> . For most purposes, <b>backtrace_slots_of_raw_entry</b> is easier to use.</p>
<p>Like <b>raw_backtrace_entry</b> , values of this type are process-specific and must absolutely not be marshalled, and are unsafe to use for this reason (marshalling them may not fail, but un-marshalling and using the result will result in undefined behavior).</p>
<p>Elements of this type can still be compared and hashed: when two elements are equal, then they represent the same source location (the converse is not necessarily true in presence of inlining, for example).</p>

<p><b>Since</b> 4.02</p>

<p><i>val raw_backtrace_length</i> : <b>raw_backtrace -&gt; int</b></p>

<p><b>raw_backtrace_length bckt</b> returns the number of slots in the backtrace <b>bckt</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val get_raw_backtrace_slot</i> : <b>raw_backtrace -&gt; int -&gt; raw_backtrace_slot</b></p>

<p><b>get_raw_backtrace_slot bckt pos</b> returns the slot in position <b>pos</b> in the backtrace <b>bckt</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val convert_raw_backtrace_slot</i> : <b>raw_backtrace_slot -&gt; backtrace_slot</b></p>
<p>Extracts the user-friendly <b>backtrace_slot</b> from a low-level <b>raw_backtrace_slot</b> .</p>

<p><b>Since</b> 4.02</p>

<p><i>val get_raw_backtrace_next_slot</i> : <b>raw_backtrace_slot -&gt; raw_backtrace_slot option</b></p>

<p><b>get_raw_backtrace_next_slot slot</b> returns the next slot inlined, if any.</p>
<p>Sample code to iterate over all frames (inlined and non-inlined):</p>
<pre>      (* Iterate over inlined frames *)
      let rec iter_raw_backtrace_slot f slot =
        f slot;
        match get_raw_backtrace_next_slot slot with
        | None -&gt; ()
        | Some slot' -&gt; iter_raw_backtrace_slot f slot'

      (* Iterate over stack frames *)
      let iter_raw_backtrace f bt =
        for i = 0 to raw_backtrace_length bt - 1 do
          iter_raw_backtrace_slot f (get_raw_backtrace_slot bt i)
        done
    
</pre>

<p><b>Since</b> 4.04</p>

 <h3>Exception slots</h3>
<p><i>val exn_slot_id</i> : <b>exn -&gt; int</b></p>

<p><b>Printexc.exn_slot_id</b> returns an integer which uniquely identifies the constructor used to create the exception value <b>exn</b> (in the current runtime).</p>

<p><b>Since</b> 4.02</p>

<p><i>val exn_slot_name</i> : <b>exn -&gt; string</b></p>

<p><b>Printexc.exn_slot_name exn</b> returns the internal name of the constructor used to create the exception value <b>exn</b> .</p>

<p><b>Since</b> 4.02</p>

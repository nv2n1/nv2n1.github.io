---

title: "papi_avail(1)"
name: "papi_avail"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_avail/"
description: "papi_avail – provides availability and detailed information for PAPI preset and user defined events."
---

<p>papi_avail – papi_avail utility.</p>
<p>file papi_avail.c</p> <h2>Name</h2>
<p>papi_avail - provides availability and detailed information for PAPI preset and user defined events.</p> <h2>Synopsis</h2>
<pre><code>papi_avail [-adht] [-e event]</code></pre><h2>Description</h2>
<p>papi_avail is a PAPI utility program that reports information about the current PAPI installation and supported preset and user defined events.</p> <h2>Options</h2>
<ul> <li>-h Display help information about this utility.</li> <li>-a Display only the available PAPI events.</li> <li>-c Display only the available PAPI events after a check.</li> <li>-d Display PAPI event information in a more detailed format.</li> <li>-e &lt; event &gt; Display detailed event information for the named event. This event can be a preset event, a user defined event, or a native event. If the event is a preset or a user defined event the output shows a list of native events the event is based on and the formula that is used to compute the events final value.  </li>
</ul>
<p>Event filtering options</p>
<ul> <li>--br Display branch related PAPI preset events</li> <li>--cache Display cache related PAPI preset events</li> <li>--cnd Display conditional PAPI preset events</li> <li>--fp Display Floating Point related PAPI preset events</li> <li>--ins Display instruction related PAPI preset events</li> <li>--idl Display Stalled or Idle PAPI preset events</li> <li>--l1 Display level 1 cache related PAPI preset events</li> <li>--l2 Display level 2 cache related PAPI preset events</li> <li>--l3 Display level 3 cache related PAPI preset events</li> <li>--mem Display memory related PAPI preset events</li> <li>--msc Display miscellaneous PAPI preset events</li> <li>--tlb Display Translation Lookaside Buffer PAPI preset events</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>

<p><b>See also</b></p>
<p>PAPI_derived_event_files</p>

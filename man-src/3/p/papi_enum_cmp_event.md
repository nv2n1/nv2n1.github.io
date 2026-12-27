---
title: "papi_enum_cmp_event(3)"
name: "papi_enum_cmp_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_enum_cmp_event/"
description: "PAPI_enum_cmp_event – Enumerate PAPI preset or native events for a given component."
---

<p>PAPI_enum_cmp_event – Enumerate PAPI preset or native events for a given component.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_enum_cmp_event( int *EventCode, int modifier, int cidx );</p>
<p>Given an event code, <b>PAPI_enum_event</b> replaces the event code with the next available event.</p>
<p>The modifier argument affects which events are returned. For all platforms and event types, a value of PAPI_ENUM_ALL (zero) directs the function to return all possible events. <br/> For native events, the effect of the modifier argument may be different on each platform. See the discussion below for platform-specific definitions.</p>
<p><b>Parameters</b></p>
<p><i>*EventCode</i> A defined preset or native event such as PAPI_TOT_INS.
<br/>
<i>modifier</i> Modifies the search logic. See below for full list. For native events, each platform behaves differently. See platform-specific documentation for details.
<br/>
<i>cidx</i> Specifies the component to search in</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVNT</i> The next requested PAPI preset or native event is not available on the underlying hardware.</p>
<p><b>Examples:</b></p> 

<pre>// Scan for all supported native events on the first component
printf( &quot;Name\t\t\t       Code\t   Description\n&quot; );
do {
    retval = PAPI_get_event_info( i, &amp;info );
    if ( retval == PAPI_OK ) {
    printf( &quot;%-30s %#-10x\n%s\n&quot;, info.symbol, info.event_code, info.long_descr );
    }
} while ( PAPI_enum_cmp_event( &amp;i, PAPI_ENUM_ALL, 0 ) == PAPI_OK );
</pre>

<pre>@par Generic Modifiers
</pre>
<p> <br/> The following values are implemented for preset events</p>
<ul> <li>PAPI_ENUM_EVENTS -- Enumerate all (default)</li> <li>PAPI_ENUM_FIRST -- Enumerate first event (preset or native) preset/native chosen based on type of EventCode</li>
</ul>

<pre>@par Native Modifiers</pre>
<p> <br/> The following values are implemented for native events</p>
<ul> <li>PAPI_NTV_ENUM_UMASKS -- Given an event, iterate through possible umasks one at a time</li> <li>PAPI_NTV_ENUM_UMASK_COMBOS -- Given an event, iterate through all possible combinations of umasks. This is not implemented on libpfm4.</li>
</ul> <p><b>Preset Modifiers</b></p>
<p>The following values are implemented for preset events</p><ul> <li>PAPI_PRESET_ENUM_AVAIL -- enumerate only available presets</li> <li>PAPI_PRESET_ENUM_MSC -- Miscellaneous preset events</li> <li>PAPI_PRESET_ENUM_INS -- Instruction related preset events</li> <li>PAPI_PRESET_ENUM_IDL -- Stalled or Idle preset events</li> <li>PAPI_PRESET_ENUM_BR -- Branch related preset events</li> <li>PAPI_PRESET_ENUM_CND -- Conditional preset events</li> <li>PAPI_PRESET_ENUM_MEM -- Memory related preset events</li> <li>PAPI_PRESET_ENUM_CACH -- Cache related preset events</li> <li>PAPI_PRESET_ENUM_L1 -- L1 cache related preset events</li> <li>PAPI_PRESET_ENUM_L2 -- L2 cache related preset events</li> <li>PAPI_PRESET_ENUM_L3 -- L3 cache related preset events</li> <li>PAPI_PRESET_ENUM_TLB -- Translation Lookaside Buffer events</li> <li>PAPI_PRESET_ENUM_FP -- Floating Point related preset events</li>
</ul> <p><b>ITANIUM Modifiers</b></p>
<p>The following values are implemented for modifier on Itanium:</p><ul> <li>PAPI_NTV_ENUM_IARR - Enumerate IAR (instruction address ranging) events</li> <li>PAPI_NTV_ENUM_DARR - Enumerate DAR (data address ranging) events</li> <li>PAPI_NTV_ENUM_OPCM - Enumerate OPC (opcode matching) events</li> <li>PAPI_NTV_ENUM_IEAR - Enumerate IEAR (instr event address register) events</li> <li>PAPI_NTV_ENUM_DEAR - Enumerate DEAR (data event address register) events</li>
</ul> <p><b>POWER Modifiers</b></p>
<p>The following values are implemented for POWER</p><dl> 
<dt>•</dt> 
<dd>PAPI_NTV_ENUM_GROUPS - Enumerate groups to which an event belongs</dd>
</dl> <p><b>See also</b></p>
<p>PAPI
<br/>
PAPIF
<br/> <b>PAPI_enum_event</b>
<br/>
<b>PAPI_get_event_info</b>
<br/>
<b>PAPI_event_name_to_code</b>
<br/>
PAPI_preset
<br/>
PAPI_native</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

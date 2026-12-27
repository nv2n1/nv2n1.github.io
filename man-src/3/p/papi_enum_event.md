---
title: "papi_enum_event(3)"
name: "papi_enum_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_enum_event/"
description: "PAPI_enum_event – Enumerate PAPI preset or native events."
---

<p>PAPI_enum_event – Enumerate PAPI preset or native events.</p>
  <h2>Detailed Description</h2>
<p><b>C Interface:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/>
int PAPI_enum_event( int * EventCode, int modifier );</p>
<p>Given a preset or native event code, <b>PAPI_enum_event</b> replaces the event code with the next available event in either the preset or native table. The modifier argument affects which events are returned. For all platforms and event types, a value of PAPI_ENUM_ALL (zero) directs the function to return all possible events. <br/> For preset events, a TRUE (non-zero) value currently directs the function to return event codes only for PAPI preset events available on this platform. This may change in the future. For native events, the effect of the modifier argument is different on each platform. See the discussion below for platform-specific definitions.</p>
<p><b>Parameters</b></p>
<p><i>*EventCode</i> A defined preset or native event such as PAPI_TOT_INS.
<br/>
<i>modifier</i> Modifies the search logic. See below for full list. For native events, each platform behaves differently. See platform-specific documentation for details.</p>
<p><b>Return values</b></p>
<p><i>PAPI_ENOEVNT</i> The next requested PAPI preset or native event is not available on the underlying hardware.</p>
<p><b>Examples:</b></p> 

<pre>// Scan for all supported native events on this platform
printf( &quot;Name\t\t\t       Code\t   Description\n&quot; );
do {
    retval = PAPI_get_event_info( i, &amp;info );
    if ( retval == PAPI_OK ) {
    printf( &quot;%-30s %#-10x\n%s\n&quot;, info.symbol, info.event_code, info.long_descr );
    }
} while ( PAPI_enum_event( &amp;i, PAPI_ENUM_ALL ) == PAPI_OK );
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
<p>The following values are implemented for preset events</p><ul> <li>PAPI_PRESET_ENUM_AVAIL -- enumerate only available presets</li> <li>PAPI_PRESET_ENUM_CPU -- enumerate CPU preset events</li> <li>PAPI_PRESET_ENUM_CPU_AVAIL -- enumerate available CPU preset events</li> <li>PAPI_PRESET_ENUM_FIRST_COMP -- enumerate first component preset event</li>
</ul> <p><b>See also</b></p>
<p>PAPI
<br/>
PAPIF
<br/> <b>PAPI_enum_cmp_event</b>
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

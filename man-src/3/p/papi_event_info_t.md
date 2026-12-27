---
title: "papi_event_info_t(3)"
name: "papi_event_info_t"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_event_info_t/"
description: "PAPI_event_info_t"
---

<p>PAPI_event_info_t</p> <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>unsigned int event_code char symbol [1024] char short_descr [64] char long_descr [1024] int component_index char units [64] int location int data_type int value_type int timescope int update_type int update_freq unsigned int count unsigned int event_type char derived [64] char postfix [256] unsigned int code [12] char name [12][256] char note [1024] int num_quals char quals [8][1024] char quals_descrs [8][1024]</p><h2>Field Documentation</h2> <h3>unsigned int PAPI_event_info_t::code[12]</h3>
<p>array of values that further describe the event:</p>
<ul> <li>presets: native event_code values</li> <li>native:, register values(?)</li>
</ul> <h3>int PAPI_event_info_t::component_index</h3>
<p>component this event belongs to</p> <h3>unsigned int PAPI_event_info_t::count</h3>
<p>number of terms (usually 1) in the code and name fields</p>
<ul> <li>presets: these are native events</li> <li>native: these are unused</li>
</ul> <h3>int PAPI_event_info_t::data_type</h3>
<p>data type returned by PAPI</p> <h3>char PAPI_event_info_t::derived[64]</h3>
<p>name of the derived type</p>
<ul> <li>presets: usually NOT_DERIVED</li> <li>native: empty string</li>
</ul> <h3>unsigned int PAPI_event_info_t::event_code</h3>
<p>preset (0x8xxxxxxx) or native (0x4xxxxxxx) event code</p> <h3>unsigned int PAPI_event_info_t::event_type</h3>
<p>event type or category for preset events only</p> <h3>int PAPI_event_info_t::location</h3>
<p>location event applies to</p> <h3>char PAPI_event_info_t::long_descr[1024]</h3>
<p>a longer description: typically a sentence for presets, possibly a paragraph from vendor docs for native events</p> <h3>char PAPI_event_info_t::name[12][256]</h3>
<p>&lt; names of code terms:</p>
<dl> 
<dt>•</dt> 
<dd>presets: native event names,</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>native: descriptive strings for each register value(?)</dd>
</dl> <h3>char PAPI_event_info_t::note[1024]</h3>
<p>an optional developer note supplied with a preset event to delineate platform specific anomalies or restrictions</p> <h3>int PAPI_event_info_t::num_quals</h3>
<p>number of qualifiers</p> <h3>char PAPI_event_info_t::postfix[256]</h3>
<p>string containing postfix operations; only defined for preset events of derived type DERIVED_POSTFIX</p> <h3>char PAPI_event_info_t::quals[8][1024]</h3>
<p>qualifiers</p> <h3>char PAPI_event_info_t::quals_descrs[8][1024]</h3>
<p>qualifier descriptions</p> <h3>char PAPI_event_info_t::short_descr[64]</h3>
<p>a short description suitable for use as a label</p> <h3>char PAPI_event_info_t::symbol[1024]</h3>
<p>name of the event</p> <h3>int PAPI_event_info_t::timescope</h3>
<p>from start, etc.</p> <h3>char PAPI_event_info_t::units[64]</h3>
<p>units event is measured in</p> <h3>int PAPI_event_info_t::update_freq</h3>
<p>how frequently event is updated</p> <h3>int PAPI_event_info_t::update_type</h3>
<p>how event is updated</p> <h3>int PAPI_event_info_t::value_type</h3>
<p>sum or absolute</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

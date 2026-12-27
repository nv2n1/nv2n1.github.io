---
title: "papi_get_event_info(3)"
name: "papi_get_event_info"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_get_event_info/"
description: "PAPI_get_event_info – Get the event's name and description info."
---

<p>PAPI_get_event_info – Get the event's name and description info.</p>
  <h2>Detailed Description</h2>
<p><b>Parameters</b></p>
<p><i>EventCode</i> event code (preset or native)
<br/>
<i>info</i> structure with the event information <b>PAPI_event_info_t</b></p>
<p><b>Return values</b></p>
<p><i>PAPI_EINVAL</i> One or more of the arguments is invalid.
<br/>
<i>PAPI_ENOTPRESET</i> The PAPI preset mask was set, but the hardware event specified is not a valid PAPI preset.
<br/>
<i>PAPI_ENOEVNT</i> The PAPI preset is not available on the underlying hardware.</p>
<p>This function fills the event information into a structure. In Fortran, some fields of the structure are returned explicitly. This function works with existing PAPI preset and native event codes.</p>
<p><b>See also</b></p>
<p><b>PAPI_event_name_to_code</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

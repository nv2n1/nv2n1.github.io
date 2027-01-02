---
title: "rtcGetErrorString(3)"
name: "rtcgeterrorstring"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgeterrorstring/"
description: "rtcGetErrorString – Returns a string representation for a RTCError error code."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetErrorString - returns a string representation
  of a given RTCError
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
const char* rtcGetErrorString(RTCError code);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Returns a string representation for a RTCError error code. For example, for the RTCError RTC_ERROR_UNKNOWN this function will return the string “Unknown Error”. This is purely a convenience function for printing error information on the user side.</p>
<p>The returned strings should not be used for comparing different RTCError error codes or make other decisions based on the type of error that occurred. For such things only the RTCError enum values should be used.</p> <h3>EXIT STATUS</h3>
<p>Returns a string representation of a given RTCError error code.</p> <h3>SEE ALSO</h3>
<p>[rtcGetDeviceError]</p>

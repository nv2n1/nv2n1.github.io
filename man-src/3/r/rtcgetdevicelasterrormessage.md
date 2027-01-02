---
title: "rtcGetDeviceLastErrorMessage(3)"
name: "rtcgetdevicelasterrormessage"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetdevicelasterrormessage/"
description: "rtcGetDeviceLastErrorMessage – This function can be used to get a message corresponding to the last error code (returned by rtcGetDeviceError) which often provides details about the error that happened."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetDeviceLastErrorMessage - returns a message corresponding
  to the last error code
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
const char* rtcGetDeviceLastErrorMessage(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function can be used to get a message corresponding to the last error code (returned by rtcGetDeviceError) which often provides details about the error that happened. The message is the same as the message that will written to console when verbosity is &gt; 0 or which is passed as the str argument of the RTCErrorFunction (see [rtcSetDeviceErrorFunction]). However, when device construction fails this is the only way to get additional information about the error. In this case, rtcNewDevice returns NULL as device. To query the error message for such a failed device construction, pass NULL as device to the rtcGetDeviceLastErrorMessage function. For all other invocations of rtcGetDeviceLastErrorMessage, a proper device pointer must be specified.</p> <h3>EXIT STATUS</h3>
<p>Returns a message corresponding to the last error code.</p> <h3>SEE ALSO</h3>
<p>[rtcGetDeviceError], [rtcSetDeviceErrorFunction]</p>

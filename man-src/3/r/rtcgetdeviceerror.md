---
title: "rtcGetDeviceError(3)"
name: "rtcgetdeviceerror"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcgetdeviceerror/"
description: "rtcGetDeviceError – Each thread has its own error code per device."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcGetDeviceError - returns the error code of the device
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
RTCError rtcGetDeviceError(RTCDevice device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>Each thread has its own error code per device. If an error occurs when calling an API function, this error code is set to the occurred error if it stores no previous error. The rtcGetDeviceError function reads and returns the currently stored error and clears the error code. This assures that the returned error code is always the first error occurred since the last invocation of rtcGetDeviceError.</p>
<p>Possible error codes returned by rtcGetDeviceError are:</p>
<dl> 
<dt>•</dt> 
<dd>RTC_ERROR_NONE: No error occurred.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_UNKNOWN: An unknown error has occurred.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_INVALID_ARGUMENT: An invalid argument was specified.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_INVALID_OPERATION: The operation is not allowed for the specified object.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_OUT_OF_MEMORY: There is not enough memory left to complete the operation.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_UNSUPPORTED_CPU: The CPU is not supported as it does not support the lowest ISA Embree is compiled for.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_CANCELLED: The operation got canceled by a memory monitor callback or progress monitor callback function.</dd> 
<dt>•</dt> 
<dd>RTC_ERROR_LEVEL_ZERO_RAYTRACING_SUPPORT_MISSING: This error can occur when creating an Embree device with SYCL support using rtcNewSYCLDevice fails. This error probably means that the GPU driver is to old or not installed properly. Install a new GPU driver and on Linux make sure that the package intel-level-zero-gpu-raytracing is installed. For general driver installation information for Linux refer to <a href="https://dgpu-docs.intel.com">https://dgpu-docs.intel.com</a>.</dd>
</dl>
<p>When the device construction fails, rtcNewDevice returns NULL as device. To detect the error code of a such a failed device construction, pass NULL as device to the rtcGetDeviceError function. For all other invocations of rtcGetDeviceError, a proper device pointer must be specified.</p>
<p>The API function rtcGetDeviceLastErrorMessage can be used to get more details about the last RTCError a RTCDevice encountered.</p>
<p>For convenient reporting of a RTCError, the API function rtcGetErrorString can be used, which returns a string representation of a given RTCError.</p> <h3>EXIT STATUS</h3>
<p>Returns the error code for the device.</p> <h3>SEE ALSO</h3>
<p>[rtcSetDeviceErrorFunction], [rtcGetDeviceLastErrorMessage], [rtcGetErrorString]</p>

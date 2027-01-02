---
title: "rtcSYCLDeviceSelector(3)"
name: "rtcsycldeviceselector"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsycldeviceselector/"
description: "rtcSYCLDeviceSelector – This function checks if the passed SYCL device (sycl_device arguments) is supported by Embree or not."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSYCLDeviceSelector - SYCL device selector function to select
  devices supported by Embree
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
int rtcSYCLDeviceSelector(const sycl::device sycl_device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function checks if the passed SYCL device (sycl_device arguments) is supported by Embree or not. This function can be used directly to select some supported SYCL device by using it as SYCL device selector function. For instance, the following code sequence selects an Embree supported SYCL device and creates an Embree device from it:</p>
<dl> 
 
<dd> <pre>sycl::device sycl_device(rtcSYCLDeviceSelector);
sycl::queue sycl_queue(sycl_device);
sycl::context(sycl_device);
RTCDevice device = rtcNewSYCLDevice(sycl_context,nullptr);
    </pre> </dd>
</dl> <h3>EXIT STATUS</h3>
<p>The function returns -1 if the SYCL device is supported by Embree and 1 otherwise. On failure an error code is set that can get queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcIsSYCLDeviceSupported]</p>

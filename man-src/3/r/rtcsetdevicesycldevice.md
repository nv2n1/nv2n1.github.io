---
title: "rtcSetDeviceSYCLDevice(3)"
name: "rtcsetdevicesycldevice"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcsetdevicesycldevice/"
description: "rtcSetDeviceSYCLDevice – This function sets the SYCL device (sycl_device argument) to be used to allocate GPU memory when using the specified Embree device (device argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcSetDeviceSYCLDevice - sets the SYCL device to be used for memory allocations
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcSetDeviceSYCLDevice(RTCDevice device, const sycl::device sycl_device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function sets the SYCL device (sycl_device argument) to be used to allocate GPU memory when using the specified Embree device (device argument). This SYCL device must be one of the SYCL devices contained inside the SYCL context used to create the Embree device.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can get queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcNewSYCLDevice]</p>

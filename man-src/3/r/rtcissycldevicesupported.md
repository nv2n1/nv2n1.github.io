---
title: "rtcIsSYCLDeviceSupported(3)"
name: "rtcissycldevicesupported"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtcissycldevicesupported/"
description: "rtcIsSYCLDeviceSupported – This function can be used to check if some SYCL device (sycl_device argument) is supported by Embree."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcIsSYCLDeviceSupported - checks if some SYCL device is supported by Embree
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
bool rtcIsSYCLDeviceSupported(const sycl::device sycl_device);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>This function can be used to check if some SYCL device (sycl_device argument) is supported by Embree.</p> <h3>EXIT STATUS</h3>
<p>The function returns true if the SYCL device is supported by Embree and false otherwise. On failure an error code is set that can get queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcSYCLDeviceSelector]</p>

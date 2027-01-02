---
title: "rtcCommitBuffer(3)"
name: "rtccommitbuffer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtccommitbuffer/"
description: "rtcCommitBuffer – If the buffer was created using rtcNewBufferHostDevice the rtcCommitBuffer function commits changes of the host buffer data to the device."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcCommitBuffer - commits buffer content from host to device
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcCommitBuffer(RTCBuffer buffer);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>If the buffer was created using rtcNewBufferHostDevice the rtcCommitBuffer function commits changes of the host buffer data to the device. This call is not necessary if the buffer was created with a non SYCL Embree device.</p>
<p>The call to rtcCommitBuffer will internally use a temporary SYCL queue and wait for the memory copy to finish. The function rtcCommitBufferWithQueue can be used to asyncronously copy the data to the device.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcCommitBufferWithQueue] [rtcNewBufferHostDevice]</p>

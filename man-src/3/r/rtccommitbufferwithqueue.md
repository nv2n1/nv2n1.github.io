---
title: "rtcCommitBufferWithQueue(3)"
name: "rtccommitbufferwithqueue"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtccommitbufferwithqueue/"
description: "rtcCommitBufferWithQueue – If the buffer was created using rtcNewBufferHostDevice the rtcCommitBufferWithQueue function commits changes of the host buffer data to the device."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcCommitBufferWithQueue - commits buffer content from host to device using a given SYCL queue
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcCommitBufferWithQueue(RTCBuffer buffer,
    sycl::queue queue, sycl::event* event);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>If the buffer was created using rtcNewBufferHostDevice the rtcCommitBufferWithQueue function commits changes of the host buffer data to the device. If the buffer was created with a non SYCL Embree device or the SYCL device has host unified memory, this call has no effect.</p>
<p>The call to rtcCommitBufferWithQueue will use the given SYCL queue to copy the memory asynchronously. If the SYCL event argument event is a valid pointer, Embree will use this pointer to return a copy of the SYCL event associated to the memory copy. The parameter event is optional and will be ignored if it is a null pointer.</p>
<p>The user is responsible for synchronization using the SYCL queue or the optional SYCL event.</p>
<p>This function is only avaiable on Embree versions with enabled SYCL support.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcCommitBuffer] [rtcNewBufferHostDevice]</p>

---
title: "rtcCommitSceneWithQueue(3)"
name: "rtccommitscenewithqueue"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtccommitscenewithqueue/"
description: "rtcCommitSceneWithQueue – The rtcCommitSceneWithQueue function commits all changes for the specified scene (scene argument)."
---

<h3>NAME</h3>
<dl> 
 
<dd> <pre>rtcCommitSceneWithQueue - commits scene changes using a given
  SYCL queue for host-to-device memory transfers
    </pre> </dd>
</dl> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;embree4/rtcore.h&gt;
void rtcCommitScene(RTCScene scene,
  sycl::queue queue,
  sycl::event* event);
    </pre> </dd>
</dl> <h3>DESCRIPTION</h3>
<p>The rtcCommitSceneWithQueue function commits all changes for the specified scene (scene argument). This internally triggers building of a spatial acceleration structure for the scene using all available worker threads. Ray queries can be performed only after committing all scene changes.</p>
<p>The rtcCommitSceneWithQueue function differs from rtcCommitScene only in that the former uses a SYCL queue passed by the application for asynchronous host-to-device memory transfers and the latter uses an internal and temporary SYCL queue and is blocking, i.e. the function returns after all memory transfers are completed.</p>
<p>The application is responsible for synchronization when using rtcCommitSceneWithQueue by either calling wait() on the queue or use the optional event argument to receive a copy of the sycl::event associated with the last memcpy command that was submitted to the queue. The argument event can also be a null pointer in which case the argument will be ignored internally.</p>
<p>A SYCL kernel calling rtcTraversableIntersect or rtcTraversableOccluded using a RTCTraversable associated with the RTCScene scene has a dependency on the host-to-device memory transfers and therefore has to be synchronized properly.</p>
<p>This function is only available when SYCL support is enabled. In case the RTCDevice associated with the scene is not a SYCL device, rtcCommitSceneWithQueue will behave the same as rtcCommitScene.</p> <h3>EXIT STATUS</h3>
<p>On failure an error code is set that can be queried using rtcGetDeviceError.</p> <h3>SEE ALSO</h3>
<p>[rtcCommitScene]</p>

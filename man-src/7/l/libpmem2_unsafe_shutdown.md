---
title: "libpmem2_unsafe_shutdown(7)"
name: "libpmem2_unsafe_shutdown"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpmem2_unsafe_shutdown/"
description: "libpmem2_unsafe_shutdown – libpmem2 unsafe shutdown"
---

<p><b>libpmem2_unsafe_shutdown</b> - libpmem2 unsafe shutdown</p> <h2>DESCRIPTION</h2>
<p>In systems with the persistent memory support, <i>a power-fail</i> <i>protected domain</i> covers a set of resources from which the platform will flush data to <i>the persistent medium</i> in case of <i>a</i> <i>power-failure</i>. Data stored on <i>the persistent medium</i> is preserved across power cycles.</p>
<p>The hardware guarantees the feature to flush all data stored in <i>the</i> <i>power-fail protected domain</i> to <i>the persistent medium</i>. However, nothing is infallible, and Persistent Memory hardware can expose a monotonically increasing <i>unsafe shutdown counter</i> (<b>USC</b>) that is incremented every time a failure of the mechanism above is detected. This allows software to discover situations where a running application was interrupted by a power failure that led to an unsafe shutdown. Undiscovered unsafe shutdowns might cause silent data corruption.</p> <p>Note: <i>The unsafe shutdown</i> may corrupt data stored on a device, in a file, in a set of files, and a mapping spanning only a part of a file. For the sake of simplicity, all of the above cases will be called <i>file</i> below.</p> <h2>UNSAFE SHUTDOWN DETECTION</h2>
<p>Software can detect an unsafe shutdown by watching for the change between unsafe shutdown count value across application startups. Any changes can be indicative of unsafe shutdown occurrence.</p>
<p>Applications can implement a detection mechanism by storing the <b>USC</b> retrieved from <b>pmem2_source_device_usc</b>(3) in Persistent Memory. Then, on subsequent startups, the stored value must be compared with a newly retrieved one.</p>
<p>However, this detection method can result in false-positives. Moving the file to different Persistent Memory devices with possibly different <b>USC</b> values would lead to false unsafe shutdown detection.</p>
<p>Additionally, relying on <b>USC</b> value alone could result in the detection of unsafe shutdown events that occur when such a shutdown has no chance of impacting the data used by the application, e.g., when nothing is actively using the file.</p>
<p>Applications can avoid false-positives associated with moving the file by storing device identification, obtained through <b>pmem2_source_device_id</b>(3), alongside the <b>USC</b>. This enables the software to check if the underlying device has changed, and reinitialize the stored <b>USC</b> in such cases.</p>
<p>The second behavior, detection of possibly irrelevant unsafe shutdown events, if undesirable, can be prevented by storing a flag indicating whether the file is in use, alongside all the rest of the relevant information.</p>
<p>The application should use <b>pmem2_deep_flush</b>(3) when storing any data related to unsafe shutdown detection for higher reliability. This helps ensure that the detection mechanism is not reliant on the correct functioning of the same hardware features it is designed to safeguard.</p>
<p>General-purpose software should not assume the presence of <b>USC</b> on the platform, and should instead appropriately handle any <i>PMEM2_E_NOSUPP</i> it encounters. Doing otherwise might cause the software to be unnecessarily restrictive about the hardware it supports and would prevent, e.g., testing on emulated PMEM.</p> <h2>SEE ALSO</h2>
<p><b>pmem2_deep_flush</b>(3), <b>pmem2_persist_fn</b>(3), <b>pmem2_source_device_id</b>(3), <b>pmem2_source_device_usc</b>(3) and <b>&lt;https://pmem.io&gt;</b></p>

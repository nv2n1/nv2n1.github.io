---
title: "libzfcphbaapi(3)"
name: "libzfcphbaapi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libzfcphbaapi/"
description: "libzfcphbaapi – an implementation of FC-HBA"
---

<p>libzfcphbaapi – an implementation of FC-HBA</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hbaapi.h&gt;</code></pre><p>cc file.c -lHBAAPI</p><pre><code>When linking to the SNIA HBA API wrapper package (default)</code></pre><p>or</p><p>cc file.c -lzfcphbaapi</p> <h2>Introduction</h2>
<p>The <i>libzfcphbaapi</i> is part of an implementation of FC-HBA for the ZFCP device driver. The ZFCP device driver is a FCP device driver for Linux on System z. The whole implementation of FC-HBA for the ZFCP device driver is called ZFCP HBA API. It is implemented in libzfcphbaapi - a shared library which provides the API defined in FC-HBA.</p>

 <h2>Compatibility</h2>
<p>ZFCP HBA API Library supports the API functions listed in <i>SupportedHBAAPIs(3)</i> All other API functions of FC-HBA return the status HBA_STATUS_ERROR_NOT_SUPPORTED if possible and are listed in <i>UnSupportedHBAAPIs(3)</i></p>

 <h2>Restrictions and Peculiarities</h2>
<p>For ZFCP HBA API the following restrictions and pecularities apply:</p>
<p>- Only adapters, ports and units can be accessed that are configured in the ZFCP device dirver. This is due to internal restrictions of the ZFCP device driver and due to the fact that the adapter might be shared between several VM guests.</p>
<p>- If SCSI commands are send to a target port, the well known lun (WLUN) for the report luns command will be attached and detached. If the storage server does not support that WLUN, lun scanning will fail.</p>
<p>- The function HBA_GetFcpTargetMapping() does not return an OSDeviceName in struct HBA_FCPTargetMapping. This is conform to FC-HBA since this field is optional.</p>
<p>- Because the ZFCP device driver does not support Single Byte Command Code Sets Connections, the functions HBA_GetSBTargetMapping(), HBA_GetSBStatistics() and HBA_SBDskGetCapacity() are not supported by libzfcphbaapi.</p>

 <h2>Installation</h2>
<p>A source RPM and/or binary RPM &quot;lib-zfcp-hbaapi&quot; should be provided which will install the ZFCP HBA API Library called libzfcphbaapi.so. The corresponding header file hbaapi.h will be supplied by the SNIA HBA API library wrapper package when compiled as a vendor library. When not, an own version of the header file will be installed.</p>

 <h2>Environment Variables</h2>
<p>To log error situations in libzfcphbaapi two environment variables are used:</p>
<p>- LIB_ZFCP_HBAAPI_LOG_LEVEL - specifies log level</p>
<p>	- if not set or set to 0, logging is disabled (default)</p>
<p>	- if set to value &gt; 0, logging is enabled</p>
<p>- LIB_ZFCP_HBAAPI_LOG_FILE - specifies file where log output is written to</p>
<p>	- if not set, stderr is used</p>
<p>	- if set, specified file is used for log output</p> <h2>Reference</h2>
<p><b>FC-HBA:</b> ANSI INCITS 386-2004, The T11 Technical Committee. Information Technology - Fibre Channel HBA API</p>
 <h2>SEE ALSO</h2>
<p>SupportedHBAAPIs(3), UnSupportedHBAAPIs(3).</p>

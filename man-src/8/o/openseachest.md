---
title: "openSeaChest(8)"
name: "openseachest"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openseachest/"
description: "openSeaChest"
---

<p>openSeaChest</p> <h2>DESCRIPTION</h2>
<p>========================================================================================== <br/> openSeaChest - Seagate drive utilities <br/> Copyright (c) 2014-2019 Seagate Technology LLC and/or its Affiliates, All Rights Reserved <br/> ==========================================================================================</p>
<p>About openSeaChest Command Line Diagnostics <br/> ---------------------------------------</p>
<p>Seagate offers both graphical user interface (GUI) and command line interface (CLI) diagnostic tools for our storage devices. SeaTools for Windows and SeaTools Bootable for end users are the two most popular GUI tools. These tools support 15 languages.</p>
<p>openSeaChest diagnostics are command line utilities which are available for expert users. These command line tools assume the user is knowledgeable about running software from the operating system command prompt. CLI tools are in the English language only and use &quot;command line arguments&quot; to define the various tasks and specific devices. openSeaChest diagnostics are available for both Linux and Windows environments.</p>
<p>openSeaChest tools are available as stand alone 32 or 64-bit executables you can copy to your own system.</p>
<p>openSeaChest drive utilities support SATA, SAS, NVMe and USB interface devices.</p>
<p><b>openSeaChest_Basics</b> - Contains the most important tests and tools.</p>
<p>Other openSeaChest &quot;break out&quot; utilities are available and listed below which offer more in-depth functionality in specific areas. These are:</p>
<p><b>openSeaChest_Configure</b> - Tools to control various settings on the drives are brought together into this one tool. Typical commands, for example, include Write Cache and Read Lookahead Cache enable or disable.</p>
<p><b>openSeaChest_Erase</b> - The focus is on data erasure. There are many different choices for erasing data from simple boot track erase to full cryptographic erasure (when supported). Be sure to back up important data before using this tool. Seagate is not responsible for lost user data. This tool only works on Seagate drives.</p>
<p><b>openSeaChest_Firmware</b> - Seagate products are run by firmware. Having the latest firmware can improve performance and or reliability of your product. Seagate recommends applying new firmware to enhance the performance and or reliability of your drive. Most products may see one or two firmware updates within the early life of the product.</p>
<p><b>openSeaChest_Format</b> - Storage products which utilize the SAS, SCSI or Fibre Channel interfaces are able to perform a full low-level media format in the field. The SCSI Format Unit command offers many specialty options to accommodate a variety of conditions and to fine tune the procedure. This complex command deserves its own &quot;break out&quot; utility.</p>
<p><b>openSeaChest_GenericTests</b> - Read Tests are the original disk drive diagnostic which is to just read every sector on the drive, sequentially. This tool offers several common read tests which can be defined by either time or range. In addition, the Long Generic test has the ability to repair problem sectors, possibly eliminating an unnecessary drive return.</p>
<p><b>openSeaChest_Info</b> - Historical generic activity logs (like total bytes written and power on hours) and performance logs (like temperature) are available for analytical review. Identification and inquiry data stored on the drive is also provided. A view of SMART and device statistics is available when supported by the drive.</p>
<p><b>openSeaChest_Logs</b> - Four common options: Identification, Change Sector Size, Firmware Download, and Short Drive Self Test (DST).</p>
<p><b>openSeaChest_PowerControl</b> - Seagate disk drives offer a multitude of options to manage power. This tool manipulates the various power modes.</p>
<p><b>openSeaChest_SMART</b> - This tool provides a closer look at the collected SMART attributes data. SMART stands for Self-Monitoring, Analysis and Reporting Technology. Short Drive Self Test is included as one of the standard SMART commands. In addition, the DST &amp; Clean test has the ability to repair problem sectors, possibly eliminating an unnecessary drive return.</p>
<p><b>NOTE:</b> Each of the above openSeaChest Utilities has an individual man page available. <br/> For example: man openSeaChest_Basics or man openSeaChest_Firmware</p>
 <h2>REPORTING BUGS</h2>
<p>Please report bugs/suggestions to seaboard at seagate dot com. Include the output of <b>---version</b> information in the email. See the user guide section 'General Usage Hints' for information about saving output to a log file.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2019 Seagate Technology LLC and/or its Affiliates, All Rights Reserved <br/> BINARIES and SOURCE CODE files of the openSeaChest open source project have been made available to you under the Mozilla Public License 2.0 (MPL). Mozilla is the custodian of the Mozilla Public License (&quot;MPL&quot;), an open source/free software license. <br/> https://www.mozilla.org/en-US/MPL/ <br/> You can run the command option <b>---license</b> to display the agreement and acknowledgements of various open source tools and projects used with openSeaChest Utilities.</p>
<p>This software uses open source packages obtained with permission from the relevant parties. For a complete list of open source components, sources and licenses, please see our Linux USB Boot Maker Utility FAQ for additional information.</p>
<p>openSeaChest Utilities use libraries from the opensea source code projects. These projects are maintained at http://github.com/seagate. The libraries in use are opensea-common, opensea-transport and opensea-operations. These libraries are available under the Mozilla Public License 2.0.</p>
 <h2>WEB SITE</h2>
<p>There are web pages discussing this software at <br/> https://github.com/Seagate/openSeaChest</p> <h2>SEE ALSO</h2>
<p><b>openSeaChest_Basics, openSeaChest_Configure, openSeaChest_Erase, openSeaChest_Firmware, openSeaChest_Format, openSeaChest_GenericTests, openSeaChest_Info, openSeaChest_Logs, openSeaChest_PowerControl, openSeaChest_SMART</b></p>

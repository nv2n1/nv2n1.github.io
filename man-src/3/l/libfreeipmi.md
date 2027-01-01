---

title: "libfreeipmi(3)"
name: "libfreeipmi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libfreeipmi/"
description: "libfreeipmi – FreeIPMI library"
---

<p>libfreeipmi – FreeIPMI library</p> <h2>Introduction</h2>
<p>Libfreeipmi is the primary library that most of the FreeIPMI tools are based upon. The following describe the sub-sections of the library.</p>
<dl> 
<dt><b>api</b></dt> 
<dd>The highest level API provided by libfreeipmi. It abstracts away the details of inband and outofband protocols from the user. It also provides useful error codes for the user to easily interpret IPMI problems. 'api' is used by most FreeIPMI tools and libraries, such as <b><a href="/docs/linux/man/8-bmc-info/">bmc-info</a>(8),</b> <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8),</b> and <b><a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3).</b></dd> 
<dt><b>cmds</b></dt> 
<dd>Provides fiid templates and 'fill' functions for IPMI commands. Also provides macros defining common parameters for IPMI commands. The cmds are used by most other portions of libfreeipmi including the 'api' sub-section and tools such as <b><a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8)</b> and <b><a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8).</b></dd> 
<dt><b>debug</b></dt> 
<dd>Provides various packet/record dumping utility functions. Utilized by the 'api' subsection and by tools such as <b><a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8)</b> and <b><a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8).</b></dd> 
<dt><b>driver</b></dt> 
<dd>Provides APIs for in-band IPMI communication. Currently supported drivers are KCS, SSIF, OpenIPMI, and SUNBMC. The 'driver' subsction is used by tools such as <b><a href="/docs/linux/man/8-bmc-watchdog/">bmc-watchdog</a>(8)</b> and the 'api' sub-section.</dd> 
<dt><b>fiid</b></dt> 
<dd>The &quot;FreeIPMI Interface Definition&quot; provides an API used for the construction/deconstruction of packets in libfreeipmi. The API works around fiid-templates, which are then used to create fiid-objects. Fiid-templates are used to describe packets through a string-name to bit-field mapping. The API allows users to read/write fields in an object using the string to bit-field mapping. Marshalling, packing, endian, and various other network issues are handled within 'fiid'. Fiid objects are used throughout libfreeipmi, including the 'api' sub-section, 'cmds' sub-sections, and various tools.</dd> 
<dt><b>fru-parse</b></dt> 
<dd>Provides an API for parsing Field Replaceable Unit (FRU) records. Utilized by tools such as <a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8).</dd> 
<dt><b>interface</b></dt> 
<dd>Provides 'assemble' and 'disassemble' functions for building packets for individual in-band or out-of-band protocols. Also provides all necessary fiid templates, 'fill' functions, and other utility functions necessary to communicate on an IPMI interface. Utilized by the 'api' sub-section and tools such as <b><a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8) and</b> <b><a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8).</b></dd> 
<dt><b>interpret</b></dt> 
<dd>Provides an API for interpreting sensor events by mapping them into Nominal, Warning, or Critical states. Utilized by FreeIPMI tools and libraries such as <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8)</b> and <b><a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3).</b></dd> 
<dt><b>locate</b></dt> 
<dd>Provides an API to probe several standards to find default values for in-band IPMI communication. Utilized by the 'api' sub-section and the <b><a href="/docs/linux/man/8-ipmi-locate/">ipmi-locate</a>(8)</b> tool.</dd> 
<dt><b>record-format</b></dt> 
<dd>Provides macros, fiid-templates, and information on records used in IPMI. Utilized by the 'sdr-cache' subsection and tools like <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8).</b></dd> 
<dt><b>sdr-cache</b></dt> 
<dd>Provides an API for creating, caching, reading, and parsing a sensor data repository (SDR). Utilized by tools such as <b><a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8)</b> and <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8).</b></dd> 
<dt><b>sdr-parse</b></dt> 
<dd>Provides an API for parsing SDR records. Utilized by tools such as <b><a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8)</b> and <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8)</b></dd> 
<dt><b>sel-parse</b></dt> 
<dd>Provides an API for reading and parsing System Event Log (SEL) entries. Utilized by tools such as <b><a href="/docs/linux/man/8-ipmi-sel/">ipmi-sel</a>(8).</b></dd> 
<dt><b>sensor-read</b></dt> 
<dd>Provides an API for reading a sensor. Utilized by tools such as <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8).</b></dd> 
<dt><b>spec</b></dt> 
<dd>Provides macros and arrays for various other definitions and tables in IPMI. Utilized by tools such as <b><a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8).</b></dd> 
<dt><b>util</b></dt> 
<dd>Provides various utility functions for the calculation of keys, sensor readings, etc. Utilized by most of the rest of FreeIPMI.</dd>
</dl> <h2>FILES</h2>
<p>/usr/include/freeipmi.h</p>
<p>/usr/include/freeipmi/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2015 FreeIPMI Core Team.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libipmiconsole/">libipmiconsole</a>(3), <a href="/docs/linux/man/3-libipmidetect/">libipmidetect</a>(3), <a href="/docs/linux/man/3-libipmimonitoring/">libipmimonitoring</a>(3), <a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7), <a href="/docs/linux/man/8-bmc-info/">bmc-info</a>(8), <a href="/docs/linux/man/8-bmc-watchdog/">bmc-watchdog</a>(8), <a href="/docs/linux/man/8-ipmi-chassis/">ipmi-chassis</a>(8), ipmi-config(8), <a href="/docs/linux/man/8-ipmi-fru/">ipmi-fru</a>(8), <a href="/docs/linux/man/8-ipmi-locate/">ipmi-locate</a>(8), <a href="/docs/linux/man/8-ipmi-oem/">ipmi-oem</a>(8), <a href="/docs/linux/man/8-ipmi-raw/">ipmi-raw</a>(8), <a href="/docs/linux/man/8-ipmi-sel/">ipmi-sel</a>(8), <a href="/docs/linux/man/8-ipmi-sensors/">ipmi-sensors</a>(8), <a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8), <a href="/docs/linux/man/8-ipmidetect/">ipmidetect</a>(8), <a href="/docs/linux/man/8-ipmiping/">ipmiping</a>(8), <a href="/docs/linux/man/8-ipmipower/">ipmipower</a>(8), <a href="/docs/linux/man/8-rmcpping/">rmcpping</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>

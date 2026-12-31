---

title: "papi_native_avail(1)"
name: "papi_native_avail"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_native_avail/"
description: "papi_native_avail – provides detailed information for PAPI native events."
---

<p>papi_native_avail – papi_native_avail utility.</p>
<p>file papi_native_avail.c</p> <h2>NAME</h2>
<p>papi_native_avail - provides detailed information for PAPI native events.</p>  <h2>Description</h2>
<p>papi_native_avail is a PAPI utility program that reports information about the native events available on the current platform. A native event is an event specific to a specific hardware platform. On many platforms, a specific native event may have a number of optional settings. In such cases, the native event and the valid settings are presented, rather than every possible combination of those settings. For each native event, a name, a description, and specific bit patterns are provided.</p> <h2>Options</h2>
<ul> <li>--help, -h print this help message</li> <li>--check, -c attempts to add each event</li> <li>-sde FILE lists SDEs that are registered by the library or executable in FILE</li> <li>-e EVENTNAME display detailed information about named native event</li> <li>-i EVENTSTR include only event names that contain EVENTSTR</li> <li>-x EVENTSTR exclude any event names that contain EVENTSTR</li> <li>--noqual suppress display of event qualifiers (mask and flag) information  </li>
</ul>
<p>Processor-specific options</p>
<ul> <li>--darr display events supporting Data Address Range Restriction</li> <li>--dear display Data Event Address Register events only</li> <li>--iarr display events supporting Instruction Address Range Restriction</li> <li>--iear display Instruction Event Address Register events only</li> <li>--opcm display events supporting OpCode Matching</li> <li>--nogroups suppress display of Event grouping information</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>

---
title: "KTrackData(3)"
name: "ktrackdata"
section: "3"
letter: "k"
url: "/docs/linux/man/3-ktrackdata/"
description: "KTrackData – Data structure for tracking events in LIBKYSDK-DIAGNOSETEST"
---

<p>KTrackData – Data structure for tracking events in LIBKYSDK-DIAGNOSETEST</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;appropriate_header.h&gt;</code></pre><h3>Data Fields</h3><p>char * eventCode KEventType eventType KEventSourceType eventSourceType long timeStamp char * pageName char * pageUrl char * pagePath int duration char * appName char * appVersion char * searchWord char * entrancePageFlag char * exitPageFlag char * newUserFlag KCustomProperty * customProperty KGlobalProperty * globalProperty int customPropertyLength</p><h2>DESCRIPTION</h2>
<p>The KTrackData structure represents tracking event data in the LIBKYSDK-DIAGNOSETEST library. It contains various fields for event tracking, page information, application details, and custom properties.</p> <h2>FIELD DOCUMENTATION</h2> <h3>char* eventCode</h3>
<p>Unique identifier for the tracking event</p> <h3>KEventType eventType</h3>
<p>Type of the tracking event</p> <h3>KEventSourceType eventSourceType</h3>
<p>Source type of the event</p> <h3>long timeStamp</h3>
<p>Timestamp when the event occurred</p> <h3>char* pageName</h3>
<p>Name of the page where the event occurred</p> <h3>char* pageUrl</h3>
<p>URL of the page where the event occurred</p> <h3>char* pagePath</h3>
<p>Path of the page where the event occurred</p> <h3>int duration</h3>
<p>Duration associated with the event</p> <h3>char* appName</h3>
<p>Name of the application</p> <h3>char* appVersion</h3>
<p>Version of the application</p> <h3>char* searchWord</h3>
<p>Search word if applicable</p> <h3>char* entrancePageFlag</h3>
<p>Flag indicating if this is an entrance page</p> <h3>char* exitPageFlag</h3>
<p>Flag indicating if this is an exit page</p> <h3>char* newUserFlag</h3>
<p>Flag indicating if this is a new user</p> <h3>KCustomProperty* customProperty</h3>
<p>Array of custom properties for the event</p> <h3>KGlobalProperty* globalProperty</h3>
<p>Global properties for the event</p> <h3>int customPropertyLength</h3>
<p>Length of the custom properties array</p> <h2>SEE ALSO</h2>
<p><b>KCustomProperty</b>(3), <b>KGlobalProperty</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-DIAGNOSETEST from the source code.</p>

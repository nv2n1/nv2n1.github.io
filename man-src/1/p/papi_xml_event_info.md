---

title: "papi_xml_event_info(1)"
name: "papi_xml_event_info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_xml_event_info/"
description: "papi_xml_event_info – provides detailed information for PAPI events in XML format"
---

<p>papi_xml_event_info – papi_xml_event_info utility.</p>
<p>file papi_xml_event_info.c</p> <h2>NAME</h2>
<p>papi_xml_event_info - provides detailed information for PAPI events in XML format</p>  <h2>Description</h2>
<p>papi_native_avail is a PAPI utility program that reports information about the events available on the current platform in an XML format.</p>
<p>It will attempt to create an EventSet with each event in it, which can be slow.</p> <h2>Options</h2>
<ul> <li>-h print help message</li> <li>-p print only preset events</li> <li>-n print only native events</li> <li>-c COMPONENT print only events from component number COMPONENT event1, event2, ... Print only events that can be created in the same event set with the events event1, event2, etc.</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>

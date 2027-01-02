---
title: "SReview::Schedule::Wafer(3)"
name: "sreview-schedule-wafer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sreview-schedule-wafer/"
description: "SReview::Schedule::Wafer – sreview-import schedule parser for the Pentabarf XML format as created by the Wafer conference management system."
---

<p>SReview::Schedule::Wafer – sreview-import schedule parser for the Pentabarf XML format as created by the Wafer conference management system.</p> <h2>DESCRIPTION</h2>
<p>The Wafer conference management system has the ability to create an XML version of its schedule that is compatible with the Pentabarf XML format. However, it is mildly different in the way it creates it, most significantly in the way it creates unique IDs. As such, importing such a schedule with the SReview::Schedule::Penta parser will fail to create a stable schedule in SReview.</p>
<p>This parser uses the SReview::Schedule::Penta parser with the minimal required changes to make it work with the Wafer schedule parser.</p> <h2>OPTIONS</h2>
<p>&quot;SReview::Schedule::Wafer&quot; only supports one option:</p> <h3>url</h3>
<p>The URL where the schedule can be found.</p> <h2>SEE ALSO</h2>
<p>SReview::Schedule::Multi, SReview::Schedule::Penta</p>

---
title: "Dpkg::Control::Tests::Entry(3)"
name: "dpkg-control-tests-entry"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-tests-entry/"
description: "Dpkg::Control::Tests::Entry – represents a test suite entry"
---

<p>Dpkg::Control::Tests::Entry – represents a test suite entry</p> <h2>DESCRIPTION</h2>
<p>This class represents a test suite entry.</p> <h2>METHODS</h2>
<p>All the methods of Dpkg::Control are available. Those listed below are either new or overridden with a different behavior.</p>
<dl> 
<dt>$entry = Dpkg::Control::Tests::Entry-&gt;new(%opts)</dt> 
<dd>Creates a new object. It does not represent a real control test entry until one has been successfully parsed or built from scratch. <p>The options are passed through to the Dpkg::Control-&gt;<b>new()</b> constructor.</p> </dd> 
<dt>$entry-&gt;parse($fh, $desc)</dt> 
<dd>Parse a control test entry from a filehandle. When called multiple times, the parsed fields are accumulated. <p>Returns true if parsing was a success.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.18.8)</h3>
<p>Mark the module as public.</p>

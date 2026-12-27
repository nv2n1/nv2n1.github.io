---
title: "Dpkg::Control::Tests(3)"
name: "dpkg-control-tests"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-control-tests/"
description: "Dpkg::Control::Tests – parse files like debian/tests/control"
---

<p>Dpkg::Control::Tests – parse files like debian/tests/control</p> <h2>DESCRIPTION</h2>
<p>It provides a class to access data of files that follow the same syntax as <i>debian/tests/control</i>.</p> <h2>METHODS</h2>
<p>All the methods of Dpkg::Index are available. Those listed below are either new or overridden with a different behavior.</p>
<dl> 
<dt>$c = Dpkg::Control::Tests-&gt;new(%opts)</dt> 
<dd>Create a new Dpkg::Control::Tests object, which inherits from Dpkg::Index. <p>The options are passed through to the Dpkg::Index-&gt;<b>new()</b> constructor.</p> </dd> 
<dt>$item = $tests-&gt;<b>new_item()</b></dt> 
<dd>Creates a new item.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.18.8)</h3>
<p>Mark the module as public.</p>

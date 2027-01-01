---
title: "ASDatabase(7)"
name: "asdatabase"
section: "7"
letter: "a"
url: "/docs/linux/man/7-asdatabase/"
description: "ASDatabase – defines how windows should be treated by AfterStep depending on its name"
---

<p><b>ASDatabase</b> - defines how windows should be treated by AfterStep depending on its name</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Style <i>&quot;WM_NAME&quot; option[s]</i> </dt> 
<dd> <p>The <i>&quot;WM_NAME&quot;</i> can be the window's name, class or resource string. It can also contain wildcards such as &quot;*&quot; or &quot;?&quot;, which are matched in the usual UNIX filename manner. Using the standard X11 <i><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</i> command at a command prompt or the <i>Window Properties</i> menu item entry under <i>Desktop</i> menu entry will return this (and other) property.</p> <p>The <i>option[s]</i> is a comma separated list containing all or some of the keywords found in the Style definition .</p> <p>If conflicting style options are specified, the last one will be used.</p>  <p>This file contains window properties for application windows which controls their &quot;behavior&quot; within <b>afterstep</b> .</p>    </dd>
</dl>

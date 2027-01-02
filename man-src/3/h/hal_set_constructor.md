---
title: "hal_set_constructor(3)"
name: "hal_set_constructor"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hal_set_constructor/"
description: "hal_set_constructor – sets the constructor function for this component"
---

<p>hal_set_constructor – sets the constructor function for this component</p>
 <h2>SYNTAX</h2>
<p>typedef int (*hal_constructor_t)(const char *prefix, const char *arg); int hal_set_constructor(int <i>comp_id</i>, hal_constructor_t <i>constructor</i>)</p>
 <h2>ARGUMENTS</h2>
<p><i>comp_id</i> A HAL component identifier returned by an earlier call to <b>hal_init</b>.</p>

<p><i>prefix</i> The prefix to be given to the pins, parameters, and functions in the new instance</p>

<p><i>arg</i> An argument that may be used by the component to customize this instance.</p>
 <h2>DESCRIPTION</h2>
<p>As an experimental feature in HAL 2.1, components may be <i>constructable</i>. Such a component may create pins and parameters not only at the time the module is loaded, but it may create additional pins and parameters, and functions on demand.</p>
 <h2>RETURN VALUE</h2>
<p>Returns a HAL status code.</p>
 <h2>SEE ALSO</h2>
<p><b>halcmd(1)</b></p>

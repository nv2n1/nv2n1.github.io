---
title: "labgrid-pytest(7)"
name: "labgrid-pytest"
section: "7"
letter: "l"
url: "/docs/linux/man/7-labgrid-pytest/"
description: "labgrid-pytest – labgrid integration for pytest"
---

<p>labgrid-pytest – labgrid integration for pytest</p> <h2>LABGRID-PYTEST LABGRID INTEGRATION FOR PYTEST</h2> <h3>SYNOPSIS</h3>
<p><b>pytest --lg-env</b> <b>*.yaml</b></p> <h3>DESCRIPTION</h3>
<p>Labgrid ships a pytest plugin to integrate with the pytest infrastructure. It is activated if the <b>--lg-env</b> parameter is supplied to the pytest command.</p>
<p>The labgrid plugin parses the supplied configuration yaml file as described in <b>labgrid-device-config</b>(5) and allows the usage of the target and environment fixtures. The complete documentation is available at <i>https://labgrid.readthedocs.io/en/latest/usage.html#pytest-plugin</i>.</p> <h3>EXAMPLES</h3>
<p>Start tests with <b>myconfig.yaml</b> and directory <b>tests</b>:</p> 
<pre>$ pytest --lg-env myconfig.yaml tests
</pre>
<h3>SEE ALSO</h3>
<p><b>labgrid-device-config</b>(5)</p> <h2>AUTHOR</h2>
<p>Jan Luebbe, Rouven Czerwinski</p> <h2>COPYRIGHT</h2>
<p>2016-2025 Pengutronix, Jan Luebbe and Rouven Czerwinski</p>

---
title: "podman-quadlet-list(1)"
name: "podman-quadlet-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-quadlet-list/"
description: "podman-quadlet-list – List installed quadlets"
---

<p>podman-quadlet-list – List installed quadlets</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman quadlet list [options]</code></pre><h2>DESCRIPTION</h2>
<p>List all Quadlets configured for the current user.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter output based on conditions give.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>Filter by quadlet name.</td> </tr>
</table>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Pretty-print output to JSON or using a Go template (default &quot;{{range .}}{{.Name}}\t{{.UnitName}}\t{{.Path}}\t{{.Status}}\n{{end -}}&quot;)</p>

<p>Print results with a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.App</td> <td>Name of application if Quadlet is part of an app</td> </tr> <tr> <td>.Name</td> <td>Name of the Quadlet file</td> </tr> <tr> <td>.Path</td> <td>Quadlet file path on disk</td> </tr> <tr> <td>.Status</td> <td>Quadlet status corresponding to systemd unit</td> </tr> <tr> <td>.UnitName</td> <td>Systemd unit name corresponding to quadlet</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>Simple list command</p>

<pre>$ podman quadlet list
NAME                            UNIT NAME                     PATH ON DISK                                                          STATUS      APPLICATION
test-service-quadlet.container  test-service-quadlet.service  /home/user/.config/containers/systemd/test-service-quadlet.container  Not loaded
sample-quadlet.container        sample-quadlet.service        /home/user/.config/containers/systemd/sample-quadlet.container        Not loaded
</pre>

<p>Filter list by name.</p>

<pre>$ podman quadlet list --filter 'name=test*'
NAME                            UNIT NAME                     PATH ON DISK                                                          STATUS      APPLICATION
test-service-quadlet.container  test-service-quadlet.service  /home/user/.config/containers/systemd/test-service-quadlet.container  Not loaded
</pre>

<p>Format list output for a specific field.</p>

<pre>$ podman quadlet list --format '{{ .UnitName }}'
UNIT NAME
test-service-quadlet.service
sample-quadlet.service
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-quadlet(1)</b>, <b>podman-systemd.unit(5)</b></p>

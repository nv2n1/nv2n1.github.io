---
title: "podman-healthcheck-run(1)"
name: "podman-healthcheck-run"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-healthcheck-run/"
description: "podman-healthcheck-run – Run a container healthcheck"
---

<p>podman-healthcheck-run – Run a container healthcheck</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman healthcheck run container</code></pre><h2>DESCRIPTION</h2>
<p>Runs the healthcheck command defined in a running container manually. The resulting error codes are defined as follows:</p>
<ul> <li>0 = healthcheck command succeeded</li> <li>1 = healthcheck command failed</li> <li>125 = an error has occurred  </li>
</ul>
<p>Possible errors that can occur during the healthcheck are: * unable to find the container * container has no defined healthcheck * container is not running</p>
 <h2>OPTIONS</h2> <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Run healthchecks in specified container:</p>

<pre>$ podman healthcheck run mywebapp
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-healthcheck(1)</b></p>
 <h2>HISTORY</h2>
<p>Feb 2019, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

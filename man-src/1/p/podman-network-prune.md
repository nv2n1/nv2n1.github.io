---
title: "podman-network-prune(1)"
name: "podman-network-prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-prune/"
description: "podman-network-prune – Remove all unused networks"
---

<p>podman-network-prune – Remove all unused networks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network prune [options]</code></pre><h2>DESCRIPTION</h2>
<p>Remove all unused networks. An unused network is defined by a network which has no containers connected or configured to connect to it. It does not remove the so-called default network which goes by the name of <i>podman</i>.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>label</td> <td>Only remove networks, with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>until</td> <td>Only remove networks created before given timestamp.</td> </tr>
</table>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which removes networks with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which removes networks without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine’s time.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Do not prompt for confirmation</p>
 <h2>EXAMPLE</h2>
<p>Prune networks:</p>

<pre>podman network prune
</pre>

<p>Prune all networks created not created in the last two hours:</p>

<pre>podman network prune --filter until=2h
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-rm(1)</b></p>
 <h2>HISTORY</h2>
<p>February 2021, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

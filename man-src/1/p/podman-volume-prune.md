---
title: "podman-volume-prune(1)"
name: "podman-volume-prune"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-volume-prune/"
description: "podman-volume-prune – Remove all unused volumes"
---

<p>podman-volume-prune – Remove all unused volumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman volume prune [options]</code></pre><h2>DESCRIPTION</h2>
<p>Removes unused volumes. By default all unused volumes are removed, the <b>--filter</b> flag can be used to filter specific volumes. Users are prompted to confirm the removal of all the unused volumes. To bypass the confirmation, use the <b>--force</b> flag.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>dangling</td> <td>[Bool] Only remove volumes not referenced by any containers</td> </tr> <tr> <td>driver</td> <td>[String] Only remove volumes with the given driver</td> </tr> <tr> <td>label</td> <td>[String] Only remove volumes, with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>name</td> <td>[String] Only remove volume with the given name</td> </tr> <tr> <td>opt</td> <td>[String] Only remove volumes created with the given options</td> </tr> <tr> <td>scope</td> <td>[String] Only remove volumes with the given scope</td> </tr> <tr> <td>until</td> <td>[DateTime] Only remove volumes created before given timestamp.</td> </tr> <tr> <td>after/since</td> <td>[Volume] Filter by volumes created after the given VOLUME (name or tag)</td> </tr>
</table>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which removes volumes with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which removes volumes without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine’s time.</p>
 <h3><b>--force</b>, <b>-f</b></h3>
<p>Do not prompt for confirmation.</p>
 <h3><b>--help</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Prune all unused volumes.</p>

<pre>$ podman volume prune
</pre>

<p>Prune all volumes. Note: this command will also remove all containers that are using a volume.</p>

<pre>$ podman volume prune --force
</pre>

<p>Prune all volumes that contain the specified label.</p>

<pre>$ podman volume prune --filter label=mylabel=mylabelvalue
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-volume(1)</b></p>
 <h2>HISTORY</h2>
<p>November 2018, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>

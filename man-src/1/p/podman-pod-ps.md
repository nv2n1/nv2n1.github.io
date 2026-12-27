---
title: "podman-pod-ps(1)"
name: "podman-pod-ps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-pod-ps/"
description: "podman-pod-ps – Print out information about pods"
---

<p>podman-pod-ps – Print out information about pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman pod ps [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman pod ps</b> lists the pods on the system. By default it lists:</p>
<ul> <li>pod ID</li> <li>pod name</li> <li>the time the pod was created</li> <li>number of containers attached to pod</li> <li>container ID of the pod infra container</li> <li>status of pod as defined by the following table  <table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Status</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>Created</td> <td>No containers running nor stopped</td> </tr> <tr> <td>Running</td> <td>at least one container is running</td> </tr> <tr> <td>Stopped</td> <td>At least one container stopped and none running</td> </tr> <tr> <td>Exited</td> <td>All containers stopped in pod</td> </tr> <tr> <td>Dead</td> <td>Error retrieving state</td> </tr> </table>  </li>
</ul> <h2>OPTIONS</h2> <h3><b>--ctr-ids</b></h3>
<p>Display the container IDs</p>
 <h3><b>--ctr-names</b></h3>
<p>Display the container names</p>
 <h3><b>--ctr-status</b></h3>
<p>Display the container statuses</p>
 <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Filter</b></td> <td><b>Description</b></td> </tr> <tr> <td>ctr-ids</td> <td>Filter by container ID within the pod. (CID prefix match by default; accepts regex)</td> </tr> <tr> <td>ctr-names</td> <td>Filter by container name within the pod.</td> </tr> <tr> <td>ctr-number</td> <td>Filter by number of containers in the pod.</td> </tr> <tr> <td>ctr-status</td> <td>Filter by container status within the pod.</td> </tr> <tr> <td>id</td> <td>Filter by pod ID. (Prefix match by default; accepts regex)</td> </tr> <tr> <td>label</td> <td>Filter by container with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>name</td> <td>Filter by pod name.</td> </tr> <tr> <td>network</td> <td>Filter by network name or full ID of network.</td> </tr> <tr> <td>status</td> <td>Filter by pod status.</td> </tr> <tr> <td>until</td> <td>Filter by pods created before given timestamp.</td> </tr>
</table>

<p>The <b>ctr-ids</b>, <b>ctr-names</b>, <b>id</b>, <b>name</b> filters accept <b>regex</b> format.</p>

<p>The <b>ctr-status</b> filter accepts values: <b>created</b>, <b>running</b>, <b>paused</b>, <b>stopped</b>, <b>exited</b>, <b>unknown</b>.</p>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which removes containers with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which removes containers without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine's time.</p>

<p>The <b>status</b> filter accepts values: <b>stopped</b>, <b>running</b>, <b>paused</b>, <b>exited</b>, <b>dead</b>, <b>created</b>, <b>degraded</b>.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Pretty-print containers to JSON or using a Go template</p>

<p>Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Cgroup</td> <td>Cgroup path of pod</td> </tr> <tr> <td>.ContainerIds</td> <td>Comma-separated list of container IDs in the pod</td> </tr> <tr> <td>.ContainerNames</td> <td>Comma-separated list of container names in the pod</td> </tr> <tr> <td>.ContainerStatuses</td> <td>Comma-separated list of container statuses</td> </tr> <tr> <td>.Created</td> <td>Creation time of pod</td> </tr> <tr> <td>.ID</td> <td>Container ID</td> </tr> <tr> <td>.InfraID</td> <td>Pod infra container ID</td> </tr> <tr> <td>.Label <i>string</i></td> <td>Specified label of the pod</td> </tr> <tr> <td>.Labels ...</td> <td>All the labels assigned to the pod</td> </tr> <tr> <td>.Name</td> <td>Name of pod</td> </tr> <tr> <td>.Networks</td> <td>Show all networks connected to the infra container</td> </tr> <tr> <td>.NumberOfContainers</td> <td>Show the number of containers attached to pod</td> </tr> <tr> <td>.Restarts</td> <td>Show the total number of container restarts in a pod</td> </tr> <tr> <td>.Status</td> <td>Status of pod</td> </tr>
</table>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--latest</b>, <b>-l</b></h3>
<p>Show the latest pod created (all states) (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--namespace</b>, <b>--ns</b></h3>
<p>Display namespace information of the pod</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>false</i>).</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Print the numeric IDs of the pods only</p>
 <h3><b>--sort</b></h3>
<p>Sort by created, ID, name, status, or number of containers</p>

<p>Default: created</p>
 <h2>EXAMPLES</h2>
<p>List all running pods.</p>

<pre>$ podman pod ps
POD ID         NAME              STATUS    CREATED          INFRA ID       # OF CONTAINERS
00dfd6fa02c0   jolly_goldstine   Running   31 hours ago     ba465ab0a3a4   1
f4df8692e116   nifty_torvalds    Created   10 minutes ago   331693bff40a   2
</pre>

<p>List all running pods along with container names within the pods.</p>

<pre>$ podman pod ps --ctr-names
POD ID         NAME              STATUS    CREATED          INFRA ID       NAMES
00dfd6fa02c0   jolly_goldstine   Running   31 hours ago     ba465ab0a3a4   loving_archimedes
f4df8692e116   nifty_torvalds    Created   10 minutes ago   331693bff40a   thirsty_hawking,wizardly_golick
</pre>

<p>List all running pods along with status, names and ids.</p>

<pre>$ podman pod ps --ctr-status --ctr-names --ctr-ids
POD ID         NAME              STATUS    CREATED          INFRA ID       IDS                         NAMES                             STATUS
00dfd6fa02c0   jolly_goldstine   Running   31 hours ago     ba465ab0a3a4   ba465ab0a3a4                loving_archimedes                 running
f4df8692e116   nifty_torvalds    Created   10 minutes ago   331693bff40a   331693bff40a,8e428daeb89e   thirsty_hawking,wizardly_golick   configured,configured
</pre>

<p>List all running pods and print ID, Container Names, and cgroups.</p>

<pre>$ podman pod ps --format &quot;{{.ID}}  {{.ContainerNames}}  {{.Cgroup}}&quot;
00dfd6fa02c0   loving_archimedes   /libpod_parent
f4df8692e116   thirsty_hawking,wizardly_golick   /libpod_parent
</pre>

<p>List all running pods with two containers sorted by pod ID.</p>

<pre>$ podman pod ps --sort id --filter ctr-number=2
POD ID         NAME             STATUS    CREATED          INFRA ID       # OF CONTAINERS
f4df8692e116   nifty_torvalds   Created   10 minutes ago   331693bff40a   2
</pre>

<p>List all running pods with their container ids.</p>

<pre>$ podman pod ps  --ctr-ids
POD ID         NAME              STATUS    CREATED          INFRA ID       IDS
00dfd6fa02c0   jolly_goldstine   Running   31 hours ago     ba465ab0a3a4   ba465ab0a3a4
f4df8692e116   nifty_torvalds    Created   10 minutes ago   331693bff40a   331693bff40a,8e428daeb89e
</pre>

<p>List all running pods with container ids without truncating IDs.</p>

<pre>$ podman pod ps --no-trunc --ctr-ids
POD ID                                                             NAME              STATUS    CREATED          INFRA ID                                                           IDS
00dfd6fa02c0a2daaedfdf8fcecd06f22ad114d46d167d71777224735f701866   jolly_goldstine   Running   31 hours ago     ba465ab0a3a4e15e3539a1e79c32d1213a02b0989371e274f98e0f1ae9de7050   ba465ab0a3a4e15e3539a1e79c32d1213a02b0989371e274f98e0f1ae9de7050
f4df8692e116a3e6d1d62572644ed36ca475d933808cc3c93435c45aa139314b   nifty_torvalds    Created   10 minutes ago   331693bff40a926b6d52b184e116afd15497610c378d5d4c42945dd6e33b75b0   331693bff40a926b6d52b184e116afd15497610c378d5d4c42945dd6e33b75b0,8e428daeb89e69b71e7916a13accfb87d122889442b5c05c2d99cf94a3230e9d
</pre>

<p>List all running pods with container names.</p>

<pre>$ podman pod ps --ctr-names
POD ID         NAME   STATUS    CREATED        INFRA ID       NAMES
314f4da82d74   hi     Created   17 hours ago   a9f2d2165675   jovial_jackson,hopeful_archimedes,vibrant_ptolemy,heuristic_jennings,keen_raman,hopeful_newton,mystifying_bose,silly_lalande,serene_lichterman ...
</pre>

<p>List all running pods with container IDs</p>

<pre>$ podman pod ps --filter ctr-ids=aceb3b775797
POD ID        NAME        STATUS      CREATED        INFRA ID      # OF CONTAINERS
952330c7cff0  web-app     Running     3 minutes ago  b0f247c49669  3
</pre>

<p>List all pods with exactly 2 containers</p>

<pre>$ podman pod ps --filter ctr-number=2
POD ID        NAME         STATUS      CREATED        INFRA ID      # OF CONTAINERS
b2ae050d17be  labeled-pod  Running     2 minutes ago  fda2a486b939  2
</pre>

<p>List pods with containers in <b>exited</b> status</p>

<pre>$ podman pod ps --filter ctr-status=exited
POD ID        NAME         STATUS      CREATED        INFRA ID      # OF CONTAINERS
06c3a107763a  maintenance  Degraded    4 minutes ago  67e500cbb678  3
1e3424d7e9c0  db-cluster   Degraded    4 minutes ago  d6650a490b69  3
</pre>

<p>List all current pods</p>

<pre>$ podman pod ps
POD ID        NAME         STATUS      CREATED        INFRA ID      # OF CONTAINERS
95938982244d  nettest      Running     4 minutes ago  a28d133e8c63  3
deee8956522e  utility      Running     4 minutes ago  6b730e3ac334  3
06c3a107763a  maintenance  Degraded    4 minutes ago  67e500cbb678  3
1e3424d7e9c0  db-cluster   Degraded    4 minutes ago  d6650a490b69  3
952330c7cff0  web-app      Running     4 minutes ago  b0f247c49669  3
</pre>

<p>Filter pod by ID</p>

<pre>$ podman pod ps --filter id=95938982244d
POD ID        NAME        STATUS      CREATED        INFRA ID      # OF CONTAINERS
95938982244d  nettest     Running     4 minutes ago  a28d133e8c63  3
</pre>

<p>Filter pod by label</p>

<pre>$ podman pod ps --filter label=tier=frontend
POD ID        NAME         STATUS      CREATED       INFRA ID      # OF CONTAINERS
b2ae050d17be  labeled-pod  Running     1 second ago  fda2a486b939  2
</pre>

<p>Filter pod by name</p>

<pre>$ podman pod ps --filter name=db-cluster
POD ID        NAME        STATUS      CREATED        INFRA ID      # OF CONTAINERS
1e3424d7e9c0  db-cluster  Degraded    4 minutes ago  d6650a490b69  3
</pre>

<p>Filter pod by pod status (e.g., Degraded)</p>

<pre>$ podman pod ps --filter status=degraded
POD ID        NAME         STATUS      CREATED        INFRA ID      # OF CONTAINERS
95938982244d  nettest      Degraded    7 minutes ago  a28d133e8c63  3
06c3a107763a  maintenance  Degraded    8 minutes ago  67e500cbb678  3
1e3424d7e9c0  db-cluster   Degraded    8 minutes ago  d6650a490b69  3
952330c7cff0  web-app      Degraded    8 minutes ago  b0f247c49669  3
</pre>

<p>Filter pods created before a time threshold (<b>--until</b>)</p>

<pre>$ podman pod ps --filter until=2m
POD ID        NAME         STATUS      CREATED        INFRA ID      # OF CONTAINERS
b2ae050d17be  labeled-pod  Running     3 minutes ago  fda2a486b939  2
95938982244d  nettest      Degraded    8 minutes ago  a28d133e8c63  3
deee8956522e  utility      Running     8 minutes ago  6b730e3ac334  3
06c3a107763a  maintenance  Degraded    8 minutes ago  67e500cbb678  3
1e3424d7e9c0  db-cluster   Degraded    8 minutes ago  d6650a490b69  3
952330c7cff0  web-app      Degraded    8 minutes ago  b0f247c49669  3
</pre>
 <h2>pod ps</h2>
<p>Print a list of pods</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-pod(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2018, Originally compiled by Peter Hunt pehunt@redhat.com ⟨mailto:pehunt@redhat.com⟩</p>

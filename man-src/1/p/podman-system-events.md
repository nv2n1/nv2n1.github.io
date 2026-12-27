---
title: "podman-system-events(1)"
name: "podman-system-events"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-events/"
description: "podman-events – Monitor Podman events"
---

<p>podman-events – Monitor Podman events</p>
 <h2>SYNOPSIS</h2>
<p>podman events [options]</p><p>podman system events [options]</p><h2>DESCRIPTION</h2>
<p>Monitor and print events that occur in Podman. Each event includes a timestamp, a type, a status, name (if applicable), and image (if applicable). The default logging mechanism is <i>journald</i>. This can be changed in containers.conf by changing the <b>events_logger</b> value to <b>file</b>. Only <b>file</b> and <b>journald</b> are accepted. A <b>none</b> logger is also available, but this logging mechanism completely disables events; nothing is reported by <b>podman events</b>.</p>

<p>By default, streaming mode is used, printing new events as they occur. Previous events can be listed via <b>--since</b> and <b>--until</b>.</p>

<p>The <i>container</i> event type reports the follow statuses: <br/> * attach <br/> * checkpoint <br/> * cleanup <br/> * commit <br/> * connect <br/> * create <br/> * died <br/> * disconnect <br/> * exec <br/> * exec_died <br/> * exited <br/> * export <br/> * import <br/> * init <br/> * kill <br/> * mount <br/> * pause <br/> * prune <br/> * remove <br/> * rename <br/> * restart <br/> * restore <br/> * start <br/> * stop <br/> * sync <br/> * unmount <br/> * unpause <br/> * update</p>

<p>The <i>pod</i> event type reports the follow statuses: <br/> * create <br/> * kill <br/> * pause <br/> * remove <br/> * start <br/> * stop <br/> * unpause</p>

<p>The <i>image</i> event type reports the following statuses: <br/> * loadFromArchive, <br/> * mount <br/> * pull <br/> * pull-error <br/> * push <br/> * remove <br/> * save <br/> * tag <br/> * unmount <br/> * untag</p>

<p>The <i>system</i> type reports the following statuses: <br/> * refresh <br/> * renumber</p>

<p>The <i>volume</i> type reports the following statuses: <br/> * create <br/> * prune <br/> * remove</p>

<p>The <i>secret</i> type reports the following statuses: <br/> * create <br/> * remove</p>

<p>The <i>network</i> type reports the following statuses: <br/> * create <br/> * connect <br/> * disconnect <br/> * remove</p>
 <h3>Verbose Create Events</h3>
<p>Setting <b>events_container_create_inspect_data=true</b> in containers.conf(5) instructs Podman to create more verbose container-create events which include a JSON payload with detailed information about the containers. The JSON payload is identical to the one of podman-container-inspect(1). The associated field in journald is named <b>PODMAN_CONTAINER_INSPECT_DATA</b>.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>, <b>-f</b>=<i>filter</i></h3>
<p>Filter events that are displayed. They must be in the format of &quot;filter=value&quot;. The following filters are supported:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>container</td> <td>[Name or ID] Container's name or ID</td> </tr> <tr> <td>event</td> <td>event_status (described above)</td> </tr> <tr> <td>image</td> <td>[Name or ID] Image name or ID</td> </tr> <tr> <td>label</td> <td>[key] or [key=value] label</td> </tr> <tr> <td>pod</td> <td>[Name or ID] Pod name or ID</td> </tr> <tr> <td>volume</td> <td>[Name or ID] Volume name or ID</td> </tr> <tr> <td>type</td> <td>Event_type (described above)</td> </tr>
</table>

<p>In the case where an ID is used, the ID may be in its full or shortened form. The &quot;die&quot; event is mapped to &quot;died&quot; for Docker compatibility.</p>
 <h3><b>--format</b></h3>
<p>Format the output to JSON Lines or using the given Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Attributes ...</td> <td>created_at, _by, labels, and more (map[])</td> </tr> <tr> <td>.ContainerExitCode</td> <td>Exit code (int)</td> </tr> <tr> <td>.ContainerInspectData</td> <td>Payload of the container's inspect</td> </tr> <tr> <td>.Error</td> <td>Error message in case the event status is an error (e.g. pull-error)</td> </tr> <tr> <td>.HealthStatus</td> <td>Health Status (string)</td> </tr> <tr> <td>.ID</td> <td>Container ID (full 64-bit SHA)</td> </tr> <tr> <td>.Image</td> <td>Name of image being run (string)</td> </tr> <tr> <td>.Name</td> <td>Container name (string)</td> </tr> <tr> <td>.Network</td> <td>Name of network being used (string)</td> </tr> <tr> <td>.PodID</td> <td>ID of pod associated with container, if any</td> </tr> <tr> <td>.Status</td> <td>Event status (e.g., create, start, died, ...)</td> </tr> <tr> <td>.Time</td> <td>Event timestamp (string)</td> </tr> <tr> <td>.TimeNano</td> <td>Event timestamp with nanosecond precision (int64)</td> </tr> <tr> <td>.Type</td> <td>Event type (e.g., image, container, pod, ...)</td> </tr>
</table>
 <h3><b>--help</b></h3>
<p>Print usage statement.</p>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the output (default <i>true</i>).</p>
 <h3><b>--since</b>=<i>timestamp</i></h3>
<p>Show all events created since the given timestamp</p>
 <h3><b>--stream</b></h3>
<p>Stream events and do not exit after reading the last known event (default <i>true</i>).</p>
 <h3><b>--until</b>=<i>timestamp</i></h3>
<p>Show all events created until the given timestamp</p>

<p>The <i>since</i> and <i>until</i> values can be RFC3339Nano time stamps or a Go duration string such as 10m, 5h. If no <i>since</i> or <i>until</i> values are provided, only new events are shown.</p>
 <h2>JOURNALD IDENTIFIERS</h2>
<p>The journald events-backend of Podman uses the following journald identifiers. You can use the identifiers to filter Podman events directly with <b>journalctl</b>.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Identifier</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>SYSLOG_IDENTIFIER</td> <td>Always set to &quot;podman&quot;</td> </tr> <tr> <td>PODMAN_EVENT</td> <td>The event status as described above</td> </tr> <tr> <td>PODMAN_TYPE</td> <td>The event type as described above</td> </tr> <tr> <td>PODMAN_TIME</td> <td>The time stamp when the event was written</td> </tr> <tr> <td>PODMAN_NAME</td> <td>Name of the event object (e.g., container, image)</td> </tr> <tr> <td>PODMAN_ID</td> <td>ID of the event object (e.g., container, image)</td> </tr> <tr> <td>PODMAN_EXIT_CODE</td> <td>Exit code of the container</td> </tr> <tr> <td>PODMAN_POD_ID</td> <td>Pod ID of the container</td> </tr> <tr> <td>PODMAN_LABELS</td> <td>Labels of the container</td> </tr> <tr> <td>PODMAN_HEALTH_STATUS</td> <td>Health status of the container</td> </tr> <tr> <td>PODMAN_CONTAINER_INSPECT_DATA</td> <td>The JSON payload of <b>podman-inspect</b> as described above</td> </tr> <tr> <td>PODMAN_NETWORK_NAME</td> <td>The name of the network</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>Show Podman events:</p>

<pre>$ podman events
2019-03-02 10:33:42.312377447 -0600 CST container create 34503c192940 (image=docker.io/library/alpine:latest, name=friendly_allen)
2019-03-02 10:33:46.958768077 -0600 CST container init 34503c192940 (image=docker.io/library/alpine:latest, name=friendly_allen)
2019-03-02 10:33:46.973661968 -0600 CST container start 34503c192940 (image=docker.io/library/alpine:latest, name=friendly_allen)
2019-03-02 10:33:50.833761479 -0600 CST container stop 34503c192940 (image=docker.io/library/alpine:latest, name=friendly_allen)
2019-03-02 10:33:51.047104966 -0600 CST container cleanup 34503c192940 (image=docker.io/library/alpine:latest, name=friendly_allen)
</pre>

<p>Show only Podman container create events:</p>

<pre>$ podman events -f event=create
2019-03-02 10:36:01.375685062 -0600 CST container create 20dc581f6fbf (image=docker.io/library/alpine:latest, name=sharp_morse)
2019-03-02 10:36:08.561188337 -0600 CST container create 58e7e002344c (image=registry.k8s.io/pause:3.1, name=3e701f270d54-infra)
2019-03-02 10:36:13.146899437 -0600 CST volume create cad6dc50e087 (image=, name=cad6dc50e0879568e7d656bd004bd343d6035e7fc4024e1711506fe2fd459e6f)
2019-03-02 10:36:29.978806894 -0600 CST container create d81e30f1310f (image=docker.io/library/busybox:latest, name=musing_newton)
</pre>

<p>Show only Podman pod create events:</p>

<pre>$ podman events --filter event=create --filter type=pod
2019-03-02 10:44:29.601746633 -0600 CST pod create 1df5ebca7b44 (image=, name=confident_hawking)
2019-03-02 10:44:42.374637304 -0600 CST pod create ca731231718e (image=, name=webapp)
2019-03-02 10:44:47.486759133 -0600 CST pod create 71e807fc3a8e (image=, name=reverent_swanson)
</pre>

<p>Show only Podman events created in the last five minutes:</p>

<pre>$ sudo podman events --since 5m
2019-03-02 10:44:29.598835409 -0600 CST container create b629d10d3831 (image=registry.k8s.io/pause:3.1, name=1df5ebca7b44-infra)
2019-03-02 10:44:29.601746633 -0600 CST pod create 1df5ebca7b44 (image=, name=confident_hawking)
2019-03-02 10:44:42.371100253 -0600 CST container create 170a0f457d00 (image=registry.k8s.io/pause:3.1, name=ca731231718e-infra)
2019-03-02 10:44:42.374637304 -0600 CST pod create ca731231718e (image=, name=webapp)
</pre>

<p>Show Podman events in JSON Lines format:</p>

<pre>$ podman events --format json
{&quot;ID&quot;:&quot;683b0909d556a9c02fa8cd2b61c3531a965db42158627622d1a67b391964d519&quot;,&quot;Image&quot;:&quot;localhost/myshdemo:latest&quot;,&quot;Name&quot;:&quot;agitated_diffie&quot;,&quot;Status&quot;:&quot;cleanup&quot;,&quot;Time&quot;:&quot;2019-04-27T22:47:00.849932843-04:00&quot;,&quot;Type&quot;:&quot;container&quot;}
{&quot;ID&quot;:&quot;a0f8ab051bfd43f9c5141a8a2502139707e4b38d98ac0872e57c5315381e88ad&quot;,&quot;Image&quot;:&quot;docker.io/library/alpine:latest&quot;,&quot;Name&quot;:&quot;friendly_tereshkova&quot;,&quot;Status&quot;:&quot;unmount&quot;,&quot;Time&quot;:&quot;2019-04-28T13:43:38.063017276-04:00&quot;,&quot;Type&quot;:&quot;container&quot;}
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>containers.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>March 2019, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

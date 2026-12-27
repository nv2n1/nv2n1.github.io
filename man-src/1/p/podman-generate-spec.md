---
title: "podman-generate-spec(1)"
name: "podman-generate-spec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-generate-spec/"
description: "podman-generate-spec – Generate Specgen JSON based on containers or pods"
---

<p>podman-generate-spec – Generate Specgen JSON based on containers or pods</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman generate spec [options] *container | pod</code></pre><h2>DESCRIPTION</h2>
<p><b>podman generate spec</b> generates SpecGen JSON from Podman Containers and Pods. This JSON can be printed to a file, directly to the command line, or both.</p>

<p>This JSON can then be used as input for the Podman API, specifically for Podman container and pod creation. Specgen is Podman's internal structure for formulating new container-related entities.</p>
 <h2>OPTIONS</h2> <h3><b>--compact</b>, <b>-c</b></h3>
<p>Print the output in a compact, one line format. This is useful when piping the data to the Podman API</p>
 <h3><b>--filename</b>, <b>-f</b>=<b>filename</b></h3>
<p>Output to the given file.</p>
 <h3><b>--name</b>, <b>-n</b></h3>
<p>Rename the pod or container, so that it does not conflict with the existing entity. This is helpful when the JSON is to be used before the source pod or container is deleted.</p>
 <h2>EXAMPLES</h2>
<p>Generate Specgen JSON based on a container.</p>

<pre>$ podman generate spec container1
{
 &quot;name&quot;: &quot;container1-clone&quot;,
 &quot;command&quot;: [
  &quot;/bin/sh&quot;
 ],
 &quot;env&quot;: {
  &quot;PATH&quot;: &quot;/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
  &quot;container&quot;: &quot;podman&quot;
 },
 &quot;sdnotifyMode&quot;: &quot;container&quot;,
 &quot;pidns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;utsns&quot;: {
  &quot;nsmode&quot;: &quot;private&quot;
 },
 &quot;containerCreateCommand&quot;: [
  &quot;podman&quot;,
  &quot;run&quot;,
  &quot;--name&quot;,
  &quot;container1&quot;,
  &quot;cea2ff433c61&quot;
 ],
 &quot;init_container_type&quot;: &quot;&quot;,
 &quot;image&quot;: &quot;cea2ff433c610f5363017404ce989632e12b953114fefc6f597a58e813c15d61&quot;,
 &quot;ipcns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;shm_size&quot;: 65536000,
 &quot;shm_size_systemd&quot;: 0,
 &quot;selinux_opts&quot;: [
  &quot;disable&quot;
 ],
 &quot;userns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;idmappings&quot;: {
  &quot;HostUIDMapping&quot;: true,
  &quot;HostGIDMapping&quot;: true,
  &quot;UIDMap&quot;: null,
  &quot;GIDMap&quot;: null,
  &quot;AutoUserNs&quot;: false,
  &quot;AutoUserNsOpts&quot;: {
   &quot;Size&quot;: 0,
   &quot;InitialSize&quot;: 0,
   &quot;PasswdFile&quot;: &quot;&quot;,
   &quot;GroupFile&quot;: &quot;&quot;,
   &quot;AdditionalUIDMappings&quot;: null,
   &quot;AdditionalGIDMappings&quot;: null
  }
 },
 &quot;umask&quot;: &quot;0022&quot;,
 &quot;cgroupns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;netns&quot;: {
  &quot;nsmode&quot;: &quot;slirp4netns&quot;
 },
 &quot;Networks&quot;: null,
 &quot;use_image_hosts&quot;: false,
 &quot;resource_limits&quot;: {}
}
</pre>

<p>Generate Specgen JSON based on a container. The output is single line.</p>

<pre>$ podman generate spec --compact container1
{&quot;name&quot;:&quot;container1-clone&quot;,&quot;command&quot;:[&quot;/bin/sh&quot;],...
</pre>

<p>Generate Specgen JSON based on a container, writing the output to the specified file.</p>

<pre>$ podman generate spec --filename output.json container1
output.json
$ cat output.json
{
 &quot;name&quot;: &quot;container1-clone&quot;,
 &quot;command&quot;: [
  &quot;/bin/sh&quot;
 ],
 &quot;env&quot;: {
  &quot;PATH&quot;: &quot;/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin&quot;,
  &quot;container&quot;: &quot;podman&quot;
 },
 &quot;sdnotifyMode&quot;: &quot;container&quot;,
 &quot;pidns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;utsns&quot;: {
  &quot;nsmode&quot;: &quot;private&quot;
 },
 &quot;containerCreateCommand&quot;: [
  &quot;podman&quot;,
  &quot;run&quot;,
  &quot;--name&quot;,
  &quot;container1&quot;,
  &quot;cea2ff433c61&quot;
 ],
 &quot;init_container_type&quot;: &quot;&quot;,
 &quot;image&quot;: &quot;cea2ff433c610f5363017404ce989632e12b953114fefc6f597a58e813c15d61&quot;,
 &quot;ipcns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;shm_size&quot;: 65536000,
 &quot;shm_size_systemd&quot;: 0,
 &quot;selinux_opts&quot;: [
  &quot;disable&quot;
 ],
 &quot;userns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;idmappings&quot;: {
  &quot;HostUIDMapping&quot;: true,
  &quot;HostGIDMapping&quot;: true,
  &quot;UIDMap&quot;: null,
  &quot;GIDMap&quot;: null,
  &quot;AutoUserNs&quot;: false,
  &quot;AutoUserNsOpts&quot;: {
   &quot;Size&quot;: 0,
   &quot;InitialSize&quot;: 0,
   &quot;PasswdFile&quot;: &quot;&quot;,
   &quot;GroupFile&quot;: &quot;&quot;,
   &quot;AdditionalUIDMappings&quot;: null,
   &quot;AdditionalGIDMappings&quot;: null
  }
 },
 &quot;umask&quot;: &quot;0022&quot;,
 &quot;cgroupns&quot;: {
  &quot;nsmode&quot;: &quot;default&quot;
 },
 &quot;netns&quot;: {
  &quot;nsmode&quot;: &quot;slirp4netns&quot;
 },
 &quot;Networks&quot;: null,
 &quot;use_image_hosts&quot;: false,
 &quot;resource_limits&quot;: {}
}
</pre>

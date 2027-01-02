---
title: "rocm-podman-create(1)"
name: "rocm-podman-create"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-podman-create/"
description: "rocm-podman-create – rocm-podman-create"
---

<p>rocm-podman-create – rocm-podman-create</p> <h2>DESCRIPTION</h2>
<p>Create a container image suitable for running ROCm package autopkgtests.</p>
<p>IMAGE, if not specified, defaults to rocm/debian:RELEASE.</p>
<p>The container will have a regular (non-system) user 'user', who will be in all the necessary system groups.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-podman-create <b>-h</b></dd> 
 
<dd>bin/rocm-podman-create [-m MIRROR] [-r RELEASE] [-u USER] [IMAGE]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd> 
<dt><b>-m</b> MIRROR</dt> 
<dd>Download packages from here. This will be also used within the image. Ideally, this points to an APT cache on the host machine, such as apt-cacher-ng or approx.</dd> 
<dt><b>-r</b> RELEASE</dt> 
<dd>Release (default: 'unstable') If RELEASE is 'experimental', APT sources for both 'unstable' and 'experimental' will be added to the image.</dd>
<dd>If RELEASE contains a dash, APT sources for the &quot;basename&quot;</dd> 
 
<dd>will be added, e.g.: 'bookworm-backports' will include sources for 'bookworm' and 'bookworm-backports'.</dd></dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Configure the system for GPU-in-container use</dd> 
 
<dd>$ rocm-podman-setup -u &lt;user&gt;</dd> 
 
<dd># Creates rocm/debian:unstable</dd> 
 
<dd>$ bin/rocm-podman-create</dd> 
 
<dd># Same image as above, but tagged rocm/othertag</dd> 
 
<dd>$ bin/rocm-podman-create rocm/othertag</dd> 
 
<dd># Creates rocm/debian:bookworm</dd> 
 
<dd>$ bin/rocm-podman-create -m http://10.1.2.3:9999/debian -r bookworm</dd>
</dl>

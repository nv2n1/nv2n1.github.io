---
title: "rocm-podman-run(1)"
name: "rocm-podman-run"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-podman-run/"
description: "rocm-podman-run – rocm-podman-run"
---

<p>rocm-podman-run – rocm-podman-run</p> <h2>DESCRIPTION</h2>
<p>Run a command in a podman container with GPU support</p>
<p>This is a thin wrapper around <a href="/docs/linux/man/1-podman-run/">podman-run</a>(1) that takes care of adding all of the arguments necessary for using the GPU in the container. All arguments to bin/rocm-podman-run are passed on straight to podman-run.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-podman-run <b>-h</b></dd> 
 
<dd>bin/rocm-podman-run [podman-run args]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Configure the system for GPU-in-container use</dd> 
 
<dd>$ rocm-podman-setup -u &lt;user&gt;</dd> 
 
<dd># Create an image first, if needed</dd> 
 
<dd>$ rocm-podman-create -m http://10.1.2.3:9999/debian rocm/debian:unstable</dd> 
 
<dd># Call just as if you would call 'podman run'</dd> 
 
<dd>$ bin/rocm-podman-run --rm -it rocm/debian:unstable</dd>
</dl>

---
title: "rocm-podman-setup(1)"
name: "rocm-podman-setup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rocm-podman-setup/"
description: "rocm-podman-setup – rocm-podman-setup"
---

<p>rocm-podman-setup – rocm-podman-setup</p> <h2>DESCRIPTION</h2>
<p>Verifies that a given user can use an AMD GPU in a rootless podman container.</p>
<p>If USER isn't specified, then the invoking user will be checked.</p> <h3>Synopsis:</h3>
<dl> 
 
<dd>bin/rocm-podman-setup <b>-h</b></dd> 
 
<dd>bin/rocm-podman-setup [-u USER]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ bin/rocm-podman-setup <br/> $ bin/rocm-podman-setup -u someuser</dd>
</dl>

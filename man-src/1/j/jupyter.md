---
title: "jupyter(1)"
name: "jupyter"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter/"
description: "jupyter – obtain user-related paths for Jupyter"
---

<p>jupyter – obtain user-related paths for Jupyter</p> <h2>SYNOPSIS</h2>
<p>jupyter [-h] [--version] [--config-dir] [--data-dir] [--runtime-dir] [--paths] [--json] [subcommand]</p><h3>positional arguments:</h3><dl> 
<dt>subcommand</dt> 
<dd>the subcommand to launch</dd>
</dl><h3>optional arguments:</h3><dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show the jupyter command's version and exit</dd> 
<dt><b>--config-dir</b></dt> 
<dd>show Jupyter config dir</dd> 
<dt><b>--data-dir</b></dt> 
<dd>show Jupyter data dir</dd> 
<dt><b>--runtime-dir</b></dt> 
<dd>show Jupyter runtime dir</dd> 
<dt><b>--paths</b></dt> 
<dd>show all Jupyter paths. Add <b>--json</b> for machine-readable format.</dd> 
<dt><b>--json</b></dt> 
<dd>output paths as machine-readable json</dd>
</dl><h2>SUBCOMMANDS</h2>
<p>To list the currently available subcommands of jupyter, run <b>jupyter</b> <b>--help</b>. If available, the manpage for the subcommand <i>CMD</i> can be found at jupyter-<i>CMD</i>(1). These subcommands are provided by other Debian packages, such as jupyter-notebook for the notebook subcommand, or jupyterlab for the lab subcommand.</p>

---
title: "cloud-init(1)"
name: "cloud-init"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cloud-init/"
description: "cloud-init – Cloud instance initialization"
---

<p>cloud-init – Cloud instance initialization</p>
 <h2>SYNOPSIS</h2>
<pre><code>cloud-init [-h] [-d] [--force] [-v] [SUBCOMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>Cloud-init provides a mechanism for cloud instance initialization. This is done by identifying the cloud platform that is in use, reading cloud meta-data, vendor-data and user-data, and then initializing the instance as requested.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help message and exit.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show program's version number and exit.  </dd> 
<dt><b>--all-stages</b></dt> 
<dd>INTERNAL: Run cloud-init's stages under a single process using a synchronization protocol. This is not intended for CLI usage.  </dd>
</dl> <h2>SUBCOMMANDS</h2>
<p>Please see the help output for each subcommand for additional details, flags, and subcommands.</p>

<dl> 
<dt><b>analyze</b></dt> 
<dd>Analyze cloud-init logs and data.  </dd> 
<dt><b>collect-logs</b></dt> 
<dd>Collect and tar all cloud-init debug info.  </dd> 
<dt><b>clean</b></dt> 
<dd>Remove logs and artifacts so cloud-init can re-run.  </dd> 
<dt><b>devel</b></dt> 
<dd>Run development tools. See help output for subcommand details.  </dd> 
<dt><b>features</b></dt> 
<dd>List defined features.  </dd> 
<dt><b>query</b></dt> 
<dd>Query standardized instance metadata from the command line.  </dd> 
<dt><b>schema</b></dt> 
<dd>Validate cloud-config files using jsonschema.  </dd> 
<dt><b>single</b></dt> 
<dd>Manually run a single module. Useful for testing during development.  </dd> 
<dt><b>status</b></dt> 
<dd>Report cloud-init status or wait on completion.  </dd>
</dl> <h2>DEPRECATED</h2>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Show additional pre-action logging (default: False).  </dd> 
<dt><b>--force</b></dt> 
<dd>Force running even if no datasource is found (use at your own risk).  </dd> 
<dt><b>init</b></dt> 
<dd>Initialize cloud-init and execute initial modules.  </dd> 
<dt><b>modules</b></dt> 
<dd>Activate modules using a given configuration key.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
 
<dd>0 - Success</dd> 
 
<dd>1 - Error - Cloud-init failed.</dd> 
 
<dd>2 - Recoverable error - Cloud-init completed but experienced errors.   </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Canonical Ltd. License GPL-3 or Apache-2.0</p>
 <h2>SEE ALSO</h2>
<p>Full documentation at: &lt;https://docs.cloud-init.io&gt;</p>

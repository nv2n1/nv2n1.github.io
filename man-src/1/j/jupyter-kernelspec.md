---
title: "jupyter-kernelspec(1)"
name: "jupyter-kernelspec"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-kernelspec/"
description: "jupyter-kernelspec – Manage Jupyter kernelspec specifications"
---

<p>jupyter-kernelspec – Manage Jupyter kernelspec specifications</p> <h2>SYNOPSIS</h2>
<pre><code>jupyter-kernelspec &lt;command&gt; &lt;options&gt;</code></pre><h2>COMMANDS</h2>
<p><b>list</b></p>
<dl> 
 
<dd>List installed kernel specifications</dd>
</dl>
<p><b>install</b></p>
<dl> 
 
<dd>Install a kernel specification directory</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p><b>--debug</b></p>
<dl> 
 
<dd>Set log level to logging.DEBUG (maximize logging output)</dd>
</dl>
<p><b>--log-level=</b>&lt;Enum&gt; (Application.log_level)</p>
<dl> 
 
<dd>Set the log level by value or name (default: 30) with choices: (0, 10, 20, 30, 40, 50, 'DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL')</dd>
</dl>
<p><b>--config=</b>&lt;Unicode&gt; (JupyterApp.config_file)</p>
<dl> 
 
<dd>Full path of a config file (default: u'').</dd>
</dl> <h2>OPTIONS FOR LIST</h2>
<p><b>--json</b></p>
<dl> 
 
<dd>Output spec name and location as machine-readable json.</dd>
</dl> <h2>OPTIONS FOR INSTALL</h2>
<p><b>--user</b></p>
<dl> 
 
<dd>Install to the per-user kernel registry</dd>
</dl>
<p><b>--replace</b></p>
<dl> 
 
<dd>Replace any existing kernel spec with this name.</dd>
</dl>
<p><b>--prefix=</b>&lt;Unicode&gt; (InstallKernelSpec.prefix)</p>
<dl> 
 
<dd>Specify a prefix to install to, e.g. an env. The kernelspec will be installed in PREFIX/share/jupyter/kernels/ (default: '')</dd>
</dl>
<p><b>--name=</b>&lt;Unicode&gt; (InstallKernelSpec.kernel_name)</p>
<dl> 
 
<dd>Install the kernel spec with this name (default: '')</dd>
</dl>

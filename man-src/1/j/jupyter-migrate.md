---
title: "jupyter-migrate(1)"
name: "jupyter-migrate"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-migrate/"
description: "jupyter-migrate – Migrate configuration and data from IPython prior to 4.0 to Jupyter locations."
---

<p>jupyter-migrate – Migrate configuration and data from IPython prior to 4.0 to Jupyter locations.</p> <h2>DESCRIPTION</h2>
<p>This migrates:</p>
<ul> <li>config files in the default profile</li> <li>kernels in ~/.ipython/kernels</li> <li>notebook javascript extensions in ~/.ipython/extensions</li> <li>custom.js/css to .jupyter/custom</li>
</ul>
<p>to their new Jupyter locations.</p>
<p>All files are copied, not moved. If the destinations already exist, nothing will be done.</p> <h2>OPTIONS</h2>
<p>Arguments that take values are actually convenience aliases to full Configurables, whose aliases are listed on the help line. For more information on full configurables, see '--help-all'.</p>
<p><b>--debug</b></p>
<dl> 
 
<dd>set log level to logging.DEBUG (maximize logging output)</dd>
</dl>
<p><b>-y</b></p>
<dl> 
 
<dd>Answer yes to any questions instead of prompting.</dd>
</dl>
<p><b>--generate-config</b></p>
<dl> 
 
<dd>generate default config file</dd>
</dl>
<p><b>--config=</b>&lt;Unicode&gt; (JupyterApp.config_file)</p>
<dl> 
 
<dd>Default: u'' Full path of a config file.</dd>
</dl>
<p><b>--log-level=</b>&lt;Enum&gt; (Application.log_level)</p>
<dl> 
 
<dd>Default: 30 Choices: (0, 10, 20, 30, 40, 50, 'DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL') Set the log level by value or name.</dd>
</dl>
<p>To see all available configurables, use `--help-all`</p>

---
title: "jupyter-run(1)"
name: "jupyter-run"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jupyter-run/"
description: "jupyter-run – Helper to run jupyter apps from the command line"
---

<p>jupyter-run – Helper to run jupyter apps from the command line</p> <h2>DESCRIPTION</h2>
<p>Run Jupyter kernel code.</p> <h2>OPTIONS</h2>
<p>Arguments that take values are actually convenience aliases to full Configurables, whose aliases are listed on the help line. For more information on full configurables, see '--help-all'.</p>
<p><b>--generate-config</b></p>
<dl> 
 
<dd>generate default config file</dd>
</dl>
<p><b>--debug</b></p>
<dl> 
 
<dd>set log level to logging.DEBUG (maximize logging output)</dd>
</dl>
<p><b>--no-confirm-exit</b></p>
<dl> 
 
<dd>Don't prompt the user when exiting. This will terminate the kernel if it is owned by the frontend, and leave it alive if it is external. This can also be set in the config file by setting `c.JupyterConsoleApp.confirm_exit`.</dd>
</dl>
<p><b>--confirm-exit</b></p>
<dl> 
 
<dd>Set to display confirmation dialog on exit. You can always use 'exit' or 'quit', to force a direct exit without any confirmation. This can also be set in the config file by setting `c.JupyterConsoleApp.confirm_exit`.</dd>
</dl>
<p><b>-y</b></p>
<dl> 
 
<dd>Answer yes to any questions instead of prompting.</dd>
</dl>
<p><b>--existing</b></p>
<dl> 
 
<dd>Connect to an existing kernel. If no argument specified, guess most recent</dd>
</dl>
<p><b>--transport=</b>&lt;CaselessStrEnum&gt; (JupyterConsoleApp.transport)</p>
<dl> 
 
<dd>Default: 'tcp' Choices: ['tcp', 'ipc']</dd>
</dl>
<p><b>--hb=</b>&lt;Int&gt; (JupyterConsoleApp.hb_port)</p>
<dl> 
 
<dd>Default: 0 set the heartbeat port [default: random]</dd>
</dl>
<p><b>--ssh=</b>&lt;Unicode&gt; (JupyterConsoleApp.sshserver)</p>
<dl> 
 
<dd>Default: '' The SSH server to use to connect to the kernel.</dd>
</dl>
<p><b>--ip=</b>&lt;Unicode&gt; (JupyterConsoleApp.ip)</p>
<dl> 
 
<dd>Default: '' Set the kernel's IP address [default localhost]. If the IP address is something other than localhost, then Consoles on other machines will be able to connect to the Kernel, so be careful!</dd>
</dl>
<p><b>--kernel=</b>&lt;Unicode&gt; (JupyterConsoleApp.kernel_name)</p>
<dl> 
 
<dd>Default: 'python' The name of the default kernel to start.</dd>
</dl>
<p><b>--log-level=</b>&lt;Enum&gt; (Application.log_level)</p>
<dl> 
 
<dd>Default: 30 Choices: (0, 10, 20, 30, 40, 50, 'DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL') Set the log level by value or name.</dd>
</dl>
<p><b>--stdin=</b>&lt;Int&gt; (JupyterConsoleApp.stdin_port)</p>
<dl> 
 
<dd>Default: 0 set the stdin (ROUTER) port [default: random]</dd>
</dl>
<p><b>--config=</b>&lt;Unicode&gt; (JupyterApp.config_file)</p>
<dl> 
 
<dd>Default: '' Full path of a config file.</dd>
</dl>
<p><b>--iopub=</b>&lt;Int&gt; (JupyterConsoleApp.iopub_port)</p>
<dl> 
 
<dd>Default: 0 set the iopub (PUB) port [default: random]</dd>
</dl>
<p><b>--shell=</b>&lt;Int&gt; (JupyterConsoleApp.shell_port)</p>
<dl> 
 
<dd>Default: 0 set the shell (ROUTER) port [default: random]</dd>
</dl>
<p><b>-f</b> &lt;Unicode&gt; (JupyterConsoleApp.connection_file)</p>
<dl> 
 
<dd>Default: '' JSON file in which to store connection info [default: kernel-&lt;pid&gt;.json] This file will contain the IP, ports, and authentication key needed to connect clients to this kernel. By default, this file will be created in the security dir of the current profile, but can be specified by absolute path.</dd>
</dl>
<p><b>--existing=</b>&lt;CUnicode&gt; (JupyterConsoleApp.existing)</p>
<dl> 
 
<dd>Default: '' Connect to an already running kernel</dd>
</dl> <h2>CLASS PARAMETERS</h2>
<p>Parameters are set from command-line arguments of the form: `--Class.trait=value`. This line is evaluated in Python, so simple expressions are allowed, e.g.:: `--C.a='range(3)'` For setting C.a=[0,1,2].</p> <h2>RUNAPP OPTIONS</h2>
<p><b>--RunApp</b>.answer_yes=&lt;Bool&gt;</p>
<dl> 
 
<dd>Default: False Answer yes to any prompts.</dd>
</dl>
<p><b>--RunApp</b>.config_file=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' Full path of a config file.</dd>
</dl>
<p><b>--RunApp</b>.config_file_name=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' Specify a config file to load.</dd>
</dl>
<p><b>--RunApp</b>.confirm_exit=&lt;CBool&gt;</p>
<dl> 
 
<dd>Default: True Set to display confirmation dialog on exit. You can always use 'exit' or 'quit', to force a direct exit without any confirmation.</dd>
</dl>
<p><b>--RunApp</b>.connection_file=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' JSON file in which to store connection info [default: kernel-&lt;pid&gt;.json] This file will contain the IP, ports, and authentication key needed to connect clients to this kernel. By default, this file will be created in the security dir of the current profile, but can be specified by absolute path.</dd>
</dl>
<p><b>--RunApp</b>.control_port=&lt;Int&gt;</p>
<dl> 
 
<dd>Default: 0 set the control (ROUTER) port [default: random]</dd>
</dl>
<p><b>--RunApp</b>.existing=&lt;CUnicode&gt;</p>
<dl> 
 
<dd>Default: '' Connect to an already running kernel</dd>
</dl>
<p><b>--RunApp</b>.generate_config=&lt;Bool&gt;</p>
<dl> 
 
<dd>Default: False Generate default config file.</dd>
</dl>
<p><b>--RunApp</b>.hb_port=&lt;Int&gt;</p>
<dl> 
 
<dd>Default: 0 set the heartbeat port [default: random]</dd>
</dl>
<p><b>--RunApp</b>.iopub_port=&lt;Int&gt;</p>
<dl> 
 
<dd>Default: 0 set the iopub (PUB) port [default: random]</dd>
</dl>
<p><b>--RunApp</b>.ip=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' Set the kernel's IP address [default localhost]. If the IP address is something other than localhost, then Consoles on other machines will be able to connect to the Kernel, so be careful!</dd>
</dl>
<p><b>--RunApp</b>.kernel_name=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: 'python' The name of the default kernel to start.</dd>
</dl>
<p><b>--RunApp</b>.kernel_timeout=&lt;Float&gt;</p>
<dl> 
 
<dd>Default: 60 Timeout for giving up on a kernel (in seconds). On first connect and restart, the console tests whether the kernel is running and responsive by sending kernel_info_requests. This sets the timeout in seconds for how long the kernel can take before being presumed dead.</dd>
</dl>
<p><b>--RunApp</b>.log_datefmt=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '%Y-%m-%d %H:%M:%S' The date format used by logging formatters for %(asctime)s</dd>
</dl>
<p><b>--RunApp</b>.log_format=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '[%(name)s]%(highlevel)s %(message)s' The Logging format template</dd>
</dl>
<p><b>--RunApp</b>.log_level=&lt;Enum&gt;</p>
<dl> 
 
<dd>Default: 30 Choices: (0, 10, 20, 30, 40, 50, 'DEBUG', 'INFO', 'WARN', 'ERROR', 'CRITICAL') Set the log level by value or name.</dd>
</dl>
<p><b>--RunApp</b>.shell_port=&lt;Int&gt;</p>
<dl> 
 
<dd>Default: 0 set the shell (ROUTER) port [default: random]</dd>
</dl>
<p><b>--RunApp</b>.sshkey=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' Path to the ssh key to use for logging in to the ssh server.</dd>
</dl>
<p><b>--RunApp</b>.sshserver=&lt;Unicode&gt;</p>
<dl> 
 
<dd>Default: '' The SSH server to use to connect to the kernel.</dd>
</dl>
<p><b>--RunApp</b>.stdin_port=&lt;Int&gt;</p>
<dl> 
 
<dd>Default: 0 set the stdin (ROUTER) port [default: random]</dd>
</dl>
<p><b>--RunApp</b>.transport=&lt;CaselessStrEnum&gt;</p>
<dl> 
 
<dd>Default: 'tcp' Choices: ['tcp', 'ipc']</dd>
</dl>

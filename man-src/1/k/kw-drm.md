---
title: "kw-drm(1)"
name: "kw-drm"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-drm/"
description: "kw-drm – DRM subsystem tools -"
---

<p>kw-drm - DRM subsystem tools -</p> <h2>SYNOPSIS</h2>
<pre><code>kw drm [--local | --remote [&lt;remote&gt;:&lt;port&gt;]]
[--load-module=&lt;module&gt;[:&lt;param1&gt;,...][;&lt;module&gt;:...] |
--unload-module=&lt;module&gt;[;&lt;module&gt;;...] |
--gui-on | --gui-off | --conn-available | --modes | --verbose]</code></pre><h2>DESCRIPTION</h2>
<p>Linux kernel has multiple subsystems that expose operations via sysfs or provide mechanisms for userspace to interact with the driver. For this reason, kw offers some options that target some specific subsystems for providing facilities for users to interact with a particular subsystem. Currently, we only support drm.</p>
<p>This feature is responsible to deal with DRM features.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--local, --remote [&lt;remote&gt;:&lt;port&gt;]:</b></dt> 
<dd>This option specifies the target device for the drm action, it can be a remote or local machine. If these options are not explicitly passed via command line, <b>kw</b> is going to take the target set in the variable <i>default_deploy_target</i> (<b>deploy.config</b>) for identifying the target. It is important to highlight that the drm feature <b>does not support VM</b>.</dd> 
<dt><b>--load-module=&lt;module&gt;[:&lt;param1&gt;,...][;&lt;module&gt;:...]:</b></dt> 
<dd>Allow user to specify one or more modules to be load with or without parameters. If you want to indicate more than one module, you have to separate them using ';'. Additionally, if users wish to provide specific parameters for the target module, they have to use ':' and separate each parameter with ','. This option can be combined with <b>--gui-on</b>, <b>kw</b> will make sure that the target module will be load first and after that trigger the GUI.</dd> 
<dt><b>--unload-module=&lt;module&gt;[;&lt;module&gt;;...]:</b></dt> 
<dd>This option allows users to unload one or more DRM drivers. Users can provide a single module to be unloaded or a list separated by ';'. This command first disables the user interface and, after that, unloads the module.</dd> 
<dt><b>--gui-on:</b></dt> 
<dd>This option provides a mechanism for turn-on the GUI, by default it uses systemctl operation; however, users are free to add any specific command for activating their preferred GUI in the variable <i>gui_on</i> on the <b>kworkflow.config</b> file.</dd> 
<dt><b>--gui-off:</b></dt> 
<dd>Turn off the target GUI in the specified target, by default, it uses the systemctl operation but users can change this behavior by set <i>gui_off</i> with a specific command in the <b>kworkflow.config</b> file with the specific command.</dd> 
<dt><b>--gui-on-after-reboot:</b></dt> 
<dd>This option sets the GUI to turn on automatically after the next reboot. By default, it uses systemctl operation; however, users are free to add any specific command for activating their preferred GUI in the variable <i>gui_on_after_reboot</i> in the <b>kworkflow.config</b> file. Note: This change will take effect only after the system is rebooted. To enable the GUI immediately, use the --gui-on option.</dd> 
<dt><b>--gui-off-after-reboot:</b></dt> 
<dd>This option sets the GUI to turn off automatically after the next reboot. By default, it uses systemctl operation; however, users are free to add any specific command for deactivating their GUI in the variable <i>gui_off_after_reboot</i> in the <b>kworkflow.config</b> file. Note: This change will take effect only after the system is rebooted. To disable the GUI immediately, use the --gui-off option.</dd> 
<dt><b>--conn-available:</b></dt> 
<dd>Show all connectors available in the target machine. The ones marked with '*' are enabled.</dd> 
<dt><b>--modes:</b></dt> 
<dd>Show all available modes per card.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>If you are working with DRM drivers, you can take advantage of load and unload commands combined with GUI control commands. For example:</p> 
<pre>kw drm --load-module='amdgpu' --gui-on # Load a driver and trigger the user GUI
kw drm --unload-module='amdgpu' # Turn off user GUI and unload the driver
</pre>
<p><b>Note:</b></p> <p>You have to wait for the sshd to become ready.</p>

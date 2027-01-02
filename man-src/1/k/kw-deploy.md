---
title: "kw-deploy(1)"
name: "kw-deploy"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-deploy/"
description: "kw-deploy – Deploy kernel -"
---

<p>kw-deploy - Deploy kernel -</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b><i>kw</i> (<i>d</i> | <i>deploy</i>) [--remote &lt;remote&gt;:&lt;port&gt; | --local]</b></dt> 
<dd>[--setup] [-r | --reboot] [--no-reboot] [-m | --modules] [-s | --ls-line] [-l | --list] [-a | --list-all] [(-u | --uninstall) [&lt;kernel-name&gt;[,...]]] [-f --force] [--alert=(s | v | (sv | vs) | n)] [-p | --create-package] [(-F | --from-package) &lt;kw-package-path&gt;]</dd>
</dl><h2>DESCRIPTION</h2>
<p>If you are in a kernel directory, this command will try to install the current kernel version in your target machine (remote, host, and VM). If you want to install a kernel version in a remote machine, the following steps will be executed:</p> <dl> 
<dt>1.</dt> 
<dd>Prepare a local directory with all the required files;</dd> 
<dt>2.</dt> 
<dd>Send all the files to the target machine; and</dd> 
<dt>3.</dt> 
<dd>Execute the operations that will update the target machine.</dd>
</dl><p>You can specify the deploy target via command line by using the flag <b>--remote &lt;remote&gt;:&lt;port&gt;</b> (e.g., <b>--remote 172.16.254.1:22</b>); however, if you plan on deploying to the same remote frequently can benefit from using the <b>kw remote</b> feature to save the SSH information in a configuration file used by kw, for example:</p> 
<pre>kw remote --add origin root@172.16.254.1
</pre>
<p>For more information, check <b>kw remote --help</b></p>
<p>If you want to install a new kernel version in your host machine, you can use the flag <b>--local</b>; you will need to use your root password.</p>
<p>Another typical operation when deploying a new kernel to a test machine is rebooting after the update. You can add the <b>--reboot</b> flag to a command to explicitly make <b>kw</b> reboot the machine afterwards, or you can set this to always happen by modifying <b>reboot_after_deploy</b> flag in <b>deploy.config</b> with:</p> 
<pre>kw config deploy.reboot_after_deploy yes
</pre>
<p>This can be used with conjunction the</p>
<pre>:ref:`build&lt;build-doc&gt;`</pre><p><br/> command by invoking <b>kw bd</b>.</p><dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 52)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl> <h2>OPTIONS</h2> <dl> 
<dt><b>--remote &lt;remote&gt;:&lt;port&gt;:</b></dt> 
<dd>Deploy the Kernel image and modules to a machine in the network.</dd> 
<dt><b>--local:</b></dt> 
<dd>Deploy the Kernel image and modules in the host machine, you will need root access. <b>kw deploy --local</b> should not be executed with sudo or root.</dd> 
<dt><b>-r, --reboot:</b></dt> 
<dd>Reboot machine after deploy.</dd> 
<dt><b>--no-reboot:</b></dt> 
<dd>Do not reboot machine after deploy.</dd> 
<dt><b>--setup:</b></dt> 
<dd>This command runs a basic setup in the target machine, including installing packages and preparing the distro for the deploy.</dd> 
<dt><b>-m, --modules:</b></dt> 
<dd>Only install/update modules.</dd> 
<dt><b>-l, --list:</b></dt> 
<dd>List available kernels in a single column the target.</dd> 
<dt><b>-a, --list-all:</b></dt> 
<dd>List all available kernels, including the ones not installed by kw.</dd> 
<dt><b>-s, --ls-line:</b></dt> 
<dd>List available kernels separated by comma.</dd> 
<dt><b>-u (&lt;kernel-name&gt; | regex:&lt;pattern&gt;)[,...], --uninstall [(&lt;kernel-name&gt; | regex:&lt;pattern&gt;)[,...]]:</b></dt> 
<dd>Remove a single kernel or multiple kernels; for removing multiple kernels it is necessary to separate them with comma. A regex pattern can also be passed as input, prefixed with 'regex:'. If no kernel name is provided, remove the first kernel managed by kw it encounters.</dd> 
<dt><b>-f, --force:</b></dt> 
<dd>Remove kernels even if they were not installed by kw (only valid with --uninstall or -u). Trying to remove a kernel not directly managed by kw can lead to system failures, and it is not recommended; only use it if you are sure about what you are doing.</dd> 
<dt><b>-p, --create-package:</b></dt> 
<dd>It is possible to create a kw package that can be shared with other users and deployed with kw. This option instructs kw to just generate the package without deploying it; notice that the package will be available in the current folder.</dd> 
<dt><b>-F, --from-package:</b></dt> 
<dd>You can use this option to deploy a custom kernel from kw package.</dd> 
<dt><b>--alert=(s | v | (sv | vs) | n):</b></dt> 

</dl> <dl> 
<dt><b>Defines the alert behaviour upon the command completion.</b></dt> 
<dd> <pre><b>s</b> enables sound notification.
<b>v</b> enables visual notification.
<b>sv</b> or <b>vs</b> enables both.
<b>n</b> (or any other option) disables notifications (this is the default).</pre>  </dd>
</dl>
<p><b>Note:</b></p> <p><b>Only run commands related to VM after you turn it off</b>. Under the hood, it executes the mount operation, followed by <b>make modules_install</b> with a specific target, and finally umounts the QEMU image.</p><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>First, if you are working in a specific kernel module, and if you want to install your recent changes in your local machine you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw d --local --modules
</pre>
<p>For building and installing a new module version based on the current kernel version, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw bd
</pre>
<p>Now, let's say that you set up your configuration file to deploy your new kernel to a machine reachable via ssh. You can run the following command in order to prepare your target machine to receive your new kernel via <i>kw d</i>:</p> 
<pre>kw deploy --setup
</pre>
<p>Alternatively, you can just run <i>kw d</i> directly; the standard behavior will automatically run the setup operation in your first deploy.</p>
<p>Suppose that you want to share a specific kernel with someone else for validation; you can generate a kw package with:</p> 
<pre>kw deploy --create-package
</pre>
<p>The above command will create a *.kw.tar package file that can be shared with any other kw user. If you want to install a custom kernel from this package, you can use:</p> 
<pre>kw deploy --from-package 5.19.0-THIS-IS-AN-EXAMPLE+.kw.tar
</pre>
<p>Below are examples of how to use <i>kw deploy --uninstall</i>:</p> <dl> 
<dt>1.</dt> 
<dd>Full kernel name argument</dd>
</dl><p>kw deploy --uninstall 'kernel1'</p><dl> 
<dt>2.</dt> 
<dd>Regular expression argument</dd>
</dl><p>kw deploy --uninstall 'regex:kernel.*'</p><dl> 
<dt>3.</dt> 
<dd>Comma-separated list of full kernel names and regular expressions</dd>
</dl><p>kw deploy --uninstall 'regex:kernel[1-3],kernel4,regex:kernel[5-6]'</p><dl> 
<dt>4.</dt> 
<dd>Removes the first kernel managed by kw:</dd>
</dl><p>kw deploy --uninstall</p>

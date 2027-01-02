---
title: "kw-kernel-config-manager(1)"
name: "kw-kernel-config-manager"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-kernel-config-manager/"
description: "kw-kernel-config-manager – Kernel config file manager -"
---

<p>kw-kernel-config-manager - Kernel config file manager -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (k | kernel-config-manager) [(-s | --save) &lt;name&gt; [(-d | --description) &lt;description&gt;] [-f | --force]]
kw (k | kernel-config-manager) [-l | --list]
kw (k | kernel-config-manager) [--fetch [(-o | --output) &lt;filename&gt;] [-f | --force] [--optimize] [--remote [&lt;remote&gt;:&lt;port&gt;]]]:
kw (k | kernel-config-manager) [--get &lt;name&gt; [-f | --force]]
kw (k | kernel-config-manager) [(-r | --remove) &lt;name&gt; [-f | --force]]
kw (k | kernel-config-manager) [--verbose]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kernel-config-manager</b> command manages different versions of the project's <b>.config</b> file. It provides the save, load, remove, and list operations of such files. By default, if the user does not provide any parameter, the kernel-config-manager will list all configs under <b>kw</b>'s management.</p>
<p><b>Note:</b></p> <p>This feature has interoperability with the kw env feature.</p><h2>OPTIONS</h2> <dl> 
<dt><b>--save &lt;name&gt; [-d &lt;description&gt;] [-f | --force]:</b></dt> 
<dd>The save option creates a snapshot of the <b>.config</b> file in the current folder in <b>kw</b>'s management system under the specified <i>&lt;name&gt;</i>. Additionally, users can add a description by using the <b>-d</b> flag. Finally, if the user tries to add another config with a name that's already being managed, <b>kw</b> will issue a warning; <b>-f</b> will suppress such a warning.</dd> 
<dt><b>-l, --list:</b></dt> 
<dd>Lists all the <b>.config</b> file versions available. This is also the default behavior when no option is specified.</dd> 
<dt><b>--get &lt;name&gt; [-f | --force]:</b></dt> 
<dd>Get a copy of the config file with the provided <i>&lt;name&gt;</i> in the current directory. As this operation overwrites the current <b>.config</b> file a warning is shown; <b>-f</b> will suppress such a warning and carry on any destructive operations.</dd> 
<dt><b>-r &lt;name&gt; [-f | --force], --remove &lt;name&gt; [-f | --force]:</b></dt> 
<dd>Remove config labeled with <i>&lt;name&gt;</i> from <b>kw</b>'s management system. As this operation removes a <b>.config</b> file from kw management a warning is shown; <b>-f</b> will suppress such a warning and carry on any destructive operations.</dd> 
<dt><b>--fetch [(-o | --output) &lt;filename&gt;] [-f | --force] [--optimize] [--remote [&lt;remote&gt;:&lt;port&gt;]]:</b></dt> 
<dd>Fetches a <b>.config</b> file from a target machine to your current directory. If another config is found in this directory, then <b>kw</b> will ask you whether you want to replace it or not; <b>-f</b> will suppress such a warning and carry on any destructive operations. <b>--output</b> allows you to specify the config file name, and <b>--optimize</b> will run <i>make localmodconfig</i> in order to generate a config that's optimized for the target machine.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>In case you want <b>kw</b> to save your current <b>.config</b> file, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw k --save my_current_config
</pre>
<p>You can see the config's file maintained by <b>kw</b> with:</p> 
<pre>kw k --list
</pre>
<p>If you want to fetch a config from a remote machine (available at <b>localhost:2222</b>) as root, you can run:</p> 
<pre>kw kernel-config-manager --fetch --remote root@localhost:2222
</pre>

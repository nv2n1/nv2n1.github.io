---
title: "kw-init(1)"
name: "kw-init"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-init/"
description: "kw-init – Create kw basic config files -"
---

<p>kw-init - Create kw basic config files -</p> <h2>SYNOPSIS</h2>
<pre><code>kw init [--verbose] [--template[=name]]
kw init [--verbose] [--arch &lt;name&gt;][--remote &lt;user&gt;@&lt;ip&gt;:&lt;port&gt;][--target &lt;target&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates a <b>.kw</b> folder containing default configuration files in the current kernel directory. The primary reason for running <b>kw init</b> is to pick up freshly created config files.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--template[=name]:</b></dt> 
<dd>kw supports some pre-defined configurations for specific targets, and users can select them using the template parameter. If the user does not provide any input, kw will show all the available templates, and the user just needs to pick one. If the user provides the template name, kw will use it for creating the local config file.</dd> 
<dt><b>--arch &lt;arch&gt;:</b></dt> 
<dd>Set the variable <i>arch</i> from the newly created <b>build.config</b> file. Before actually changing it, this option checks if <i>&lt;arch&gt;</i> is a valid architecture found in the <b>arch</b> folder from the kernel directory.</dd> 
<dt><b>--remote &lt;user&gt;@&lt;ip&gt;:&lt;port&gt;:</b></dt> 
<dd>Set the variables <i>ssh_user</i>, <i>ssh_ip</i>, and <i>ssh_port</i> to <i>&lt;user&gt;</i>, <i>&lt;ip&gt;</i>, and <i>&lt;port&gt;</i>, respectively.</dd> 
<dt><b>--target &lt;target&gt;:</b></dt> 
<dd>Set the variable <i>default_deploy_target</i> from <b>deploy.config</b> to <i>&lt;target&gt;</i>, which can be local or remote.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode allows the user to see the commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>For these examples, we suppose that the kernel directory is your current directory.</p>
<p>For initializing a <b>build.config</b> with <i>arch</i> set to arm, use:</p> 
<pre>kw init --arch arm
</pre>
<p>To initialize <b>build.config</b> with <i>arch</i> set to x86 and a <b>kworkflow.config</b> with <i>ssh_user</i> set to john, <i>ssh_ip</i> set to localhost, and <i>ssh_port</i> set to 2222, run:</p> 
<pre>kw init --arch x86 --remote john@localhost:2222
</pre>
<p>For initializing a <b>build.config</b> with <i>arch</i> set to arm64, a <b>deploy.config</b> with <i>target</i> set to remote and a <b>kworkflow.config</b> with <i>ssh_user</i> mary, <i>ssh_ip</i> localhost, and <i>ssh_port</i> 1234, run:</p> 
<pre>kw init --arch arm64 --remote mary@localhost:1234 --target remote
</pre>
<p>Kw provides some default templates that can be useful for the first setup. Users can see and interactively select the target option by using:</p> 
<pre>kw init --template
</pre>
<p>Alternatively, if the user knows which template they want to use:</p> 
<pre>kw init --template=rpi4-and-5-raspbian-64-cross-x86-arm
</pre>
<p>Keep in mind that you are still able to combine other parameters with the template feature, for example:</p> 
<pre>kw init --template=rpi4-and-5-raspbian-64-cross-x86-arm --remote mary@localhost:1234 --target remote
</pre>

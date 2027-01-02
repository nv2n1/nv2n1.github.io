---
title: "kw(1)"
name: "kw"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw/"
description: "kw – Inglorious kernel developer workflow tool -"
---

<p>kw - Inglorious kernel developer workflow tool -</p> <h2>SYNOPSIS</h2>
<pre><code>kw &lt;command&gt; [&lt;option&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>kw</b> mission is: reduce the overhead related with infrastructure project setup in projects that have a similar workflow to the Linux Kernel. It can (and should) be customized by editing its various configuration files (preferably through the <b>kw config</b> command).</p> <h2>COMMANDS</h2>
<p><b>kw</b> offers several subcommands catering to different audiences and targeting different functionality groups. Most subcommands have sane defaults.</p> <h3>COMMANDS FOR DEPLOY NEW KERNEL IMAGE AND MODULE</h3>
<p>When we develop for Linux Kernel, we continuously want to install or update the current version of the Kernel image or modules, and these tasks may require several steps to be accomplished. For this reason, <b>kw</b> provides a command named <b>deploy</b> that attempts to handle all the complexity related to the new Kernel installation. It is essential to highlight that we try to support two different types of deploy: <i>local</i> and <i>remote</i>. When you want to update your host machine, you can use the <i>local</i> option. Also, we provide the <i>remote</i> option, which is much more flexible since it uses network; notice that this approach is the most generic one because you can use it for <i>vm</i> and <i>local</i>.</p> 
<pre>:ref:`kw-deploy&lt;deploy-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 43)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>COMMANDS FOR WORKING WITH CODE</h3>
<p>Projects that have a similar workflow to the Linux Kernel usually have a set of tools that simplify part of the tasks related with the code. This section describes some of the key features supported by <b>kw</b> to help with code.</p> <pre>:ref:`kw-build&lt;build-doc&gt;`</pre>

<pre>:ref:`kw-codestyle&lt;codestyle-doc&gt;`</pre>

<pre>:ref:`kw-explore&lt;explore-doc&gt;`</pre>

<pre>:ref:`kw-maintainers&lt;maintainers-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 51)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 52)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 53)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 54)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>SUBSYSTEM COMMANDS</h3>
<p>Linux kernel has multiple subsystems that expose operations via sysfs or provide mechanisms for userspace to interact with the driver. For this reason, kw offers some options that target some specific subsystems for providing facilities for users to interact with a particular subsystem. Currently, we only support drm.</p> 
<pre>:ref:`kw-drm&lt;drm-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 64)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>COMMAND TO DEBUG THE LINUX KERNEL</h3>
<p>Linux kernel provides multiple mechanisms for debugging; in particular, kw tries to simplify the debug process for three of them: events, ftrace, and dmesg. All the debug options are intended to support remote and local targets.</p> 
<pre>:ref:`kw-debug&lt;debug-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 73)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>COMMAND TO INTERACT WITH THE PUBLIC MAILING LISTS</h3>
<p>Some projects, like the Linux kernel, are collaboratively developed using public mailing lists. kw has a feature that provides a friendly UI to these lists and integrates other kw features to allow a unified kernel development with a focus on patch-reviewing.</p> 
<pre>:ref:`kw-patch-hub&lt;patch-hub-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 83)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>OTHER COMMANDS</h3>
<p>This section describes a tool available in <b>kw</b> to help developers keep track of configuration files and other features provided by <b>kw</b> that do not fit in the previous sections.</p> <pre>:ref:`kw-config&lt;config-doc&gt;`</pre>

<pre>:ref:`kw-backup&lt;backup-doc&gt;`</pre>

<pre>:ref:`kw-init&lt;init-doc&gt;`</pre>

<pre>:ref:`kw-device&lt;device-doc&gt;`</pre>

<pre>:ref:`kw-ssh&lt;ssh-doc&gt;`</pre>

<pre>:ref:`kw-kernel-config-manager&lt;kernel-config-manager-doc&gt;`</pre>

<pre>:ref:`kw-diff&lt;diff-doc&gt;`</pre>

<pre>:ref:`kw-report&lt;report-doc&gt;`</pre>

<pre>:ref:`kw-pomodoro&lt;pomodoro-doc&gt;`</pre>

<pre>:ref:`kw-send-patch&lt;send-patch-doc&gt;`</pre>

<pre>:ref:`kw-self-update&lt;self-update-doc&gt;`</pre>

<dl> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 91)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 92)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 93)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 94)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 95)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 96)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 97)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 98)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 99)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 100)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd> 
<dt>System Message: ERROR/3 (&lt;stdin&gt;:, line 101)</dt> 
<dd>Unknown interpreted text role &quot;ref&quot;.</dd>
</dl>
<h3>clear-cache</h3>
<p>Clean all files generated by kw.</p> <h3>h, help</h3>
<p>Show basic help.</p> <h3>version, --version, -v</h3>
<p>Show kworkflow version.</p> <h2>EXAMPLES</h2>
<p>For these examples, we assume that the relevant fields in your configuration files (located by default in <b>.kw/</b>) have already been setup. We recommend the use of <b>kw config</b> for managing your local and global configurations.</p>
<p>First, if you are working in a specific kernel module, and if you want to install your recent changes in your local machine you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw d --local --modules
</pre>
<p>For building and installing a new module version based on the current kernel version, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw bd
</pre>
<p>For checking the code style:</p> 
<pre>cd &lt;kernel-path&gt;
kw c drivers/iio/dummy/
kw c drivers/iio/dummy/iio_simple_dummy.c
</pre>
<p>If you want to check the maintainers:</p> 
<pre>cd &lt;kernel-path&gt;
kw m drivers/iio/dummy/iio_simple_dummy.c
</pre>
<p>In case you want that kw saves your current .config file, you can use:</p> 
<pre>cd &lt;kernel-path&gt;
kw k --save my_current_config
</pre>
<p>You can see the config's file maintained by kw with:</p> 
<pre>kw k --list
</pre>
<p>You can turn on your VM with:</p> 
<pre>kw u
</pre>
<p>After you start your VM you can ssh into it with:</p> 
<pre>kw s -c=&quot;dmesg -wH&quot;
kw s
</pre>
<p>You can see data related to your kw usage by using the <b>--statistics</b> flag on the report option, see some examples below:</p> 
<pre>kw report --statistics --day
kw report --statistics --week
kw report --statistics --month
kw report --statistics --year
</pre>
<p>You can also request a specific day, week, month, or year. For example:</p> 
<pre>kw report --statistics --day=2020/05/12
kw report --statistics --week=2020/02/29
kw report --statistics --month=2020/04
kw report --statistics --year=1984
</pre>
<p>If you are working with DRM drivers, you can take advantage of load and unload commands combined with GUI control commands. For example:</p> 
<pre>kw drm --load-module='amdgpu' --gui-on # Load a driver and trigger the user GUI
kw drm --unload-module='amdgpu' # Turn off user GUI and unload the driver
</pre>
<p>If you need to debug an issue based on event values, you can try the debug options. For example:</p> 
<pre>kw debug --list # Show all events debug available in the target
kw debug --list --event=&quot;amdgpu_dm&quot; # Show all events available under amdgpu_dm
kw debug --event='amdgpu_dm:amdgpu_dm_dce_clocks_state[sclk_khz &gt; 0]' # Enable amdgpu_dm_dce_clocks_state event and filter by sclk_khz &gt; 0
kw debug --disable --event='amdgpu_dm:amdgpu_dm_dce_clocks_state' # Disable amdgpu_dm_dce_clocks_state events
kw debug --event='amdgpu_dm:amdgpu_dm_dce_clocks_state' --history # Save each debug in a separated set of files
kw debug --event='amdgpu_dm:amdgpu_dm_dce_clocks_state' --follow # Wait for new event message
kw debug --event='amdgpu_dm:amdgpu_dm_dce_clocks_state' --cmd=&quot;export DISPLAY=:0.0 &amp;&amp; xrandr --props&quot; # Enable amdgpu_dm_dce_clocks_state, run &quot;export DISPLAY=:0.0 &amp;&amp; xrandr --props&quot;, collect logs, and disable events
</pre>
<p><b>Note:</b></p> <p>You have to wait for the sshd to become ready.</p><h2>Author</h2>
<p>Rodrigo Siqueira &lt;rodrigosiqueiramelo@gmail.com&gt;, Matheus Tavares &lt;matheus.bernardino@usp.br&gt;</p> <h2>Copyright</h2>
<p>GPLv2+</p>

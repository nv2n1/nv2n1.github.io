---
title: "systemd-getty-generator(8)"
name: "systemd-getty-generator"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-getty-generator/"
description: "systemd-getty-generator – Generator for enabling getty instances on the console"
---

<p>systemd-getty-generator – Generator for enabling getty instances on the console</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/systemd/system-generators/systemd-getty-generator</code></pre><h2>DESCRIPTION</h2>
<p>systemd-getty-generator is a generator that automatically instantiates serial-getty@.service on the kernel consoles, if they can function as ttys and are not provided by the virtual console subsystem. It will also instantiate serial-getty@.service instances for virtualizer consoles, if execution in a virtualized environment is detected. If execution in a container environment is detected, it will instead enable console-getty.service for /dev/console, and container-getty@.service instances for additional container pseudo TTYs as requested by the container manager (see <b>Container Interface</b>[1]). This should ensure that the user is shown a login prompt at the right place, regardless of which environment the system is started in. For example, it is sufficient to redirect the kernel console with a kernel command line argument such as <i>console=</i> to get both kernel messages and a getty prompt on a serial TTY. See <b>The kernel's command-line parameters</b>[2] for more information on the <i>console=</i> kernel parameter.</p>
<p>systemd-getty-generator implements <b>systemd.generator</b>(7).</p>
<p>Further information about configuration of gettys can be found in <b>systemd for Administrators, Part XVI: Gettys on Serial Consoles (and Elsewhere)</b>[3].</p> <h2>KERNEL COMMAND LINE</h2>
<p>systemd-getty-generator understands the following <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7) parameters:</p>
<p><i>systemd.getty_auto=</i></p>
<p>This kernel command line option may be used to control the execution mode of the generator. Takes an optional boolean argument. Since v258, this also takes comma-separated list of special values: &quot;credential&quot;, &quot;container&quot;, &quot;console&quot;, and &quot;builtin&quot;.</p><p>When &quot;credential&quot; is specified, the two credentials <i>getty.ttys.serial</i> and <i>getty.ttys.container</i> will be parsed. See System Credentials section below for more details.</p>
<p>When &quot;container&quot; is specified, console-getty.service and container-getty@.service will be enabled when the system is running in a container. This option will be ignored when the system is not in a container.</p>
<p>When &quot;console&quot; is specified, serial-getty@.service for active kernel consoles will be enabled. This option will be ignored when the system is running in a container.</p>
<p>When &quot;builtins&quot; is specified, serial-getty@.service for available virtualizer consoles will be enabled. This option will be ignored when the system is running in a container.</p>
<p>When yes, the above four options will be enabled. When no, all options are disabled and no service will be enabled. When the kernel command line option is specified without an argument, defaults to yes. The generator is enabled by default, and a false value may be used to disable it.</p>
<p>Added in version 250.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_GETTY_AUTO</i></p>
<p>This environment variable may be used to control the execution mode of the generator. Takes the same value as <i>systemd.getty_auto=</i> kernel command line option.</p><p>Added in version 250.</p> <h2>SYSTEM CREDENTIALS</h2>
<p><i>getty.auto</i></p>
<p>The system credential may be used to control the execution mode of the generator. Takes the same value as <i>systemd.getty_auto=</i> kernel command line option.</p><p>Added in version 258.</p> <p><i>getty.ttys.serial</i>, <i>getty.ttys.container</i></p>
<p>These system credentials may be used to spawn additional login prompts on selected TTYs. The two credentials should contain a newline-separated list of TTY names to spawn instances of serial-getty@.service (in case of <i>getty.ttys.serial</i>) and container-getty@.service (in case of <i>getty.ttys.container</i>) on. Any lines starting with a &quot;#&quot; will be ignored.</p><p>Added in version 254.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b>systemd.system-credentials</b>(7), <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Container <br/> Interface</dd>
</dl>
<p>https://systemd.io/CONTAINER_INTERFACE</p>
<dl> 
<dt> 2.</dt> 
<dd>The kernel's command-line parameters</dd>
</dl>
<p>https://docs.kernel.org/admin-guide/kernel-parameters.html</p>
<dl> 
<dt> 3.</dt> 
<dd>systemd for Administrators, Part XVI: Gettys on Serial Consoles (and Elsewhere)</dd>
</dl>
<p>https://0pointer.de/blog/projects/serial-console.html</p>

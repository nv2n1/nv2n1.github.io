---
title: "staprun(8)"
name: "staprun"
section: "8"
letter: "s"
url: "/docs/linux/man/8-staprun/"
description: "staprun – systemtap runtime"
---

<p>staprun – systemtap runtime</p>
 <h2>SYNOPSIS</h2>
<pre><code>staprun [ OPTIONS ] MODULE [ MODULE-OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>staprun</i> program is the back-end of the Systemtap tool. It expects a kernel module produced by the front-end <i>stap</i> tool.</p>
<p>Splitting the systemtap tool into a front-end and a back-end allows a user to compile a systemtap script on a development machine that has the kernel development tools (needed to compile the script) and then transfer the resulting kernel module to a production machine that doesn't have any development tools installed.</p>
<p>Please refer to stappaths (7) for the version number, or run rpm -q systemtap (fedora/red hat) apt-get -v systemtap (ubuntu)</p>
 <h2>OPTIONS</h2>
<p>The <i>staprun</i> program supports the following options. Any other option prints a list of supported options.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. The level of verbosity is also set in the <i>SYSTEMTAP_VERBOSE</i> environment variable.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Suppress warnings from the script.</dd> 
<dt><b>-u</b></dt> 
<dd>Load the uprobes.ko module.</dd> 
<dt><b>-c CMD</b></dt> 
<dd>Command CMD will be run and the <i>staprun</i> program will exit when CMD does. The '_stp_target' variable will contain the pid for CMD.</dd> 
<dt><b>-x PID</b></dt> 
<dd>The '_stp_target' variable will be set to PID.</dd> 
<dt><b>-N PID</b></dt> 
<dd>Sets the '_stp_namespaces_pid' variable to PID.</dd> 
<dt><b>-o FILE</b></dt> 
<dd>Send output to FILE. If the module uses bulk mode, the output will be in percpu files FILE_x(FILE_cpux in background and bulk mode) where 'x' is the cpu number. This supports <a href="/docs/linux/man/3-strftime/">strftime</a>(3) formats for FILE.</dd> 
<dt><b>-b BUFFER_SIZE</b></dt> 
<dd>The systemtap module will specify a buffer size. Setting one here will override that value. The value should be an integer between 1 and 4095 which be assumed to be the buffer size in MB. That value will be per-cpu if bulk mode is used.</dd> 
<dt><b>-L</b></dt> 
<dd>Load module and start probes, then detach from the module leaving the probes running. The module can be attached to later by using the <b>-A</b> option.</dd> 
<dt><b>-A</b></dt> 
<dd>Attach to loaded systemtap module.</dd> 
<dt><b>-C WHEN</b></dt> 
<dd>Control coloring of error messages. WHEN must be either &quot;never&quot;, &quot;always&quot;, or &quot;auto&quot; (i.e. enable only if at a terminal). If the option is missing, then &quot;auto&quot; is assumed. Colors can be modified using the SYSTEMTAP_COLORS environment variable. See the <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1) manual page for more information on syntax and behaviour.</dd> 
<dt><b>-M INTERVAL</b></dt> 
<dd>Enable monitor mode with INTERVAL seconds between updates.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete a module. Only detached or unused modules the user has permission to access will be deleted. Use &quot;*&quot; (quoted) to delete all unused modules.</dd> 
<dt><b>-D</b></dt> 
<dd>Run staprun in background as a daemon and show it's pid.</dd> 
<dt><b>-R</b></dt> 
<dd>Rename the module to a unique name before inserting it.</dd> 
<dt><b>-r N:URI</b></dt> 
<dd>Pass the given number and URI data to the tapset functions remote_id() and remote_uri().</dd> 
<dt><b>-S</b><i> size[,N]</i></dt> 
<dd>Sets the maximum size of output file and the maximum number of output files. If the size of output file will exceed <b>size</b> megabytes, systemtap switches output file to the next file. And if the number of output files exceed <b>N</b> , systemtap removes the oldest output file. You can omit the second argument.</dd> 
<dt><b>-T timeout</b></dt> 
<dd>Sets maximum time reader thread will wait before dumping trace buffer. Value is in ms, default is 200ms. Setting this to a high value decreases number of stapio wake-ups, allowing deeper sleep for embedded platforms. But it impacts interactivity on terminal as traces are dumped less often in case of low throughput. There is no interactivity or performance impact for high throughput as trace is dumped when buffer is full, before this timeout expires.</dd> 
<dt><b>var1=val</b></dt> 
<dd>Sets the value of global variable var1 to val. Global variables contained within a module are treated as module options and can be set from the staprun command line.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p><b>MODULE</b> is either a module path or a module name. If it is a module name, the module will be looked for in the following directory (where 'VERSION' is the output of &quot;uname -r&quot;):</p>
<dl> 
 
<dd>/lib/modules/VERSION/systemtap</dd>
</dl>
<p>Any additional arguments on the command line are passed to the module. One use of these additional module arguments is to set the value of global variables declared within the module.</p>
<p> $ stap -p4 -m mod1 -e 'global var1=&quot;foo&quot;; probe begin{printf(&quot;%s\n&quot;, var1); exit()}' <br/>
</p>
<p>Running this with an additional module argument:</p>
<p> $ staprun mod1.ko var1=&quot;HelloWorld&quot; <br/> HelloWorld</p>
<p>Spaces and exclamation marks currently cannot be passed into global variables this way.</p>
 <h2>EXAMPLES</h2>
<p>See the <i>stapex</i>(3stap) manual page for a collection of sample scripts.</p>
<p>Here is a very basic example of how to use <i>staprun.</i> First, use <i>stap</i> to compile a script. The <i>stap</i> program will report the pathname to the resulting module.</p>
<p> $ stap -p4 -e 'probe begin { printf(&quot;Hello World!\n&quot;); exit() }' <br/> /home/user/.systemtap/cache/85/stap_8553d83f78c_265.ko</p>
<p>Run <i>staprun</i> with the pathname to the module as an argument.</p>
<p> $ staprun /home/user/.systemtap/cache/85/stap_8553d83f78c_265.ko <br/> Hello World!</p> <h2>MODULE DETACHING AND ATTACHING</h2>
<p>After the <i>staprun</i> program installs a Systemtap kernel module, users can detach from the kernel module and reattach to it later. The <b>-L</b> option loads the module and automatically detaches. Users can also detach from the kernel module interactively by sending the SIGQUIT signal from the keyboard (typically by typing Ctrl-\).</p>
<p>To reattach to a kernel module, the <i>staprun</i> <b>-A</b> option would be used.</p>
 <h2>FILE SWITCHING BY SIGNAL</h2>
<p>After <i>staprun</i> launched the <i>stapio</i> program, users can command it to switch output file to next file when it outputs to file(s) (running staprun with <b>-o</b> option) by sending a <b>SIGUSR2</b> signal to the <i>stapio</i> process. When it receives SIGUSR2, it will switch output file to new file with suffix <i>.N</i> where N is the sequential number. For example,</p>
<p> $ staprun -o foo ...</p>
<p>outputs trace logs to <i>foo</i> and if it receives <b>SIGUSR2</b> signal, it switches output to <i>foo.1</i> file. And receiving <b>SIGUSR2</b> again, it switches to <i>foo.2</i> file.</p>
 <h2>SAFETY AND SECURITY</h2>
<p>Systemtap, in the default kernel-module runtime mode, is an administrative tool. It exposes kernel internal data structures and potentially private user information. See the <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1) manual page for additional information on safety and security.</p>
<p>To increase system security, users of systemtap must be root, or in the <i>stapusr</i> group in order to execute this setuid <i>staprun</i> program. A user may select a particular privilege level with the stap <i>--privilege=</i> option, which <i>staprun</i> will later enforce.</p>
<dl> 
<dt>stapdev</dt> 
<dd>Members of the <i>stapdev</i> group can write and load script modules with root-equivalent privileges, without particular security constraints. (Many safety constraints remain.)</dd> 
<dt>stapsys</dt> 
<dd>Members of the <i>stapsys</i> group have almost all the privileges of <i>stapdev</i>, except for guru mode constructs.</dd> 
<dt>stapusr</dt> 
<dd>Members only of the <i>stapusr</i> group may any-privileged modules placed into the /lib/modules/VERSION/systemtap by the system administrator.</dd> 
<dt>stapusr</dt> 
<dd>Members only of the <i>stapusr</i> group may also write and load low-privilege script modules, which are normally limited to manipulating their own processes (and not the kernel nor other users' processes).</dd>
</dl>
<p>Part of the privilege enforcement mechanism may require using a stap-server and administrative trust in its cryptographic signer; see the <i><a href="/docs/linux/man/8-stap-server/">stap-server</a></i>(8) manual page for a for more information.</p>

<p>On a kernel with FIPS mode enabled, staprun normally refuses to attempt to load systemtap-generated kernel modules. This is because on some kernels, this results in a panic. If your kernel includes corrections such as linux commit #002c77a48b47, then you can force staprun to attempt module loads anyway, by setting the <b>STAP_FIPS_OVERRIDE</b> environment variable to any value.</p>
 <h2>FILES</h2>
<dl> 
<dt>/lib/modules/VERSION/systemtap</dt> 
<dd>If MODULE is a module name, the module will be looked for in this directory. Users who are only in the <i>'stapusr'</i> group can install modules located in this directory. This directory must be owned by the root user and not be world writable.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap), <i><a href="/docs/linux/man/8-stap-server/">stap-server</a></i>(8), <i><a href="/docs/linux/man/8-stapdyn/">stapdyn</a></i>(8), <i>stapex</i>(3stap)</p>
 <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>, <b>&lt;systemtap@sourceware.org&gt;</b>.</p>

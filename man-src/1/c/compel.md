---
title: "compel(1)"
name: "compel"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compel/"
description: "NAME compel – Execute parasitic code within another process."
---

<p> <br/> <br/> <b>NAME</b> <br/> compel - Execute parasitic code within another process.</p>
<p> <br/> <br/> <b>SYNOPSIS</b></p>
<p><b>compel</b> <i>hgen</i> [<i>option</i> ...]</p>
<p><b>compel</b> <i>plugins</i> [<i>PLUGIN_NAME</i> ...]</p>
<p><b>compel</b> [<i>--compat</i>] <i>includes</i> | <i>cflags</i> | <i>ldflags</i></p>
<p><b>compel</b> [<i>--compat</i>] [<i>--static</i>] <i>libs</i></p>
<p> <br/> <br/> <b>DESCRIPTION</b></p>
<p><b>compel</b> is a utility to execute arbitrary code, also called parasite code, in the context of a foreign process. The parasitic code, once compiled with compel flags and packed, can be executed in the context of other tasks. Currently there is only one way to load the parasitic blob into victim task using libcompel.a, called c-header.</p>
<p> <br/> <br/> <b>ARGUMENTS</b></p>
<p> <br/> <br/> <b>Positional Arguments</b> <br/>
</p>
<p><b>hgen</b></p>
<p>create a header from the .po file, which is the parasite binary.</p>
<p><b>plugins</b></p>
<p>prints the plugins available.</p>
<p><b>ldflags</b></p>
<p>prints the ldflags available to compel during linking of parasite code.</p>
<p><b>cflags</b></p>
<p>prints the compel cflags to be used during compilation of parasitic code.</p>
<p><b>includes</b></p>
<p>prints list of standard include directories.</p>
<p><b>libs</b></p>
<p>prints list of static or dynamic libraries that compel can link with.</p>
<p> <br/> <br/> <b>OPTIONS</b> <br/>
</p>
<p><b>-f</b>, <b>--file</b> <i>FILE</i></p>
<p>Path to the binary file, <i>FILE</i>, which <b>compel</b> must turn into a header</p>
<p><b>-o</b>, <b>--output</b> <i>FILE</i></p>
<p>Path to the header file, <i>FILE</i>, where compel must write the resulting header.</p>
<p><b>-p</b>, <b>--prefix</b> <i>NAME</i></p>
<p>Specify prefix for var names</p>
<p><b>-l</b>, <b>--log-level</b> <i>NUM</i></p>
<p>Default log level of compel.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Prints usage and exits.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Prints version number of compel.</p>
<p> <br/> <br/> <b>SOURCE EXAMPLES</b></p>
<p> <br/> <br/> <b>Parasitic Code</b></p>
<p><b>#include &lt;compel/plugins/std.h&gt;</b></p>
<p><b>int parasite_trap_cmd(int cmd, void *args);</b> //gets called by compel_run_in_thread()</p>
<p><b>int parasite_daemon_cmd(int cmd, void *arg);</b> // gets called by compel_rpc_call() and compel_rpc_call_sync()</p>
<p><b>void parasite_cleanup(void);</b> //gets called on parasite unload by compel_cure()</p>
<p> <br/> <br/> <b>Infecting code</b></p>
<p>The parasitic code is compiled and converted to a header using <b>compel</b>, and included here.</p>
<p><b>#include &lt;compel/infect.h&gt;</b></p>
<p><b>#include &quot;parasite.h&quot;</b></p>
<p>Following steps are performed to infect the victim process:</p>

<p>•stop the task: <b>int compel_stop_task(int pid);</b></p>

<p>•prepare infection handler: <b>struct parasite_ctl *compel_prepare(int pid);</b></p>

<p>•execute system call: <b>int compel_syscall(ctl, int syscall_nr, long *ret, int arg ...);</b></p>

<p>•infect victim: <b>int compel_infect(ctl, nr_thread, size_of_args_area);</b></p>

<p>•cure the victim: <b>int compel_cure(ctl);</b> //ctl pointer is freed by this call</p>

<p>•Resume victim: <b>int compel_resume_task(pid, orig_state, state)</b> or <b>int compel_resume_task_sig(pid, orig_state, state, stop_signo).</b> //compel_resume_task_sig() could be used in case when victim is in stopped state. stop_signo could be read by calling compel_parse_stop_signo().</p>
<p><b>ctl</b> must be configured with blob information by calling <b>PREFIX_setup_c_header()</b>, with ctl as its argument. <b>PREFIX</b> is the argument given to <b>-p</b> when calling hgen, else it is deduced from file name.</p>
<p> <br/> <br/> <b>EXAMPLES</b></p>
<p>To generate a header file(.h) from a parasite binary file(.po) use:</p>
 <pre>    compel hgen -f parasite.po -o parasite.h</pre> <p><i>parasite.po</i> file is obtained by compiling the parasite source with compel flags and linking it with the compel plugins.</p>
<p> <br/> <br/> <b>AUTHOR</b></p>
<p>The CRIU team.</p>

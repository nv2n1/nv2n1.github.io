---
title: "bpftrace(8)"
name: "bpftrace"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpftrace/"
description: "bpftrace – a high-level tracing language"
---

<p>bpftrace – a high-level tracing language</p> <h2>SYNOPSIS</h2>
<p>bpftrace [OPTIONS] FILENAME bpftrace [OPTIONS] -e 'program code'</p><p>When FILENAME is "-", bpftrace will read program code from stdin.</p><p>A program will continue running until Ctrl-C is hit, or an exit function is called. When a program exits, all populated maps are printed (more details below).</p><h2>DESCRIPTION</h2>
<p>bpftrace is a high-level tracing language for Linux. bpftrace uses LLVM as a backend to compile scripts to eBPF-bytecode and makes use of libbpf and bcc for interacting with the Linux BPF subsystem, as well as existing Linux tracing capabilities.</p> <h2>EXAMPLES</h2>
<p>Trace processes calling sleep</p>

 <pre># bpftrace -e 'kprobe:do_nanosleep { printf(&quot;%d sleeping\n&quot;, pid); }'</pre> <p>Trace processes calling sleep while spawning sleep 5 as a child process</p>

 <pre># bpftrace -e 'kprobe:do_nanosleep { printf(&quot;%d sleeping\n&quot;, pid); }' -c 'sleep 5'</pre> <p>List all probes with &quot;sleep&quot; in their name</p>

 <pre># bpftrace -l '*sleep*'</pre> <p>List all the probes attached in the program</p>

 <pre># bpftrace -l -e 'kprobe:do_nanosleep { printf(&quot;%d sleeping\n&quot;, pid); }'</pre> <h2>OPTIONS</h2> <h3><b>-B</b> <i>MODE</i></h3>
<p>Set the output buffer mode (applies to terminal and file output -o).</p>
<p>Valid values are</p>
<p><b>none</b> No buffering. Each I/O is written as soon as possible
<br/>
<b>line</b> Data is written on the first newline or when the buffer is full. This is the default mode.
<br/>
<b>full</b> Data is written once the buffer is full.</p> <h3><b>-c</b> <i>COMMAND</i></h3>
<p>Run <i>COMMAND</i> as a child process. When the child terminates bpftrace will also terminate, as if 'exit()' had been called. If bpftrace terminates before the child process does the child process will be terminated with a SIGTERM. If used, 'USDT' probes will only be attached to the child process. To avoid a race condition when using 'USDTs', the child is stopped after 'execve' using '<a href="/docs/linux/man/2-ptrace/">ptrace</a>(2)' and continued when all 'USDT' probes are attached. The child process runs with the same privileges as bpftrace itself (usually root).</p>
<p>Unless otherwise specified, bpftrace does not perform any implicit filtering. Therefore, if you are only interested in events in <i>COMMAND</i>, you may want to filter based on the child PID. The child PID is available to programs as the 'cpid' builtin. For example, you could add the predicate /pid == cpid/ to probes with userspace context.</p> <h3><b>-d STAGE</b></h3>
<p>Enable debug mode. For more details see the Debug Output section.</p> <h3><b>--dry-run</b></h3>
<p>Terminate execution right after attaching all the probes. Useful for testing that the script can be parsed, loaded, and attached, without actually running it.</p> <h3><b>-e</b> <i>PROGRAM</i></h3>
<p>Execute <i>PROGRAM</i> instead of reading the program from a file or stdin.</p> <h3><b>-f</b> <i>FORMAT</i></h3>
<p>Set the output format.</p>
<p>Valid values are</p>
<p><b>json</b>
<br/>
<b>text</b></p>
<p>The JSON output is compatible with NDJSON and JSON Lines, meaning each line of the streamed output is a single blob of valid JSON.</p> <h3><b>-h, --help</b></h3>
<p>Print the help summary.</p> <h3><b>-I</b> <i>DIR</i></h3>
<p>Add the directory <i>DIR</i> to the search path for C headers. This option can be used multiple times. For more details see the Preprocessor Options section.</p> <h3><b>--include</b> <i>FILENAME</i></h3>
<p>Add <i>FILENAME</i> as an include for the pre-processor. This is equal to adding '#include <i>FILENAME</i>' at the top of the program. This option can be used multiple times. For more details see the Preprocessor Options section.</p> <h3><b>--info</b></h3>
<p>Print detailed information about features supported by the kernel and the bpftrace build.</p> <h3><b>-k</b></h3>
<p>This flag enables runtime warnings for errors from 'probe_read_*' and map lookup BPF helpers. When errors occur bpftrace will log an error containing the source location and the error code:</p>
 <pre>stdin:48-57: WARNING: Failed to probe_read_user_str: Bad address (-14)
u:lib.so:&quot;fn(char const*)&quot; { printf(&quot;arg0:%s\n&quot;, str(arg0));}
                                                 ~~~~~~~~~</pre> <h3><b>-l</b> [<i>SEARCH</i>|<i>FILENAME</i>]</h3>
<p>List all probes that match the <i>SEARCH</i> pattern. If the pattern is omitted all probes will be listed. This pattern supports wildcards in the same way that probes do. E.g. '-l kprobe:*file*' to list all 'kprobes' with 'file' in the name. This can be used with a program, which will list all probes in that program. For more details see the Listing Probes section.</p> <h3><b>--no-feature</b> <i>feature,feature,...</i></h3>
<p>Disable use of detected features, valid values are</p>
<p><b>uprobe_multi</b> to disable uprobe_multi link
<br/>
<b>kprobe_multi</b> to disable kprobe_multi link
<br/>
<b>kprobe_session</b> to disable automatic collapse of kprobe/kretprobe into kprobe session</p> <h3><b>--no-warnings</b></h3>
<p>Suppress all warning messages created by bpftrace.</p> <h3><b>--probe-filter</b> <i>REGEX</i></h3>
<p>Only attach and run probes whose name matches the regular expression <i>REGEX</i>. Probes that do not match are not loaded into the kernel. Special probes (BEGIN and END) are not affected by this filter. If no probes match, bpftrace exits with an error.</p> <h3><b>--traceable-functions</b> <i>FILENAME</i></h3>
<p>Specify the file containing the list of traceable kernel functions. If not set, bpftrace uses /sys/kernel/tracing/available_filter_functions, which depends on dynamic ftrace. The format is the same as in available_filter_functions: each line is either &quot;symbol&quot; or &quot;symbol [module]&quot;.</p> <h3><b>-o</b> <i>FILENAME</i></h3>
<p>Write bpftrace tracing output to <i>FILENAME</i> instead of stdout. This doesn’t include child process (<b>-c</b> option) output. Errors are still written to stderr.</p> <h3><b>-p</b> <i>PID</i></h3>
<p>Attach to the process with or filter actions by <i>PID</i>. If the process terminates, bpftrace will also terminate. When using USDT, uprobes, uretprobes, hardware, software, profile, interval, or watchpoint probes they will be attached to only this process. For all other probes, except begin/end, the pid will act like a predicate to filter out events not from that pid. For listing uprobes/uretprobes set the target to '*' and the process’s address space will be searched for the symbols.</p> <h3><b>-q</b></h3>
<p>Keep messages quiet.</p> <h3><b>--unsafe</b></h3>
<p>Some calls, like 'system', are marked as unsafe as they can have dangerous side effects ('system(&quot;rm -rf&quot;)') and are disabled by default. This flag allows their use.</p>
<p>In addition, it makes kprobe/kretprobe checks less restrictive. It can be used to probe functions that bpftrace reports as not traceable, but are supported if the kernel is configured to allow probing notrace functions.</p> <h3><b>--usdt-file-activation</b></h3>
<p>Activate usdt semaphores based on file path.</p> <h3><b>-V, --version</b></h3>
<p>Print bpftrace version information.</p> <h3><b>-v</b></h3>
<p>Enable verbose messages. For more details see the Verbose Output section.</p> <h3>Program Options</h3>
<p>You can also pass custom options to a bpftrace program/script itself via positional or named parameters. Positional parameters can be placed before or after a double dash but named parameters can ONLY come after a double dash; e.g.</p>
 <pre># bpftrace -e 'begin { print(($1, $2, getopt(&quot;aa&quot;, 1), getopt(&quot;bb&quot;))); }' p1 -- --aa=20 --bb p2
// (p1, p2, 20, true) is printed</pre> <p>or</p>
 <pre># bpftrace myscript.bt -- p1 --aa=20 --bb p2</pre> <p>In these examples there are two positional parameters (p1, p2) and two named parameters (aa, which is set to 20, and bb, which is set to true). Named program parameters require the = to set their value unless they are boolean parameters (like 'bb' above). Read about how to access positional and named parameters <i>here</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/language.md#command-line-parameters&gt;.</p> <h2>THE LANGUAGE</h2>
<p>Syntax, types, and concepts for bpftrace are <i>available here</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/language.md&gt;.</p> <h2>PROBES</h2>
<p>bpftrace supports various probe types which allow the user to attach BPF programs to different types of events. Each probe starts with a provider (e.g. kprobe) followed by a colon (:) separated list of options. The amount of options and their meaning depend on the provider. Optionally, the attachpoint specified can be prefixed by a user-provided name followed by equal sign (e.g. myname=kprobe:...); this is used for certain advanced features and is typically omitted. <i>Full list of probe types</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/language.md#probes&gt;.</p> <h2>STANDARD LIBRARY</h2>
<p>The standard library of all <i>builtins</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/stdlib.md#builtins&gt;, <i>functions</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/stdlib.md#functions&gt;, and <i>map functions</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/stdlib.md#map-functions&gt; is <i>available here</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/stdlib.md&gt;.</p> <h2>CONFIGURATION</h2> <h3>Config Variables</h3>
<p>Some behavior can only be controlled through config variables, which are <i>available here</i> &lt;https://github.com/bpftrace/bpftrace/blob/master/docs/language.md#config-variables&gt;. These can be set via the Config Block directly in a script (before any probes) or via their environment variable equivalent, which is upper case and includes the BPFTRACE_ prefix e.g. stack_mode's environment variable would be BPFTRACE_STACK_MODE.</p> <h3>Environment Variables</h3>
<p>These are not available as part of the standard set of Config Variables above and can only be set as environment variables.</p> <h3>BPFTRACE_BTF</h3>
<p>Default: None</p>
<p>The path to a BTF file. By default, bpftrace searches several locations to find a BTF file. See src/btf.cpp for the details.</p> <h3>BPFTRACE_KERNEL_BUILD</h3>
<p>Default: /lib/modules/$(uname -r)</p>
<p>Only used with BPFTRACE_KERNEL_SOURCE if it is out-of-tree Linux kernel build.</p> <h3>BPFTRACE_KERNEL_SOURCE</h3>
<p>Default: /lib/modules/$(uname -r)</p>
<p>bpftrace requires kernel headers for certain features, which are searched for in this directory.</p> <h3>BPFTRACE_VMLINUX</h3>
<p>Default: None</p>
<p>This specifies the vmlinux path used for kernel symbol resolution when attaching kprobe to offset. If this value is not given, bpftrace searches vmlinux from pre defined locations. See src/attached_probe.cpp:find_vmlinux() for details.</p> <h3>BPFTRACE_COLOR</h3>
<p>Default: auto</p>
<p>Colorize the bpftrace log output message. Valid values are auto, always and never.</p> <h2>OPTIONS EXPANDED</h2> <h3>Debug Output</h3>
<p>The -d STAGE option produces debug output. It prints the output of the bpftrace execution stage given by the <i>STAGE</i> argument. The option can be used multiple times (with different stage names) and the special value all prints the output of all the supported stages. The option also takes multiple stages in one invocation as comma separated values.</p>
<p>Note: This is primarily used for bpftrace developers.</p>
<p>The supported options are:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">ast</td> <td style="vertical-align: top;">Prints the Abstract Syntax Tree (AST) after every pass.</td> </tr> <tr> <td style="vertical-align: top;">codegen</td> <td style="vertical-align: top;">Prints the unoptimized LLVM IR as produced by CodegenLLVM.</td> </tr> <tr> <td style="vertical-align: top;">codegen-opt</td> <td style="vertical-align: top;">Prints the optimized LLVM IR, i.e. the code which will be compiled into BPF bytecode.</td> </tr> <tr> <td style="vertical-align: top;">dis</td> <td style="vertical-align: top;">Disassembles and prints out the generated bytecode that libbpf will see. Only available in debug builds.</td> </tr> <tr> <td style="vertical-align: top;">libbpf</td> <td style="vertical-align: top;">Captures and prints libbpf log for all libbpf operations that bpftrace uses.</td> </tr> <tr> <td style="vertical-align: top;">verifier</td> <td style="vertical-align: top;">Captures and prints the BPF verifier log.</td> </tr> <tr> <td style="vertical-align: top;">all</td> <td style="vertical-align: top;">Prints the output of all of the above stages.</td> </tr>
</table>
 <h3>Listing Probes</h3>
<p>Probe listing is the method to discover which probes are supported by the current system. Listing supports the same syntax as normal attachment does and alternatively can be combined with -e or filename args to see all the probes that a program would attach to.</p>
 <pre># bpftrace -l 'kprobe:*'
# bpftrace -l 't:syscalls:*openat*
# bpftrace -l 'kprobe:tcp*,trace
# bpftrace -l 'k:*socket*,tracepoint:syscalls:*tcp*'
# bpftrace -l -e 'tracepoint:xdp:mem_* { exit(); }'
# bpftrace -l my_script.bt
# bpftrace -lv 'enum cpu_usage_stat'</pre> <p>The verbose flag (-v) can be specified to inspect arguments (args) for providers that support it:</p>
 <pre># bpftrace -l 'fexit:tcp_reset,tracepoint:syscalls:sys_enter_openat' -v
fexit:tcp_reset
    struct sock * sk
    struct sk_buff * skb
tracepoint:syscalls:sys_enter_openat
    int __syscall_nr
    int dfd
    const char * filename
    int flags
    umode_t mode
# bpftrace -l 'uprobe:/bin/bash:rl_set_prompt' -v    # works only if /bin/bash has DWARF
uprobe:/bin/bash:rl_set_prompt
    const char *prompt
# bpftrace -lv 'struct css_task_iter'
struct css_task_iter {
        struct cgroup_subsys *ss;
        unsigned int flags;
        struct list_head *cset_pos;
        struct list_head *cset_head;
        struct list_head *tcset_pos;
        struct list_head *tcset_head;
        struct list_head *task_pos;
        struct list_head *cur_tasks_head;
        struct css_set *cur_cset;
        struct css_set *cur_dcset;
        struct task_struct *cur_task;
        struct list_head iters_node;
};</pre> <h3>Preprocessor Options</h3>
<p>The -I option can be used to add directories to the list of directories that bpftrace uses to look for headers. Can be defined multiple times.</p>
 <pre># cat program.bt
#include &lt;foo.h&gt;
begin { @ = FOO }
# bpftrace program.bt
definitions.h:1:10: fatal error: 'foo.h' file not found
# /tmp/include
foo.h
# bpftrace -I /tmp/include program.bt
Attached 1 probe</pre> <p>The --include option can be used to include headers by default. Can be defined multiple times. Headers are included in the order they are defined, and they are included before any other include in the program being executed.</p>
 <pre># bpftrace --include linux/path.h --include linux/dcache.h \
    -e 'kprobe:vfs_open { printf(&quot;open path: %s\n&quot;, str(((struct path *)arg0).dentry.d_name.name)); }'
Attached 1 probe
open path: .com.google.Chrome.ASsbu2
open path: .com.google.Chrome.gimc10
open path: .com.google.Chrome.R1234s</pre> <h3>Verbose Output</h3>
<p>The -v option prints more information about the program as it is run:</p>
 <pre># bpftrace -v -e 'tracepoint:syscalls:sys_enter_nanosleep { printf(&quot;%s is sleeping.\n&quot;, comm); }'
AST node count: 7
Attached 1 probe
load tracepoint:syscalls:sys_enter_nanosleep, with BTF, with func_infos: Success
Program ID: 111
Attaching tracepoint:syscalls:sys_enter_nanosleep
iscsid is sleeping.
iscsid is sleeping.
[...]</pre> <h2>TERMINOLOGY</h2>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">BPF</td> <td style="vertical-align: top;">Berkeley Packet Filter: a kernel technology originally developed for optimizing the processing of packet filters (eg, tcpdump expressions).</td> </tr> <tr> <td style="vertical-align: top;">BPF map</td> <td style="vertical-align: top;">A BPF memory object, which is used by bpftrace to create many higher-level objects.</td> </tr> <tr> <td style="vertical-align: top;">BTF</td> <td style="vertical-align: top;">BPF Type Format: the metadata format which encodes the debug info related to BPF program/map.</td> </tr> <tr> <td style="vertical-align: top;">dynamic tracing</td> <td style="vertical-align: top;">Also known as dynamic instrumentation, this is a technology that can instrument any software event, such as function calls and returns, by live modification of instruction text. Target software usually does not need special capabilities to support dynamic tracing, other than a symbol table that bpftrace can read. Since this instruments all software text, it is not considered a stable API, and the target functions may not be documented outside of their source code.</td> </tr> <tr> <td style="vertical-align: top;">eBPF</td> <td style="vertical-align: top;">Enhanced BPF: a kernel technology that extends BPF so that it can execute more generic programs on any events, such as the bpftrace programs listed below. It makes use of the BPF sandboxed virtual machine environment. Also note that eBPF is often just referred to as BPF.</td> </tr> <tr> <td style="vertical-align: top;">kprobes</td> <td style="vertical-align: top;">A Linux kernel technology for providing dynamic tracing of kernel functions.</td> </tr> <tr> <td style="vertical-align: top;">probe</td> <td style="vertical-align: top;">An instrumentation point in software or hardware, that generates events that can execute bpftrace programs.</td> </tr> <tr> <td style="vertical-align: top;">static tracing</td> <td style="vertical-align: top;">Hard-coded instrumentation points in code. Since these are fixed, they may be provided as part of a stable API, and documented.</td> </tr> <tr> <td style="vertical-align: top;">tracepoints</td> <td style="vertical-align: top;">A Linux kernel technology for providing static tracing.</td> </tr> <tr> <td style="vertical-align: top;">uprobes</td> <td style="vertical-align: top;">A Linux kernel technology for providing dynamic tracing of user-level functions.</td> </tr> <tr> <td style="vertical-align: top;">USDT</td> <td style="vertical-align: top;">User Statically-Defined Tracing: static tracing points for user-level software. Some applications support USDT.</td> </tr>
</table>
 <h2>PROGRAM FILES</h2>
<p>Programs saved as files are often called scripts and can be executed by specifying their file name. It is convention to use the .bt file extension but it is not required.</p>
<p>For example, listing the sleepers.bt file using cat:</p>
 <pre># cat sleepers.bt
tracepoint:syscalls:sys_enter_nanosleep {
  printf(&quot;%s is sleeping.\n&quot;, comm);
}</pre> <p>And then calling it:</p>
 <pre># bpftrace sleepers.bt
Attached 1 probe
iscsid is sleeping.
iscsid is sleeping.</pre> <p>It can also be made executable to run stand-alone. Start by adding an interpreter line at the top (#!) with either the path to your installed bpftrace (/usr/local/bin is the default) or the path to env (usually just /usr/bin/env) followed by bpftrace (so it will find bpftrace in your $PATH):</p>
 <pre>#!/usr/local/bin/bpftrace
tracepoint:syscalls:sys_enter_nanosleep {
  printf(&quot;%s is sleeping.\n&quot;, comm);
}</pre> <p>Then make it executable:</p>
 <pre># chmod 755 sleepers.bt
# ./sleepers.bt
Attached 1 probe
iscsid is sleeping.
iscsid is sleeping.</pre>

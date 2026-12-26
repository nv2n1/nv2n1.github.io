---

title: "coredumpctl(1)"
name: "coredumpctl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coredumpctl/"
description: "coredumpctl – Retrieve and process saved core dumps and metadata"
---

<p>coredumpctl – Retrieve and process saved core dumps and metadata</p> <h2>SYNOPSIS</h2>
<pre><code>coredumpctl [OPTIONS...] {COMMAND} [PID|COMM|EXE|MATCH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>coredumpctl</b> is a tool that can be used to retrieve and process core dumps and metadata which were saved by <b><a href="/docs/linux/man/8-systemd-coredump/">systemd-coredump</a></b>(8).</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>list</b></p>
<p>List core dumps captured in the journal matching specified characteristics. If no command is specified, this is the implied default.</p><p>The output is designed to be human-readable and contains a table with the following columns:</p>
<p>TIME</p>
<p>The timestamp of the crash, as reported by the kernel.</p><p>Added in version 233.</p> <p>PID</p>
<p>The identifier of the process that crashed.</p><p>Added in version 233.</p> <p>UID, GID</p>
<p>The user and group identifiers of the process that crashed.</p><p>Added in version 233.</p> <p>SIGNAL</p>
<p>The signal that caused the process to crash, when applicable.</p><p>Added in version 233.</p> <p>COREFILE</p>
<p>Information whether the coredump was stored, and whether it is still accessible: &quot;none&quot; means the core was not stored, &quot;-&quot; means that it was not available (for example because the process was not terminated by a signal), &quot;present&quot; means that the core file is accessible by the current user, &quot;journal&quot; means that the core was stored in the &quot;journal&quot;, &quot;truncated&quot; is the same as one of the previous two, but the core was too large and was not stored in its entirety, &quot;error&quot; means that the core file cannot be accessed, most likely because of insufficient permissions, and &quot;missing&quot; means that the core was stored in a file, but this file has since been removed.</p><p>Added in version 233.</p> <p>EXE</p>
<p>The full path to the executable. For backtraces of scripts this is the name of the interpreter.</p><p>Added in version 233.</p> <p>It's worth noting that different restrictions apply to data saved in the journal and core dump files saved in /var/lib/systemd/coredump, see overview in <b><a href="/docs/linux/man/8-systemd-coredump/">systemd-coredump</a></b>(8). Thus it may very well happen that a particular core dump is still listed in the journal while its corresponding core dump file has already been removed.</p>
<p>Added in version 215.</p> <p><b>info</b></p>
<p>Show detailed information about the last core dump or core dumps matching specified characteristics captured in the journal.</p><p>Added in version 215.</p> <p><b>dump</b></p>
<p>Extract the last core dump matching specified characteristics. The core dump will be written on standard output, unless an output file is specified with <b>--output=</b>.</p><p>Added in version 215.</p> <p><b>debug</b></p>
<p>Invoke a debugger on the last core dump matching specified characteristics. By default, <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) will be used. This may be changed using the <b>--debugger=</b> option or the <i>$SYSTEMD_DEBUGGER</i> environment variable. Use the <b>--debugger-arguments=</b> option to pass extra command line arguments to the debugger.</p><p>Added in version 239.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-1</b></p>
<p>Show information of the most recent core dump only, instead of listing all known core dumps. Equivalent to <b>--reverse -n 1</b>.</p><p>Added in version 215.</p> <p><b>-n</b> <i>INT</i></p>
<p>Show at most the specified number of entries. The specified parameter must be an integer greater or equal to 1.</p><p>Added in version 248.</p> <p><b>-S</b>, <b>--since</b></p>
<p>Only print entries which are since the specified date.</p><p>Added in version 233.</p> <p><b>-U</b>, <b>--until</b></p>
<p>Only print entries which are until the specified date.</p><p>Added in version 233.</p> <p><b>-r</b>, <b>--reverse</b></p>
<p>Reverse output so that the newest entries are displayed first.</p><p>Added in version 233.</p> <p><b>-F</b> <i>FIELD</i>, <b>--field=</b><b></b><i>FIELD</i></p>
<p>Print all possible data values the specified field takes in matching core dump entries of the journal.</p><p>Added in version 215.</p> <p><b>-o</b> <i>FILE</i>, <b>--output=</b><b></b><i>FILE</i></p>
<p>Write the core to <b>FILE</b>.</p><p>Added in version 215.</p> <p><b>--debugger=</b><b></b><i>DEBUGGER</i></p>
<p>Use the given debugger for the <b>debug</b> command. If not given and <i>$SYSTEMD_DEBUGGER</i> is unset, then <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) will be used.</p><p>Added in version 239.</p> <p><b>-A</b> <i>ARGS</i>, <b>--debugger-arguments=</b><b></b><i>ARGS</i></p>
<p>Pass the given <i>ARGS</i> as extra command line arguments to the debugger. Quote as appropriate when <i>ARGS</i> contain whitespace. (See Examples.)</p><p>Added in version 248.</p> <p><b>--file=</b><b></b><i>GLOB</i></p>
<p>Takes a file glob as an argument. If specified, coredumpctl will operate on the specified journal files matching <i>GLOB</i> instead of the default runtime and system journal paths. May be specified multiple times, in which case files will be suitably interleaved.</p><p>Added in version 246.</p> <p><b>-D</b> <i>DIR</i>, <b>--directory=</b><b></b><i>DIR</i></p>
<p>Use the journal files in the specified <b>DIR</b>.</p><p>Added in version 225.</p> <p><b>--root=</b><b></b><i>ROOT</i></p>
<p>Use root directory <b>ROOT</b> when searching for coredumps.</p><p>Added in version 252.</p> <p><b>--image=</b><b></b><i>image</i></p>
<p>Takes a path to a disk image file or block device node. If specified, all operations are applied to file system in the indicated disk image. This option is similar to <b>--root=</b>, but operates on file systems stored in disk images or block devices. The disk image should either contain just a file system or a set of file systems within a GPT partition table, following the <b>UAPI.2 Discoverable Partitions Specification</b>[1]. For further information on supported disk images, see <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)'s switch of the same name.</p><p>Added in version 252.</p> <p><b>--image-policy=</b><b></b><i>policy</i></p>
<p>Takes an image policy string as argument, as per <b><a href="/docs/linux/man/7-systemd-image-policy/">systemd.image-policy</a></b>(7). The policy is enforced when operating on the disk image specified via <b>--image=</b>, see above. If not specified, defaults to the &quot;*&quot; policy, i.e. all recognized file systems in the image are used.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppresses informational messages about lack of access to journal files and possible in-flight coredumps.</p><p>Added in version 233.</p> <p><b>--all</b></p>
<p>Look at all available journal files in /var/log/journal/ (excluding journal namespaces) instead of only local ones.</p><p>Added in version 250.</p> <h2>MATCHING</h2>
<p>A match can be:</p>
<p><i>PID</i></p>
<p>Process ID of the process that dumped core. An integer.</p><p>Added in version 215.</p> <p><i>COMM</i></p>
<p>Name of the executable (matches <b>COREDUMP_COMM=</b>). Must not contain slashes.</p><p>Added in version 215.</p> <p><i>EXE</i></p>
<p>Path to the executable (matches <b>COREDUMP_EXE=</b>). Must contain at least one slash.</p><p>Added in version 215.</p> <p><i>MATCH</i></p>
<p>General journalctl match filter, must contain an equals sign (&quot;=&quot;). See <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1).</p><p>Added in version 215.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned; otherwise, a non-zero failure code is returned. Not finding any matching core dumps is treated as failure.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_DEBUGGER</i></p>
<p>Use the given debugger for the <b>debug</b> command. See the <b>--debugger=</b> option.</p><p>Added in version 239.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. List all the core dumps of a program</b></p>
 <pre>$ coredumpctl list /usr/lib64/firefox/firefox
TIME       PID  UID  GID SIG     COREFILE EXE                         SIZE
Tue ...   8018 1000 1000 SIGSEGV missing  /usr/lib64/firefox/firefox     -
Wed ... 251609 1000 1000 SIGTRAP missing  /usr/lib64/firefox/firefox     -
Fri ... 552351 1000 1000 SIGSEGV present  /usr/lib64/firefox/firefox 28.7M</pre> <p>The journal has three entries pertaining to /usr/lib64/firefox/firefox, and only the last entry still has an available core file (in external storage on disk).</p>
<p>Note that coredumpctl needs access to the journal files to retrieve the relevant entries from the journal. Thus, an unprivileged user will normally only see information about crashing programs of this user.</p>
<p><b>Example 2. Invoke gdb on the last core dump</b></p>
 <pre>$ coredumpctl debug</pre> <p><b>Example 3. Use gdb to display full register info from the last core dump</b></p>
 <pre>$ coredumpctl debug --debugger-arguments=&quot;-batch -ex 'info all-registers'&quot;</pre> <p><b>Example 4. Show information about a core dump matched by PID</b></p>
 <pre>$ coredumpctl info 6654
           PID: 6654 (bash)
           UID: 1000 (user)
           GID: 1000 (user)
        Signal: 11 (SEGV)
     Timestamp: Mon 2021-01-01 00:00:01 CET (20s ago)
  Command Line: bash -c $'kill -SEGV $$'
    Executable: /usr/bin/bash
 Control Group: /user.slice/user-1000.slice/...
          Unit: user@1000.service
     User Unit: vte-spawn-....scope
         Slice: user-1000.slice
     Owner UID: 1000 (user)
       Boot ID: ...
    Machine ID: ...
      Hostname: ...
       Storage: /var/lib/systemd/coredump/core.bash.1000.....zst (present)
  Size on Disk: 51.7K
       Message: Process 130414 (bash) of user 1000 dumped core.
                Stack trace of thread 130414:
                #0  0x00007f398142358b kill (libc.so.6 + 0x3d58b)
                #1  0x0000558c2c7fda09 kill_builtin (bash + 0xb1a09)
                #2  0x0000558c2c79dc59 execute_builtin.lto_priv.0 (bash + 0x51c59)
                #3  0x0000558c2c79709c execute_simple_command (bash + 0x4b09c)
                #4  0x0000558c2c798408 execute_command_internal (bash + 0x4c408)
                #5  0x0000558c2c7f6bdc parse_and_execute (bash + 0xaabdc)
                #6  0x0000558c2c85415c run_one_command.isra.0 (bash + 0x10815c)
                #7  0x0000558c2c77d040 main (bash + 0x31040)
                #8  0x00007f398140db75 __libc_start_main (libc.so.6 + 0x27b75)
                #9  0x0000558c2c77dd1e _start (bash + 0x31d1e)</pre> <p><b>Example 5. Extract the last core dump of /usr/bin/bar to a file named bar.coredump</b></p>
 <pre>$ coredumpctl -o bar.coredump dump /usr/bin/bar</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-systemd-coredump/">systemd-coredump</a></b>(8), <b><a href="/docs/linux/man/5-coredump-conf/">coredump.conf</a></b>(5), <b><a href="/docs/linux/man/8-systemd-journald-service/">systemd-journald.service</a></b>(8), <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>

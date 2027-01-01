---
title: "textdump(4)"
name: "textdump"
section: "4"
letter: "t"
url: "/docs/linux/man/4-textdump/"
description: "textdump – textdump kernel dumping facility"
---

<p><code>textdump</code> – textdump kernel dumping facility</p> <h2>SYNOPSIS</h2>
<p>options DDB options KDB</p><p>options TEXTDUMP_PREFERRED options TEXTDUMP_VERBOSE</p><h2>DESCRIPTION</h2>
<p>The <code>textdump</code> facility allows the capture of kernel debugging information to disk in a human-readable rather than the machine-readable form normally used with kernel memory dumps and minidumps. This representation, while less complete in that it does not capture full kernel state, can provide debugging information in a more compact, portable, and persistent form than a traditional dump. By combining <code>textdump</code> with other ddb(4) facilities, such as scripting and output capture, detailed bug information can be captured in a fully automated manner.</p> <h2>FORMAT</h2>
<p><code>textdump</code> data is stored in a dump partition in the same style as a regular memory dump, and will be automatically extracted by savecore(8) if present on boot.</p>
<p><code>textdump</code> files are stored in the <a href="/docs/linux/man/5-tar/">tar</a>(5) format, and consist of one or more text files, each storing a particular type of debugging output. The following parts may be present:</p>
<dl> 
<dt>ddb.txt</dt> 
<dd>Captured ddb(4) output, if the capture facility has been used. May be disabled by clearing the <code>debug.ddb.textdump.do_ddb</code> sysctl.</dd> 
<dt>config.txt</dt> 
<dd>Kernel configuration, if <code>options INCLUDE_CONFIG_FILE</code> has been compiled into the kernel. May be disabled by clearing the <code>debug.ddb.textdump.do_config</code> sysctl.</dd> 
<dt>msgbuf.txt</dt> 
<dd>Kernel message buffer, including recent console output if the capture facility has been used. May be disabled by clearing the <code>debug.ddb.textdump.do_msgbuf</code> sysctl.</dd> 
<dt>panic.txt</dt> 
<dd>Kernel panic string, if the kernel panicked before the dump was generated. May be disabled by clearing the <code>debug.ddb.textdump.do_panic</code> sysctl.</dd> 
<dt>version.txt</dt> 
<dd>Kernel version string. My be disabled by clearing the <code>debug.ddb.textdump.do_version</code> sysctl.</dd>
</dl>
<p>Kernel textdumps may be extracted using <a href="/docs/linux/man/1-tar/">tar</a>(1).</p> <h2>CONFIGURATION</h2>
<p>The <code>textdump</code> facility is enabled as part of the kernel debugger using <code>options KDB</code> and <code>options DDB</code>. By default, kernel dumps generated on panic or via explicit requests for a dump will be regular memory dumps; however, by using the <code>textdump set</code> command in ddb(4), or by setting the <code>debug.ddb.textdump.pending</code> sysctl to 1 using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8), it is possible to request that the next dump be a textdump. One may also directly trigger a textdump in ddb(4) by running the command <code>textdump dump</code>.</p>
<p>If at the ddb(4) command line, the commands <code>textdump set</code>, <code>textdump status</code>, and <code>textdump unset</code> may be used to set, query, and clear the textdump pending flag.</p>
<p>As with regular kernel dumps, a dump partition must be automatically or manually configured using dumpon(8).</p>
<p>Additional kernel config(8) options:</p>
<dl> 
<dt><code>TEXTDUMP_PREFERRED</code></dt> 
<dd>sets textdumps to be the default manner of doing dumps. This means there will be no need to <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) or use the <code>textdump set</code> ddb(8) commands.</dd> 
<dt><code>TEXTDUMP_VERBOSE</code></dt> 
<dd>will have the textdump facility be more verbose about each file it is emitting as well as other diagnostics useful to debug the textdump facility itself.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In the following example, the script <code>kdb.enter.panic</code> will run when the kernel debugger is entered as a result of a panic, enable output capture, dump several useful pieces of debugging information, and then invoke panic in order to force a kernel dump to be written out followed by a reboot:</p> <pre>script kdb.enter.panic=textdump set; capture on; show allpcpu; bt;
  ps; alltrace; show alllocks; textdump dump; reset</pre> <p>In the following example, the script <code>kdb.enter.witness</code> will run when the kernel debugger is entered as a result of a witness violation, printing lock-related information for the user:</p> <pre>script kdb.enter.witness=show locks</pre> <p>These scripts may also be configured using the ddb(8) utility.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), ddb(4), <a href="/docs/linux/man/5-tar/">tar</a>(5), ddb(8), dumpon(8), savecore(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>textdump</code> facility first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>The <code>textdump</code> facility was created by Robert N. M. Watson.</p>

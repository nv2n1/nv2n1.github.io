---
title: "cset(1)"
name: "cset"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cset/"
description: "cset – manage cpusets functions in the Linux kernel"
---

<p>cset – manage cpusets functions in the Linux kernel</p> <h2>SYNOPSIS</h2>
<pre><code>cset [--version | --help | --tohex]
cset [help &lt;command&gt; | &lt;command&gt; --help]
cset [cset options] &lt;command&gt; [command options] [args]</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b>
<br/>
In general, you need to have root permissions to run cset. The tool mounts the cpusets filesystem and manipulates it. Non-root users do not have permission for these actions.</p> <p>Cset is a Python application to make using the cpusets facilities in the Linux kernel easier. The actual included command is called <i>cset</i> and it allows manipulation of cpusets on the system and provides higher level functions such as implementation and control of a basic cpu shielding setup.</p> <h3>Typical uses of cset include</h3>
<p>Setting up and managing a simple shielded CPU environment</p>
<p>The concept of <i>shielded</i> cpus is that a certain number of cpus are partitioned off on the system and only processes that are of interest are run on these cpus (i.e., inside the shield).</p><p>For a simple shielded configuration, one typically uses three cpusets: the root set, a system set and a user set. <i>Cset</i> includes a super command that implements this strategy and lets you easily manage it. See <i>cset-shield(1)</i> for more details.</p> <p>Setting up and managing a complex shielding environment</p>
<p>Shielding can be more complex of course where concepts such as priority cpusets and intersecting cpuset can be used. You can use <i>cset</i> to help manage this type of shielding as well. You will need to use the <i>cset-set(1)</i> and <i>cset-proc(1)</i> subcommands directly to do that.</p>
<p>Managing cpusets on the system</p>
<p>The cset subcommand <i>cset-set(1)</i> allows you to create and destroy arbitrary cpusets on the system and assign arbitrary cpus and memory nodes to them. The cpusets so created have to follow the Linux kernel cpuset rules. See the <i>cset-set(1)</i> subcommand for more details.</p>
<p>Managing processes that run on various system cpusets</p>
<p>The cset subcommand <i>cset-proc(1)</i> allows you to manage processes running on various cpusets created on the system. You can exec new processes in specific cpusets and move tasks around existing cpusets. See the <i>cset-proc(1)</i> subcommand for more details.</p> <h2>OPTIONS</h2>
<p>The following generic option flags are available. Additional options are available per-command, and documented in the command-specific documentation.</p>

<p><i>cset</i> --version</p>
<p>Display version information and exits.</p>
<p><i>cset</i> --help</p>
<p>Prints the synopsis and a list of all commands.</p>
<p><i>cset</i> --log &lt;filename&gt;</p>
<p>Creates a log file for the current run. All manner of useful information is stored in this file. This is usually used to debug cset when things don’t go as planned.</p>
<p><i>cset</i> --machine</p>
<p>Makes cset output information for all operations in a format that is machine readable (i.e. easy to parse).</p>
<p><i>cset</i> --tohex &lt;CPUSPEC&gt;</p>
<p>Converts a CPUSPEC (see <i>cset-set(1)</i> for definition) to a hexadecimal number and outputs it. Useful for setting IRQ stub affinity to a cpuset definition.</p> <h2>CSET COMMANDS</h2>
<p>The cset commands are divided into groups, according to the primary purpose of those commands. Following is a short description of each command. A more detailed description is available in individual command manpages. Those manpages are named <i>cset-&lt;command&gt;(1)</i>. The first command, <i>help</i>, is especially useful as it prints out a long summary of what a particular command does.</p>

<p><i>cset help command</i></p>
<p>print out a lengthy summary of how the specified subcommand works</p>
<p><i>cset command --help</i></p>
<p>print out an extended synopsis of the specified subcommand</p>
<p><i>cset shield</i></p>
<p>supercommand to set up and manage basic shielding (see <i>cset-shield(1)</i>)</p>
<p><i>cset set</i></p>
<p>create, modify and destroy cpusets (see <i>cset-set(1)</i>)</p>
<p><i>cset proc</i></p>
<p>create and manage processes within cpusets (see <i>cset-proc(1)</i>)</p> <h2>PERSISTENT CPUSETS</h2>
<p>To create a persistent cpuset setup, i.e. one that survives a reboot, you need to create the file <i>/etc/init.d/cset</i>. This distribution of cset includes an example cset init.d file found in <i>/usr/share/doc/pacakges/cpuset</i> which is called <i>cset.init.d</i>. You will need to alter the file to your specifications and copy it to be the file <i>/etc/init.d/cset</i>. See the comments in that file for more details.</p> <h2>FILES</h2>
<p>If used, the init.d script <i>/etc/init.d/cset</i> starts and stops a cpuset configuration on boot and poweroff.</p>
<p>Cpuset uses a configuration file if present on the system. The file is <i>/etc/cset.conf</i> and may contain the following options.</p>

<p>mountpoint = &lt;directory_name&gt;</p>
<p>Specify the mountpoint where the cpuset filesystem is to be mounted. By default this is <i>/cpusets</i>; however, some people prefer to mount this in the more traditional <i>/dev/cpusets</i>.</p> <h2>LICENSE</h2>
<p>Cpuset is licensed under the GNU GPL V2 only.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Novell Inc.</p> <h2>AUTHOR</h2>
<p>Written by Alex Tsariounov &lt;tsariounov@gmail.com&gt;</p>
<p>Some substrate code and ideas were taken from the excellent Stacked GIT (stgit) v0.13 (see http://gna.org/projects/stgit and http://www.procode.org/stgit). Stacked GIT is under GPL V2 or later.</p> <h2>SEE ALSO</h2>
<p>cset-set(1), cset-proc(1), cset-shield(1)</p>
<p>/usr/share/doc/packages/cpuset/html/tutorial.html</p>
<p>/usr/share/doc/packages/cpuset/cset.init.d</p>
<p><a href="/docs/linux/man/1-taskset/">taskset</a>(1), <a href="/docs/linux/man/1-chrt/">chrt</a>(1)</p>
<p>/usr/src/linux/Documentation/cpusets.txt</p> <h2>AUTHOR</h2>
<p><b>Alex Tsariounov</b> &lt;tsariounov@gmail.com&gt;</p>
<p>Author.</p>

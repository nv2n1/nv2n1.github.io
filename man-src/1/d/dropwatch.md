---

title: "dropwatch(1)"
name: "dropwatch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dropwatch/"
description: "dropwatch – kernel dropped packet monitoring utility"
---

<p>dropwatch – kernel dropped packet monitoring utility</p> <h2>SYNOPSIS</h2>
<pre><code>dropwatch [-l method | list]</code></pre><h2>DESCRIPTION</h2>
<p><b>dropwatch</b> is an interactive utility for monitoring and recording packets that are dropped by the kernel.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b> <i>method</i> | <b>list</b>, <b>--lmethod</b> <i>method</i> | <b>list</b></dt> 
<dd>Select the translation method to use when a drop alert arrives. By default the raw instruction pointer of a drop location is output, but by the use of the <b>-l</b> option, we can assign a translation method so that the instruction pointer can be translated into function names. Currently supported lookup <i>methods</i> are:</dd>
</dl> <dl> 
<dt><b>list</b></dt> 
<dd>Show all supported methods.</dd> 
<dt><b>kas</b></dt> 
<dd>Use <i>/proc/kallsyms</i> to lookup instruction pointers to function mappings.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<dl> 
<dt><b>start</b></dt> 
<dd>Tells the kernel to start reporting dropped packets.</dd> 
<dt><b>stop</b></dt> 
<dd>Tells the kernel to discontinue reporting dropped packets.</dd> 
<dt><b>exit</b></dt> 
<dd>Exits the <b>dropmonitor</b> program.</dd> 
<dt><b>help</b></dt> 
<dd>Displays summary of all commands.</dd> 
<dt><b>set alertlimit</b> <i>value</i></dt> 
<dd>Sets a triggerpoint to stop monitoring for dropped packets after <i>value</i> alerts have been received.</dd> 
<dt><b>set alertmode </b>{ <b>summary</b> | <b>packet</b> }</dt> 
<dd><i>summary</i> - Default mode. A summary of recent packet drops is sent to user space. The alert includes drop locations and number of drops in each location. <p><i>packet</i> - Each dropped packet is sent to user space. The alert includes the packet itself and various metadata such as drop location and timestamp.</p> </dd> 
<dt><b>set trunc </b><i>len</i></dt> 
<dd>Sets the truncation length. Reported packets will be truncated to length <i>len</i>. This setting is only applicable when <i>alertmode</i> is set to <i>packet</i>. By default packets are not truncated. A value of <i>0</i> disables truncation.</dd> 
<dt><b>set queue </b><i>len</i></dt> 
<dd>Sets the queue length in the kernel. When <i>alertmode</i> is set to <i>packet</i>, the kernel queues dropped packets in a per-CPU drop list before preparing a netlink message for each. This setting controls the queue's length. By default this is limited by the kernel to 1,000 packets. Increasing this value will increase the memory utilization of the system.</dd> 
<dt><b>set sw </b>{ <b>true</b> | <b>false</b> }</dt> 
<dd>Enables or disables the monitoring of software originated drops. By default software originated drops are monitored.</dd> 
<dt><b>set hw </b>{ <b>true</b> | <b>false</b> }</dt> 
<dd>Enables or disables the monitoring of hardware originated drops. By default hardware originated drops are not monitored.</dd> 
<dt><b>show</b></dt> 
<dd>Query existing configuration from the kernel and show it.</dd> 
<dt><b>stats</b></dt> 
<dd>Query statistics from the kernel and show it. <p><i>Tail dropped</i> - Number of packets that could not be enqueued to the per-CPU drop list(s).</p> </dd>
</dl>

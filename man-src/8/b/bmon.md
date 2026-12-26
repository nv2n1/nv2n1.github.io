---
title: "bmon(8)"
name: "bmon"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bmon/"
description: "bmon – bandwidth monitor and rate estimator"
---

<p>bmon – bandwidth monitor and rate estimator</p> <h2>SYNOPSIS</h2>
<pre><code>bmon [--show-all] [--use-si]
    [--input=MODULE] [--output=MODULE]
  [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>bmon is a monitoring and debugging tool to capture networking related statistics and prepare them visually in a human friendly way. It features various output methods including an interactive curses user interface and a programmable text output for scripting.</p>
 <h2>OPTIONS</h2>
<p><b> -h</b>, <b>--help</b></p>
<p>Prints a short help text and exits.</p>
<p><b> -V</b>, <b>--version</b></p>
<p>Prints the versioning identifier and exits.</p>
<p><b> -i</b>, <b>--input=</b>MODULE[:OPTIONS][,MODULE...]</p>
<p>Set list of input modules to load and use. Multiple modules can be used in parallel. bmon automatically loads a useful and working input module by default. See INPUT MODULES for more details.</p>
<p><b> -o</b>, <b>--output</b>MODULE[:OPTIONS][,MODULE...]</p>
<p>Set list of output modules to load and use. Multiple modules can be used in parallel. By default, bmon will use the curses output mode, if that is not available due to an incompatible console it will fall back to a simple text mode. See OUTPUT MODULES for more details.</p>
<p><b> -U</b>, <b>--use-si</b></p>
<p>Use SI unit system (1KB = 1'000 bytes) instead of 1KB = 1'024 bytes.</p>
<p><b> -f</b>, <b>--configfile=</b>FILE</p>
<p>Set alternative path to configuration file.</p>
<p><b> -p</b>, <b>--policy=</b>POLICY</p>
<p>Set policy defining which network interfaces to display. See INTERFACE SELECTION for more details.</p>
<p><b> -a</b>, <b>--show-all=</b></p>
<p>Display all interfaces, even interface that are administratively down.</p>
<p><b> -r</b>, <b>--read-interval=</b>FLOAT</p>
<p>Set interval in seconds in which input modules read statistics from their source. The default is 1.0 seconds.</p>
<p><b> -R</b>, <b>--rate-interval=</b>FLOAT</p>
<p>Set interval in seconds in which the rate per counter is calculated. The default is 1.0 seconds.</p>
<p><b> -b</b>, <b>--use-bit</b></p>
<p>Show rates in bits per second instead of bytes per second.</p>
<p><b> -L</b>, <b>--lifetime=</b>FLOAT</p>
<p>Set lifetime of an element in seconds before it is no longer displayed without receiving any statistical updates. The default is 30 seconds.</p>
 <h2>INPUT MODULES</h2>
<p>Input modules provide statistical data about elements. Each element consists of attributes which represents a counter, a rate, or a percentage. Elements may carry additional child elements to represent a hierarchy. Each element is assigned to a group defined by the input module. Input modules are polled in the frequence of the configured read interval.</p>
<p>The following input modules are available:</p>
<dl> 
<dt><b>netlink</b></dt> 
<dd>Uses the Netlink protocol to collect interface and traffic control statistics from the kernel. This is the default input module.  </dd> 
<dt><b>proc</b></dt> 
<dd>Reads interface statistics from the /proc/net/dev file. This is considered a legacy interface and provided for backwards compatibily reasons. This is a fallback module if the Netlink interface is not available.  </dd> 
<dt><b>dummy</b></dt> 
<dd>Programmable input module for debugging and testing purposes.  </dd> 
<dt><b>null</b></dt> 
<dd>No data collected.  </dd>
</dl>
<p>To receive additional information about a module, run the module with the &quot;help&quot; option set like this:</p>

<p>bmon -i netlink:help</p>
<p>See MODULE CONFIGURATION for more details.</p>
 <h2>OUTPUT MODULES</h2>
<p>Output modules display or export the statistical data collected by input modules. Multiple output modules can be run at the same time. bmon will not prevent possible conflicts such as multiple output modules writing to the console.</p>
<p>The following output modules exist:</p>

<dl> 
<dt><b>curses</b></dt> 
<dd>Interactive curses based text user interface providing real time rate estimations and a graphical representatio nof each attribute. Press '?' to display the quick reference guide. This is the default output mode.  </dd> 
<dt><b>ascii</b></dt> 
<dd>Simple programmable text output intended for human consumption. Capable of printing list of interfaces, detailed counters and graphs to the console. This is the default fallback output mode if curses is not available.  </dd> 
<dt><b>format</b></dt> 
<dd>Fully scriptable output mode inteded for consumption by other programs. See the module help text for additional information.  </dd> 
<dt><b>null</b></dt> 
<dd>Disable output.  </dd>
</dl>
<p>To receive additional information about a module, run the module with the &quot;help&quot; option set like this:</p>

<p>bmon -o curses:help</p>
<p>See MODULE CONFIGURATION for more details.</p>
 <h2>MODULE CONFIGURATION</h2>
<p>The syntax to configure modules is as follows:</p>

<p>ARGUMENT ::= mod1[:OPTS][,mod2[:OPTS]...]
<br/>
OPTS ::= OPTION[;OPTION...]
<br/>
OPTION ::= option[=value]</p>

<p>Run the module with option &quot;help&quot; to receive the list of options for each module:</p>

<p>bmon -i module:help</p>
 <h2>INTERFACE SELECTION</h2>
<p>The following syntax is used to define the interface selection policy:</p>

<p>SELECTION ::= NAME[,NAME[,...]]
<br/>
NAME ::= [!]interface</p>

<p>The interface name may contain the character '*' which will act as a wildcard and represents any number of any character type, e.g. eth*, h*0, ...</p>

<p>Examples:</p>

<p>lo,eth0,eth1
<br/>
eth*,!eth0</p>
 <h2>EXAMPLES</h2>
<p>To run bmon in curses mode monitoring the interfaces eth0 and eth1:</p>

<p><b>bmon -p eth0,eth1 -o curses</b></p>
<p>To run bmon in format mode, monitoring any eth* interfaces, with a specified format string:</p>

<p><b>bmon -p 'eth*' -o format:fmt='$(element:name) $(attr:rxrate:packets)\n'</b></p> <h2>FILES</h2>
<p>/etc/bmon.conf <br/> $HOME/.bmonrc</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7),</p>
 <h2>AUTHOR</h2>
<p>Thomas Graf &lt;tgraf@suug.ch&gt; among others</p>

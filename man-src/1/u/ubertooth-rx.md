---
title: "ubertooth-rx(1)"
name: "ubertooth-rx"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-rx/"
description: "ubertooth-rx – Classic Bluetooth discovery, sniffing, and decoding"
---

<p>ubertooth-rx – Classic Bluetooth discovery, sniffing, and decoding</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-rx [ -l &lt;lap&gt; [ -u &lt;uap ] ]
ubertooth-rx -z</code></pre><h2>DESCRIPTION</h2>
<p>ubertooth-rx(1) is the primary interface into Classic Bluetooth (BR) functionality provided by Ubertooth. It has two main modes of operation: piconet following and survey mode. In either mode, ubertooth-rx(1) is able to discover undiscoverable devices. See [DISCOVERING UNDISCOVERABLE DEVICES][].</p>

<p>In piconet following mode, the tool will follow the first piconet it fully identifies. In survey mode the device will attempt to identify all piconets in a given area and display them after either a timeout or manual interruption.</p>

<p>Piconet following is the main mode entered when no arguments are passed to the command or a LAP and optionally a UAP are provided. If no arguments are passed, the tool will attempt to calculate the UAP for any observed LAPs. If a LAP is passed, the UAP will be calculated for that specific LAP. Once a LAP and UAP have been recovered, the tool will attempt to recover the clock value, and if that succeeds it will follow that piconet.</p>

<p>Survey mode, entered using <b>-z</b>, will record all LAPs and attempt to calculate the UAPs for any observed LAPs. This mode can be combined with a timeout using <b>-t</b>, and it can be interrupted at any time using <b>ctrl-C</b>.</p>
 <h2>EXAMPLES</h2>
<p>Follow the first piconet whose LAP, UAP, and clock are recovered from the air:</p>

 
<pre>ubertooth-rx
</pre> 
<p>For a given LAP, calculate the UAP and recover the clock, then follow:</p>

 
<pre>ubertooth-rx -l 112233
</pre> 
<p>For a given LAP and UAP, recover the clock then follow:</p>

 
<pre>ubertooth-rx -l 112233 -u ab
</pre> 
<p>Enter survey mode for 20 seconds, and print out the BD ADDRs of all observed piconets:</p>

 
<pre>ubertooth-rx -z -t 20
</pre>  <h2>OPTIONS</h2>
<p>Major modes:</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-l &lt;lap&gt;</b> : Limit UAP recovery, clock recovery, and piconet following to a given LAP. Format is 3 bytes / 6 hex characters.</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-u &lt;uap&gt;</b> : Limit clock recovery and piconet following to a given UAP. Must be used in conjunction with <b>-l</b>. Format is 1 byte / 2 hex characters.</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-z</b> : Survey mode: recover all LAP and UAP pairs and display them. Will run indefinitely until interrupted with <b>ctrl-C</b> unless paired with <b>-t</b>.</p>

<p>Options:</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-i &lt;input&gt;</b> : Input file. If not specified will perform live capture using Ubertooth.</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-c &lt;0-79&gt;</b> : Fixed channel for all major modes. If not specified will sweep through all channels.</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-e &lt;0-4&gt;</b> : Maximum access code bit errors. [Default: 2]</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-t &lt;seconds&gt;</b> : Timeout in seconds. If not specified will run indefinitely. Suggested values for <b>-z</b>: 20-60 seconds.</p>

<p>Output options:</p>
<ul> <li><b>-r &lt;file.pcapng&gt;</b> : Capture packets to PcapNG</li> <li><b>-q &lt;file.pcap&gt;</b> : Capture packets to PCAP</li> <li><b>-d &lt;file.bin&gt;</b> : Capture packets to binary file suitable for use with <b>-i</b>.  </li>
</ul>
<p>Miscellaneous:</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-V</b> : Version information</p>
<dl> 
<dt>•</dt> 

</dl>
<p><b>-U&lt;0-7&gt;</b> : Which Ubertooth device to use</p>
 <h2>DISCOVERING UNDISCOVERABLE DEVICES</h2>
<p>Classic Bluetooth piocnets are defined by the Lower Address Part (LAP) and Upper Address Part (UAP) of the master device. These are elements of the master device's Bluetooth Address (BD ADDR).</p>

<p>Consider the following BD ADDR:</p>

 
<pre>22:44:66:88:AA:BB
</pre> 
<p>The lower address part (LAP) is the lower 24 bits, so <b>88:AA:BB</b>. In the context of this tool, the value is written <b>88AABB</b>. The upper address part is the next 8 bits, so <b>66</b>. The <b>22:44</b> is called the Non-significant Address Part (NAP) and as you might imagine it is not significant.</p>

<p>In piconet following mode, the tool will recover LAP values from the air and attempt to calculate the UAP from those. It will go on to follow the piconet if it can recover the clock value. In survey mode, the tool will simply recover LAP and UAP values.</p>

<p>To convert LAP + UAP pairs back into Bluetooth addresses, do the reverse of the above. For example, if the tool recovers a LAP of 36A2B4 and a UAP of 98, the associated Bluetooth address is <b>??:??:98:36:A2:B4</b>. Any value can be substituted into the ?? slots and most Bluetooth tools will still work. For example, <b>hcitool name 00:00:98:36:A2:B4</b> will establish a connection to the device and return its name.</p>

<p>This attack works against discoverable and undiscoverable devices alike.</p>
 <h2>SEE ALSO</h2>
<p>ubertooth-scan(1): active device scanning and inquiry using Ubertooth and BlueZ</p>

<p>ubertooth(7): overview of Project Ubertooth</p>

<p>D. Spill and A. Bittau. &quot;BlueSniff: Eve Meets Alice and Bluetooth.&quot; USENIX WOOT 2007.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p>
 <h2>COPYRIGHT</h2>
<p>ubertooth-rx(1) is Copyright (c) 2010-2017 Michael Ossmann, Dominic Spill, and others. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>

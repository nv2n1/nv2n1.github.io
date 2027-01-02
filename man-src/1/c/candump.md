---
title: "candump(1)"
name: "candump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-candump/"
description: "candump – manual page for candump 2023.03-1build1"
---

<p>candump – manual page for candump 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>candump [options] &lt;CAN interface&gt;+</code></pre><h2>DESCRIPTION</h2>
<p>candump - dump CAN bus traffic.</p>
<dl> 
 
<dd>(use CTRL-C to terminate candump)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>(timestamp: (a)bsolute/(d)elta/(z)ero/(A)bsolute w date)</dd> 
<dt><b>-H</b></dt> 
<dd>(read hardware timestamps instead of system timestamps)</dd> 
<dt><b>-c</b></dt> 
<dd>(increment color mode level)</dd> 
<dt><b>-i</b></dt> 
<dd>(binary output - may exceed 80 chars/line)</dd> 
<dt><b>-a</b></dt> 
<dd>(enable additional ASCII output)</dd> 
<dt><b>-S</b></dt> 
<dd>(swap byte order in printed CAN data[] - marked with '`' )</dd> 
<dt><b>-s</b> &lt;level&gt;</dt> 
<dd>(silent mode - 0: off (default) 1: animation 2: silent)</dd> 
<dt><b>-l</b></dt> 
<dd>(log CAN-frames into file. Sets '-s 2' by default)</dd> 
<dt><b>-f</b> &lt;fname&gt;</dt> 
<dd>(log CAN-frames into file &lt;fname&gt;. Sets '-s 2' by default)</dd> 
<dt><b>-L</b></dt> 
<dd>(use log file format on stdout)</dd> 
<dt><b>-n</b> &lt;count&gt;</dt> 
<dd>(terminate after reception of &lt;count&gt; CAN frames)</dd> 
<dt><b>-r</b> &lt;size&gt;</dt> 
<dd>(set socket receive buffer to &lt;size&gt;)</dd> 
<dt><b>-D</b></dt> 
<dd>(Don't exit if a &quot;detected&quot; can device goes down)</dd> 
<dt><b>-d</b></dt> 
<dd>(monitor dropped CAN frames)</dd> 
<dt><b>-e</b></dt> 
<dd>(dump CAN error frames in human-readable format)</dd> 
<dt><b>-8</b></dt> 
<dd>(display raw DLC values in {} for Classical CAN)</dd> 
<dt><b>-x</b></dt> 
<dd>(print extra message infos, rx/tx brs esi)</dd> 
<dt><b>-T</b> &lt;msecs&gt;</dt> 
<dd>(terminate after &lt;msecs&gt; if no frames were received)</dd>
</dl>
<p>Up to 16 CAN interfaces with optional filter sets can be specified on the commandline in the form: &lt;ifname&gt;[,filter]*</p> <h3>Filters:</h3>
<dl> 
 
<dd>Comma separated filters can be specified for each given CAN interface:</dd> 
 
<dd>&lt;can_id&gt;:&lt;can_mask&gt;</dd> 
 
<dd>(matches when &lt;received_can_id&gt; &amp; mask == can_id &amp; mask)</dd> 
 
<dd>&lt;can_id&gt;~&lt;can_mask&gt;</dd> 
 
<dd>(matches when &lt;received_can_id&gt; &amp; mask != can_id &amp; mask)</dd> 
 
<dd>#&lt;error_mask&gt;</dd> 
 
<dd>(set error frame filter, see include/linux/can/error.h)</dd> 
 
<dd>[j|J]</dd> 
 
<dd>(join the given CAN filters - logical AND semantic)</dd>
</dl>
<p>CAN IDs, masks and data content are given and expected in hexadecimal values. When the can_id is 8 digits long the CAN_EFF_FLAG is set for 29 bit EFF format. Without any given filter all data frames are received ('0:0' default filter).</p>
<p>Use interface name 'any' to receive from all CAN interfaces.</p> <h2>EXAMPLES</h2>
<p>candump -c -c -ta can0,123:7FF,400:700,#000000FF can2,400~7F0 can3 can8</p>
<p>candump -l any,0~0,#FFFFFFFF</p>
<dl> 
 
<dd>(log only error frames but no(!) data frames)</dd>
</dl>
<p>candump -l any,0:0,#FFFFFFFF</p>
<dl> 
 
<dd>(log error frames and also all data frames)</dd>
</dl>
<p>candump vcan2,12345678:DFFFFFFF</p>
<dl> 
 
<dd>(match only for extended CAN ID 12345678)</dd>
</dl>
<p>candump vcan2,123:7FF</p>
<dl> 
 
<dd>(matches CAN ID 123 - including EFF and RTR frames)</dd>
</dl>
<p>candump vcan2,123:C00007FF</p>
<dl> 
 
<dd>(matches CAN ID 123 - only SFF and non-RTR frames)</dd>
</dl>

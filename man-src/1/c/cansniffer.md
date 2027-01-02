---
title: "cansniffer(1)"
name: "cansniffer"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cansniffer/"
description: "cansniffer – manual page for cansniffer 2023.03-1build1"
---

<p>cansniffer – manual page for cansniffer 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>cansniffer [can-interface]</code></pre><h2>DESCRIPTION</h2>
<p>cansniffer - volatile CAN content visualizer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>(quiet - all IDs deactivated)</dd> 
<dt><b>-r</b> &lt;name&gt;</dt> 
<dd>(read sniffset.name from file)</dd> 
<dt><b>-e</b></dt> 
<dd>(fix extended frame format output - no auto detect)</dd> 
<dt><b>-b</b></dt> 
<dd>(start with binary mode)</dd> 
<dt><b>-8</b></dt> 
<dd>(start with binary mode - for EFF on 80 chars)</dd> 
<dt><b>-B</b></dt> 
<dd>(start with binary mode with gap - exceeds 80 chars!)</dd> 
<dt><b>-c</b></dt> 
<dd>(color changes)</dd> 
<dt><b>-f</b> &lt;mode&gt;</dt> 
<dd>(CAN FD mode: 0 = OFF, 1 = ON, 2 = auto detect, default: 2)</dd> 
<dt><b>-t</b> &lt;time&gt;</dt> 
<dd>(timeout for ID display [x10ms] default: 500, 0 = OFF)</dd> 
<dt><b>-h</b> &lt;time&gt;</dt> 
<dd>(hold marker on changes [x10ms] default: 100)</dd> 
<dt><b>-l</b> &lt;time&gt;</dt> 
<dd>(loop time (display) [x10ms] default: 20)</dd> 
<dt>-?</dt> 
<dd>(print this help text)</dd>
</dl>
<p>Use interface name 'any' to receive from all can-interfaces.</p> <h3>commands that can be entered at runtime:</h3>
<dl> 
<dt>q&lt;ENTER&gt;</dt> 
<dd>- quit</dd> 
<dt>b&lt;ENTER&gt;</dt> 
<dd>- toggle binary / HEX-ASCII output</dd> 
<dt>8&lt;ENTER&gt;</dt> 
<dd>- toggle binary / HEX-ASCII output (small for EFF on 80 chars)</dd> 
<dt>B&lt;ENTER&gt;</dt> 
<dd>- toggle binary with gap / HEX-ASCII output (exceeds 80 chars!)</dd> 
<dt>c&lt;ENTER&gt;</dt> 
<dd>- toggle color mode</dd> 
<dt>@&lt;ENTER&gt;</dt> 
<dd>- toggle ASCII output (disabled for CAN FD by default)</dd> 
<dt>&lt;SPACE&gt;&lt;ENTER&gt;</dt> 
<dd>- force a clear screen</dd> 
<dt>#&lt;ENTER&gt;</dt> 
<dd>- notch currently marked/changed bits (can be used repeatedly)</dd> 
<dt>*&lt;ENTER&gt;</dt> 
<dd>- clear notched marked</dd> 
<dt>rMYNAME&lt;ENTER&gt;</dt> 
<dd>- read settings file (filter/notch)</dd> 
<dt>wMYNAME&lt;ENTER&gt;</dt> 
<dd>- write settings file (filter/notch)</dd> 
<dt>a&lt;ENTER&gt;</dt> 
<dd>- enable 'a'll SFF CAN-IDs to sniff</dd> 
<dt>n&lt;ENTER&gt;</dt> 
<dd>- enable 'n'one SFF CAN-IDs to sniff</dd> 
<dt>A&lt;ENTER&gt;</dt> 
<dd>- enable 'A'll EFF CAN-IDs to sniff</dd> 
<dt>N&lt;ENTER&gt;</dt> 
<dd>- enable 'N'one EFF CAN-IDs to sniff</dd>
</dl>
<p>+FILTER&lt;ENTER&gt; - add CAN-IDs to sniff</p>
<p><b>-FILTER</b>&lt;ENTER&gt; - remove CAN-IDs to sniff</p>
<p>FILTER can be a single CAN-ID or a CAN-ID/Bitmask:</p>
<dl> 
 
<dd>single SFF 11 bit IDs:</dd>
</dl>
<p>+1F5&lt;ENTER&gt; - add SFF CAN-ID 0x1F5</p>
<p><b>-42E</b>&lt;ENTER&gt; - remove SFF CAN-ID 0x42E</p>
<dl> 
 
<dd>single EFF 29 bit IDs:</dd>
</dl>
<p>+18FEDF55&lt;ENTER&gt; - add EFF CAN-ID 0x18FEDF55</p>
<p><b>-00000090</b>&lt;ENTER&gt; - remove EFF CAN-ID 0x00000090</p>
<dl> 
 
<dd>CAN-ID/Bitmask SFF:</dd>
</dl>
<p><b>-42E7FF</b>&lt;ENTER&gt; - remove SFF CAN-ID 0x42E (using Bitmask)</p>
<p><b>-500700</b>&lt;ENTER&gt; - remove SFF CAN-IDs 0x500 - 0x5FF</p>
<p>+400600&lt;ENTER&gt; - add SFF CAN-IDs 0x400 - 0x5FF</p>
<p>+000000&lt;ENTER&gt; - add all SFF CAN-IDs</p>
<p><b>-000000</b>&lt;ENTER&gt; - remove all SFF CAN-IDs</p>
<dl> 
 
<dd>CAN-ID/Bitmask EFF:</dd>
</dl>
<p><b>-0000000000000000</b>&lt;ENTER&gt; - remove all EFF CAN-IDs</p>
<p>+12345678000000FF&lt;ENTER&gt; - add EFF CAN IDs xxxxxx78</p>
<p>+0000000000000000&lt;ENTER&gt; - add all EFF CAN-IDs</p>
<p>if (id &amp; filter) == (sniff-id &amp; filter) the action (+/-) is performed, which is quite easy when the filter is 000 resp. 00000000 for EFF.</p>

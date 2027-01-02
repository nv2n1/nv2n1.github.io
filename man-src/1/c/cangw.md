---
title: "cangw(1)"
name: "cangw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cangw/"
description: "cangw – manual page for cangw 2023.03-1build1"
---

<p>cangw – manual page for cangw 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>cangw [options]</code></pre><h2>DESCRIPTION</h2>
<p>cangw - manage PF_CAN netlink gateway.</p> <h3>Commands:</h3>
<dl> 
<dt><b>-A</b></dt> 
<dd>(add a new rule)</dd> 
<dt><b>-D</b></dt> 
<dd>(delete a rule)</dd> 
<dt><b>-F</b></dt> 
<dd>(flush / delete all rules)</dd> 
<dt><b>-L</b></dt> 
<dd>(list all rules)</dd>
</dl> <h3>Mandatory:</h3>
<dl> 
<dt><b>-s</b> &lt;src_dev&gt;</dt> 
<dd>(source netdevice)</dd> 
<dt><b>-d</b> &lt;dst_dev&gt;</dt> 
<dd>(destination netdevice)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b></dt> 
<dd>(this is a CAN FD rule)</dd> 
<dt><b>-t</b></dt> 
<dd>(preserve src_dev rx timestamp)</dd> 
<dt><b>-e</b></dt> 
<dd>(echo sent frames - recommended on vcanx)</dd> 
<dt><b>-i</b></dt> 
<dd>(allow to route to incoming interface)</dd> 
<dt><b>-u</b> &lt;uid&gt;</dt> 
<dd>(user defined modification identifier)</dd> 
<dt><b>-l</b> &lt;hops&gt;</dt> 
<dd>(limit the number of frame hops / routings)</dd> 
<dt><b>-f</b> &lt;filter&gt;</dt> 
<dd>(set CAN filter)</dd> 
<dt><b>-m</b> &lt;mod&gt;</dt> 
<dd>(set Classical CAN frame modifications)</dd> 
<dt><b>-M</b> &lt;MOD&gt;</dt> 
<dd>(set CAN FD frame modifications)</dd> 
<dt><b>-x</b> &lt;from_idx&gt;:&lt;to_idx&gt;:&lt;result_idx&gt;:&lt;init_xor_val&gt;</dt> 
<dd>(XOR checksum)</dd> 
<dt><b>-c</b> &lt;from&gt;:&lt;to&gt;:&lt;result&gt;:&lt;init_val&gt;:&lt;xor_val&gt;:&lt;crctab[256]&gt;</dt> 
<dd>(CRC8 cs)</dd> 
<dt><b>-p</b> &lt;profile&gt;:[&lt;profile_data&gt;]</dt> 
<dd>(CRC8 checksum profile &amp; parameters)</dd>
</dl>
<p>Values are given and expected in hexadecimal values. Leading 0s can be omitted.</p> <h3>&lt;filter&gt; is a &lt;value&gt;&lt;mask&gt; CAN identifier filter:</h3>
<dl> 
<dt>&lt;can_id&gt;:&lt;can_mask&gt;</dt> 
<dd>(matches when &lt;received_can_id&gt; &amp; mask == can_id &amp; mask)</dd> 
<dt>&lt;can_id&gt;~&lt;can_mask&gt;</dt> 
<dd>(matches when &lt;received_can_id&gt; &amp; mask != can_id &amp; mask)</dd>
</dl>
<p>&lt;mod&gt; is a Classical CAN frame modification instruction consisting of &lt;instruction&gt;:&lt;can_frame-elements&gt;:&lt;can_id&gt;.&lt;can_dlc&gt;.&lt;can_data&gt;</p>
<dl> 
<dt>&lt;instruction&gt;</dt> 
<dd>is one of 'AND' 'OR' 'XOR' 'SET'</dd> 
<dt>&lt;can_frame-elements&gt;</dt> 
<dd>is _one_ or _more_ of 'I'dentifier 'L'ength 'D'ata</dd> 
<dt>&lt;can_id&gt;</dt> 
<dd>is an u32 value containing the CAN Identifier</dd> 
<dt>&lt;can_dlc&gt;</dt> 
<dd>is an u8 value containing the data length code in hex (0 .. F)</dd> 
<dt>&lt;can_data&gt;</dt> 
<dd>is always eight(!) u8 values containing the CAN frames data</dd>
</dl>
<p>&lt;MOD&gt; is a CAN FD frame modification instruction consisting of &lt;instruction&gt;:&lt;canfd_frame-elements&gt;:&lt;can_id&gt;.&lt;flags&gt;.&lt;len&gt;.&lt;can_data&gt;</p>
<dl> 
<dt>&lt;instruction&gt;</dt> 
<dd>is one of 'AND' 'OR' 'XOR' 'SET'</dd> 
<dt>&lt;canfd_frame-elements&gt;</dt> 
<dd>is _one_ or _more_ of 'I'd 'F'lags 'L'ength 'D'ata</dd> 
<dt>&lt;can_id&gt;</dt> 
<dd>is an u32 value containing the CAN FD Identifier</dd> 
<dt>&lt;flags&gt;</dt> 
<dd>is an u8 value containing CAN FD flags (CANFD_BRS, CANFD_ESI)</dd> 
<dt>&lt;len&gt;</dt> 
<dd>is an u8 value containing the data length in hex (0 .. 40)</dd> 
<dt>&lt;can_data&gt;</dt> 
<dd>is always 64(!) u8 values containing the CAN FD frames data</dd>
</dl>
<p>The max. four modifications are performed in the order AND -&gt; OR -&gt; XOR -&gt; SET</p> <h3>Supported CRC 8 profiles:</h3>
<dl> 
<dt>Profile '1' (1U8)</dt> 
<dd>add one additional u8 value</dd> 
<dt>Profile '2' (16U8)</dt> 
<dd>add u8 value from table[16] indexed by (data[1] &amp; 0xF)</dd> 
<dt>Profile '3' (SFFID_XOR)</dt> 
<dd>add u8 value (can_id &amp; 0xFF) ^ (can_id &gt;&gt; 8 &amp; 0xFF)</dd>
</dl> <h2>EXAMPLES</h2>
<p>cangw -A -s can0 -d vcan3 -e -f 123:C00007FF -m SET:IL:333.4.1122334455667788</p>

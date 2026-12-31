---
title: "lecs(8)"
name: "lecs"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lecs/"
description: "les, bus – ATM LAN Emulation service demons"
---

<p>les, bus – ATM LAN Emulation service demons</p> <h2>SYNOPSIS</h2>
<pre><code>lecs [-l listen_address] [-f configuration_file] [-d ]</code></pre><h2>DESCRIPTION</h2>
<p>LE Service consists of three components: LAN Emulation Configuration Server (<b>lecs</b>), LAN Emulation Server ( <b><a href="/docs/linux/man/8-les/">les</a>(8)</b>) and Broadcast and Unknown Server (<b><a href="/docs/linux/man/8-bus/">bus</a>(8)</b>).</p>
<p><b>Lecs</b> implements the distribution of LECs to different emulated LANs. This is done by giving different LAN Emulation Server ATM addresses to LECs. Distribution is based on <b>lecs</b>'s configuration database and information provided by the LE client. It is not required that a <b>lecs</b> exists for all emulated LANs. It is possible to bypass this configuration phase by directly telling ATM address of the <b><a href="/docs/linux/man/8-les/">les</a>(8)</b> to the LEC.</p>
<p>Configuration file example for <b>lecs</b>: <br/>
</p>
<pre># Our ATM address (should be included to differentiate us from 
# e.g. LEC)
# Must be before ELAN definitions
470023000000030300010002010020ea000ae905
# ELAN name is inside brackets.
# Parameters below are for Ethernet type LE (Linux &amp; almost all 
# other LE clients)
[tut-lane1]
# Address of the LES
LES:=470023000000030300010002010020ea000ae901
# 802_3 or 802_5 (802_3 = Ethernet)
Type:=802_3
# 1515, 4544, 9234 or 18190 (1516= Ethernet)
Max_Frame:=1516
# ATM address for hosts that are guided to this ELAN. 
# Wildcard is x or X.
470023000000030300010002010020ea0005aax0
470023000000030000010002010020ea0005bx00
47.002300000003030001000201.00603E2FDX23.00
470023000000030300010002010020ea000Xxx00
DEFAULT
# Another ELAN, which has empty name
[asdf]
# This directive sets this elan as the default i.e. it will be
# included if LEC's configure request could not be matched to 
# other ELANs
#DEFAULT
LES= 470023000000030300010002010020ea000ae902
Type=Ethernet
</pre><p>Rules for finding ELAN definitions using information provided in LE_CONFIGURE_REQUEST and the configuration file are as follows:</p>

<pre>1. Find an entry where ELAN-NAME matches exactly and an 
   ATM address of the LEC is found in ELAN definition. 
   These are to match exactly with the information given in 
   LE_CONFIGURE_REQUEST. If ELAN-NAME is found, but ATM 
   address doesn't match then reject with reason &quot;Permission 
   denied&quot;.
2. Search for first ELAN which matches in type of emulated LAN, 
   maximum frame size and ATM address of the LEC.
3. If matching ELAN was not found, return default ELAN 
   definitions.
4. No match, so request is rejected with reason &quot;No 
   Configuration&quot;.</pre>
<p><br/>
<b>SIGHUP</b> restarts the server.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Reads the configuration file, dumps its contents and exits.</dd> 
<dt><b>-l </b><i>listen_address</i><b></b></dt> 
<dd>Use the <i>listen_address</i> to where wait connections.</dd> 
<dt><b>-f </b><i>configuration_file</i><b></b></dt> 
<dd>Use the specified configuration file instead of <b>.lecs_conf</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>.lecs_conf</b></dt> 
<dd>configuration file</dd>
</dl> <h2>BUGS</h2>
<p>Undocumented.</p> <h2>AUTHOR</h2>
<p>Marko Kiiskila, TUT &lt;carnil@cs.tut.fi&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-les/">les</a>(8), <a href="/docs/linux/man/8-atmsigd/">atmsigd</a>(8), <a href="/docs/linux/man/8-zeppelin/">zeppelin</a>(8)</p>

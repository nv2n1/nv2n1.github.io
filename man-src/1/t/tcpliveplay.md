---
title: "tcpliveplay(1)"
name: "tcpliveplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpliveplay/"
description: "tcpliveplay – Replays network traffic stored in a pcap file on live networks using new TCP connections"
---

<p><b>tcpliveplay</b> - Replays network traffic stored in a pcap file on live networks using new TCP connections</p> <h2>SYNOPSIS</h2>
<p>tcpliveplay [-flags] [-flag [value]] [--option-name[[=| ]value]] &lt;eth0/eth1&gt; &lt;file.pcap&gt; &lt;Destination IP [1.2.3.4]&gt; &lt;Destination mac [0a:1b:2c:3d:4e:5f]&gt; &lt;'random' dst port OR specify dport #&gt;</p><p>This program, 'tcpliveplay' replays a captured set of packets using new TCP connections with the captured TCP payloads against a remote host in order to do comprehensive vulnerability testing.</p><h2>DESCRIPTION</h2>
<p>The basic operation of tcpliveplay is it rewrites the given pcap file in a scheduled event format and responds with the appropriate packet if the remote host meets tcp protocal's SEQ/ACK expectation. Once expectations are met, then the local packets are sent with the same payload except with new tcp SEQ &amp; ACK numbers meeting the response from the remote hose.</p>
<p>The input pcap file are rewritten to start at the first encounter of the SYN packet for correct operation making this packet be the first action in the event schedule of local host doing the replay.</p>
<p>For more details, please see the Tcpreplay Manual at: http://tcpreplay.appneta.com</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>number</i>, <b>--dbug</b>=<i>number</i></dt> 
<dd>Enable debugging output. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 5</pre> The default <i>number</i> for this option is: <br/> 0 <p>If configured with --enable-debug, then you can specify a verbosity level for debugging output. Higher numbers increase verbosity.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-h</b>, <b>--less-help</b></dt> 
<dd>Display less usage information and exit.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>$$/</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.tcpliveplayrc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2012 Yazan Siam For support please use the tcpreplay-users@lists.sourceforge.net mailing list. The latest version of this software is always available from: http://tcpreplay.appneta.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Yazan Siam all rights reserved. This program is released under the terms of the Modified Berkeley Software Distribution License.</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpliveplay</b> option definitions.</p>

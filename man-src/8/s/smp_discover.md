---
title: "smp_discover(8)"
name: "smp_discover"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_discover/"
description: "smp_discover – invoke DISCOVER SMP function"
---

<p>smp_discover – invoke DISCOVER SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_discover [--adn] [--brief] [--cap] [--dsn] [--help] [--hex] [--ignore] [--interface=PARAMS] [--list] [--multiple] [--my] [--num=NUM] [--phy=ID] [--raw] [--sa=SAS_ADDR] [--summary] [--verbose] [--version] [--zero] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends one or more SAS Serial Management Protocol (SMP) DISCOVER function requests to an SMP target and decodes or outputs the responses. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>If the <i>--phy=ID</i> option is not given then <i>--summary</i> is assumed. When <i>--summary</i> is given or assumed, this utility shows the disposition of each active expander phy in table form. One row is shown for each phy and is described in the SINGLE LINE PER PHY FORMAT section below. For this purpose disabled expander phys and those with errors are considered &quot;active&quot; and can be suppressed from the output by adding the <i>--brief</i> option.</p>
<p>Rather than supply options and <i>SMP_DEVICE[,N]</i> on every invocation some can be supplied via environment variables. See the section on ENVIRONMENT VARIABLES below.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-A</b>, <b>--adn</b></dt> 
<dd>causes the &quot;attached device name&quot; field to be output when the <i>--multiple</i> or <i>--summary</i> option is also given. See the section below on SINGLE LINE PER PHY FORMAT. Note the &quot;attached device name&quot; field was added is SAS-2.</dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>reduce the decoded response output. If used twice will exit if there is no attached device (after outputting that). When used with <i>--multiple</i>, unattached phys are not listed; when used twice, trims attached phys output.</dd> 
<dt><b>-c</b>, <b>--cap</b></dt> 
<dd>decode and print phy capabilities bits fields (see SNW-3 in draft). Each expander phy has three of these fields: programmed, current and attached. By default these fields are only printed out in hex, or not at all if the <i>--brief</i> option is given or implied. Of the three the attached phy capability field is probably the most interesting. If the <i>--verbose</i> option is given, then the various &quot;G&quot; identifiers are expanded (e.g. instead of &quot;G4:&quot; it prints &quot;G4 (12 Gbps):&quot;).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-D</b>, <b>--dsn</b></dt> 
<dd>outputs the device slot number at the end of each summary line. In summary mode one line is output per expander phy. It is output in the form &quot;dsn=&lt;val&gt;&quot; where &lt;val&gt; is decimal in the range from 0 to 254 inclusive. It is not output if it is not available or has the value 255. An expander typically contains a SES device which yields device slot numbers in its Additional Element Status diagnostic page.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-i</b>, <b>--ignore</b></dt> 
<dd>sets the Ignore Zone Group bit in the SMP Discover request. Expander phys hidden by zoning will appear as &quot;phy vacant&quot; unless this option is given.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>list attributes in &quot;name=value&quot; form, one entry per line.</dd> 
<dt><b>-m</b>, <b>--multiple</b></dt> 
<dd>loops over multiple phys within SMP target (typically an expander) and does a DISCOVER request and outputs a one line summary. Phy 0 is queried first, then phy 1, continuing until an error occurs. The starting phy and the number of phys &quot;discovered&quot; can be controlled by <i>--phy=ID</i> and <i>--num=NUM</i>. If <i>--brief</i> is given then there is no output for phys that indicate there is no attached device. When this option is used twice then multi-line output is produced for each phy. See the section below on SINGLE LINE PER PHY FORMAT.</dd> 
<dt><b>-M</b>, <b>--my</b></dt> 
<dd>outputs my (this expander's) SAS address in hex (prefixed by &quot;0x&quot;). This is obtained from the DISCOVER response of phy id 0 (unless <i>--phy=ID</i> is given). The expander's SAS address is typically available even if a phy is not connected, &quot;vacant&quot; or disabled. This option overrides most other options (e.g. overrides <i>--multiple</i> and <i>--summary</i> options).</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM</i></dt> 
<dd>number of phys to fetch, starting at <i>--phy=ID</i> when the <i>--multiple</i> option is given. The default value is 0 which is interpreted as &quot;the rest&quot; (i.e. until a &quot;phy does not exist&quot; function result is received). This option is ignored in the absence of the <i>--multiple</i> option.</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254. If this option is not given then the <i>--summary</i> option is assumed.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-S</b>, <b>--summary</b></dt> 
<dd>output a multi line summary, with one line per active phy. Checks all phys (or less is <i>--num=NUM</i> is given), starting at phy 0 (unless <i>--phy=ID</i> is given). Equivalent to '--multiple --brief' ('-mb'). See the section below on SINGLE LINE PER PHY FORMAT. If the <i>--phy=ID</i> is not given then this option is assumed.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zero</b></dt> 
<dd>zero the Allocated Response Length field in the request. This option also zeros the Request Length field in the request. This is required for strict SAS-1.1 compliance. However this option should not be given in SAS-2 and later; if it is given an abridged response may result.</dd>
</dl> <h2>SINGLE LINE PER PHY FORMAT</h2>
<p>The <i>--summary</i> option causes SMP DISCOVER responses to be compressed to a header followed by one line per phy. To save space SAS addresses are shown in hex without a '0x' prefix or 'h' suffix. The header line gives the SAS address of the SMP target itself and assumes it is an expander.</p>
<p>Each line starts with &quot; phy &lt;n&gt;:&quot; where &lt;n&gt; is the phy identifier (and they are origin zero). That is followed by the routing attribute represented by a single letter which is either &quot;D&quot; for direct routing, &quot;S&quot; for subtractive routing, &quot;T&quot; or &quot;U&quot;. Both &quot;T&quot; and &quot;U&quot; imply table routing, the difference is that if REPORT GENERAL indicates &quot;table to table supported&quot; then &quot;U&quot; is output to indicate that phy can be part of an enclosure <b>universal</b> port; otherwise &quot;T&quot; is used. Next comes the negotiated physical link rate which is either &quot;disabled&quot;, &quot;reset problem&quot; or &quot;spinup hold&quot;. Other states are mapped to &quot;attached&quot;. This includes enabled phys with nothing connected which appear as &quot;attached:[0000000000000000:00]&quot;.</p>
<p>Information shown between the brackets is for the attached device. Phys that are connected display something like: &quot;attached:[5000c50000520a2a:01 &quot; where the first number is the attached SAS address (in hex) and the second number is the attached device's phy identifier. If the attached device type is other than a SAS or SATA device then one of these abbreviations is output: &quot;exp&quot; (for expander), &quot;fex&quot; (for fanout expander) or &quot;res&quot; (for unknown attached device type). If a phy is flagged as &quot;virtual&quot; then the letter &quot;V&quot; appears next. Next are the protocols supported by the attached device which are shown as &quot;i(&lt;list&gt;)&quot; for initiator protocols and/or &quot;t(&lt;list&gt;)&quot; for target protocols. The &lt;list&gt; is made up of &quot;PORT_SEL&quot;, &quot;SSP&quot;, &quot;STP&quot;, &quot;SMP&quot; and &quot;SATA&quot; with &quot;+&quot; used as a separator. For example a SAS host adapter will most likely appear as: &quot;i(SSP+STP+SMP)&quot;. This completes the information about the attached phy, hence the closing right bracket.</p>
<p>If appropriate, the negotiated physical link rate is shown in gigabits per second. Here is an example of a line for expander phy identifier 11 connected to a SATA target (or SATA &quot;device&quot; to use the t13.org term):</p>
<p> <br/> phy 11:T:attached:[500605b000000afb:00 t(SATA)] 1.5 Gbps</p>
<p>If the expander has zoning enabled (i.e. REPORT GENERAL response bit for 'zoning enabled' is set) and a phy's zone group is other than zg 1 then the phy's zone group is shown (e.g. &quot;ZG:2&quot;).</p>
<p>If the <i>--adn</i> option is given then after the attached SAS address and the attached device's phy identifier are output an extra field is inserted containing the &quot;attached device name&quot; field. For a SAS disk this should be its target device name (in NAA-5 format) and for a SATA disk its WWN (if provided, also in NAA-5 format). Also when the <i>--adn</i> option is given the phy speed and zone group are not output in order to keep the line length reasonable.</p>
<p>If the <i>--dsn</i> option is given and device slot number information is available for the current phy, then &quot;dsn=&lt;num&gt;&quot; is appended to the line. Device slot numbers range from 0 to 254 with 255 meaning there is no corresponding slot so it is not listed.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>If <i>SMP_DEVICE[,N]</i> is not given then the SMP_UTILS_DEVICE environment variable is checked and if present its contents are used instead.</p>
<p>If the SAS address (of the SMP target) is not given and it is required (i.e. it is not implicit in <i>SMP_DEVICE[,N]</i>) then the SMP_UTILS_SAS_ADDR environment variable is checked and if present its contents are used as the SAS address. SAS addresses are usually given in hex indicated by a leading '0x' or trailing 'h'.</p>
<p>A device slot number (dsn) is important for establishing the relationship between an expander phy and a SES array element. Newer expanders (e.g. SAS-3) support dsn_s in the DISCOVER (and DISCOVER LIST) functions. These can be shown, if available, with the --dsn option to smp_discover and smp_discover_list utilities.. To ease typing that option often, the SMP_UTILS_DSN environment variableriable, if present, has the same effect.</p> <h2>NOTES</h2>
<p>In SAS-2 and later both the DISCOVER and DISCOVER LIST functions are available. The DISCOVER LIST function should be favoured for several reasons: its response can hold up to 40 descriptors each describing the state of one expander phy. The vast majority of expander chips on the market support 36 phys or less so one DISCOVER LIST response will summarize the states of all its phys. With the DISCOVER function only one expander phy's state is returned in its response. Other advantages of the DISCOVER LIST function are its &quot;phy filter&quot; and &quot;descriptor type&quot; function request fields.</p> <h2>EXAMPLES</h2>
<p>See &quot;Examples&quot; section in http://sg.danny.cz/sg/smp_utils.html</p> <h2>CONFORMING TO</h2>
<p>The SMP DISCOVER function was introduced in SAS-1, with small additions in SAS-1.1 . There were a large number of additions in SAS-2 . After SAS-2 the protocol sections of SAS were split into another document series known as the SAS Protocol Layer (SPL) and it was standardized as SPL ANSI INCITS 476-2011. Next came SPL-2 which was standardized as SPL-2 ANSI INCITS 505-2013. Then came SPL-3 which was standardized as SPL-3 ANSI INCITS 492-2015. SPL-4 is near standardization and its most recent draft is spl4r13.pdf while SPL-5 work has started and its most recent draft is spl5r03.pdf.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2018 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_discover_list, smp_phy_control</b></p>

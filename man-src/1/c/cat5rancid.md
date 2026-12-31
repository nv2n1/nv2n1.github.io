---

title: "cat5rancid(1)"
name: "cat5rancid"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cat5rancid/"
description: "rancid – Cisco configuration filter"
---

<p>rancid – Cisco configuration filter</p> <h2>SYNOPSIS</h2>
<pre><code>rancid [-dlCV] [-t device_type] (-f filename | hostname)
rancid [-dhlCV] -t device_type (-f filename | hostname)</code></pre><h2>DESCRIPTION</h2>
<p><b>rancid</b> is a collection of <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) scripts which use the login scripts (see <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1)) to login to a device, execute commands to display the configuration, etc, then filters the output for formatting, security, and so forth. <b>rancid's</b> product is a file with the name of it's last argument plus the suffix .new. For example, <i>hostname.new</i>.</p>
<p><b>rancid</b> is a <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) script that operates much like the vendor-specific <b>rancid</b> script of pre-3.0 releases, but is generic and will eventually obsolete the vendor-specific <b>rancid</b> scripts. It uses the device_type specified with the -t option to look-up a device description (see <b><a href="/docs/linux/man/5-rancid-types-conf/">rancid.types.conf</a></b>(5)) that defines what it does to collect and process device information.</p>
<p>There are scripts complementary to <b>rancid</b> for other platforms and/or manufacturers that are supported by <b><a href="/docs/linux/man/1-rancid/">rancid</a></b>(1). Briefly, these are:</p>

<dl> 
<dt><b>agmrancid</b></dt> 
<dd>Cisco Anomaly Guard Module (AGM)</dd> 
<dt><b>arancid</b></dt> 
<dd>Alteon WebOS switches</dd> 
<dt><b>brancid</b></dt> 
<dd>Bay Networks (nortel)</dd> 
<dt><b>cat5rancid</b></dt> 
<dd>Cisco catalyst switches</dd> 
<dt><b>cssrancid</b></dt> 
<dd>Cisco content services switches</dd> 
<dt><b>erancid</b></dt> 
<dd>ADC-kentrox EZ-T3 mux</dd> 
<dt><b>f5rancid</b></dt> 
<dd>F5 BigIPs</dd> 
<dt><b>rancid</b></dt> 
<dd>The generic rancid script; supporting Allied Telesis AW+ devices, Arbor Networks Appliances, Arista EOS, Ciena Waverserver, Cisco IOS, Cisco IOS-XR, Cisco NX-OS, Cisco WLC, (some) Dell switches, Extreme switches, Fortinet firewalls, Force10 (aka Dell NOS9), Foundry (aka some Brocade) devices, FRR Routing S/W (formerly Quagga or Zebra), Juniper JunOS and JunOS EVO, Nokia (Alcatel-Lucent) SR OS, and UBNT Edgemax and EdgeRouter, and SMC (some Dell switches). It uses the device O/S modules for parsing routines as determined by the <b><a href="/docs/linux/man/5-rancid-types-conf/">rancid.types.conf</a></b>(5) file(s). Also see <b><a href="/docs/linux/man/3-rancid/">rancid</a></b>(3) for details.</dd> 
<dt><b>hrancid</b></dt> 
<dd>HP Procurve Switches</dd> 
<dt><b>htranicd</b></dt> 
<dd>Hitachi Routers</dd> 
<dt><b>jerancid</b></dt> 
<dd>Juniper Networks E-series</dd> 
<dt><b>mrancid</b></dt> 
<dd>MRTd</dd> 
<dt><b>nrancid</b></dt> 
<dd>Netscreen firewalls</dd> 
<dt><b>nsrancid</b></dt> 
<dd>Netscaler</dd> 
<dt><b>rivrancid</b></dt> 
<dd>Riverstone</dd> 
<dt><b>rrancid</b></dt> 
<dd>Redback</dd> 
<dt><b>trancid</b></dt> 
<dd>Netopia sDSL/T1 routers</dd> 
<dt><b>xirancid</b></dt> 
<dd>Xirrus arrays</dd>
</dl>
<p>If <b>rancid</b> is run for a device type whose script, as defined in <b>rancid.types.base</b> or <b>rancid.types.conf,</b> is not <b>rancid,</b> then that script will be <b>exec(2)</b>'d.</p>
<p>The command-line options are as follows:</p>
<dl> 
<dt><b>-C</b></dt> 
<dd>Prints the login command that would be used to collect data from the device.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints package name and version strings.</dd> 
<dt><b>-d</b></dt> 
<dd>Display debugging information.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a usage line and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>Display somewhat less debugging information.</dd> 
<dt><b>-t</b></dt> 
<dd>Device type, of the given host or file, that is defined in <b>rancid.types.base</b> or <b>rancid.types.conf .</b></dd> 
<dt><b>-f</b></dt> 
<dd><b>rancid</b> should interpret the next argument as a filename which contains the output it would normally collect from the device ( <i>hostname</i>) with <i><a href="/docs/linux/man/1-clogin/">clogin</a></i>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-control_rancid/">control_rancid</a></b>(1), <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1), <b><a href="/docs/linux/man/5-rancid-conf/">rancid.conf</a></b>(5), <b><a href="/docs/linux/man/5-rancid-types-conf/">rancid.types.conf</a></b>(5), <b><a href="/docs/linux/man/3-rancid/">rancid</a></b>(3)</p> <h2>CAVEATS</h2>
<p>Cisco IOS offers a DHCP server that maintains a text database which can be stored remotely or on local storage. If stored locally, the file changes constantly and causes constant diffs from rancid. If this file's name ('ip dhcp database') matches the regex dhcp_[^[:space:].].txt, it will be filtered.</p>
<p>For Catalyst switches running CatOS, type <b>cat5,</b> the prompt must end with '&gt;'. <b><a href="/docs/linux/man/1-clogin/">clogin</a></b>(1) looks for '&gt;' to determine when a login is successful. For example:</p>

<pre>cat5k&gt;
cat5k&gt; enable
Password: 
cat5k&gt; (enable) </pre><p><b>rancid</b> works on Cisco Catalyst 1900 series switches that are running Enterprise Edition software. This software provides a menu at connection time that allows a command line interface to be used by entering 'K' at the prompt.</p>

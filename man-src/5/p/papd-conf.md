---
title: "papd.conf(5)"
name: "papd-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-papd-conf/"
description: "papd.conf – Configuration file used by papd to determine the configuration of printers used by the Netatalk printing daemon"
---

<p>papd.conf – Configuration file used by papd to determine the configuration of printers used by the Netatalk printing daemon</p> <h2>Description</h2>
<p><b>papd.conf</b> is the configuration file used by papd to configure the printing services offered by netatalk. <i>papd</i> shares the same defaults as lpd on many systems. One notable exception is Solaris.</p>
<p>The format of papd.conf is derived from <b>printcap</b>(5) and can contain configurations for one or more printers. Any line not prefixed with <i>#</i> is interpreted. The configuration lines are composed like this:</p>
<p><i>printername:[options]</i></p>
<p>On systems running a System V printing system, the simplest case is to have either no papd.conf, or to have one that has no active lines. In this case, <b>atalkd</b> should auto-discover the local printers on the machine. Please note that you can split lines with a <i>\</i> (backslash).</p>
<p>printername may be just a name (<i>Printer 1</i>), or it may be a full name in nbp_name format (<i>Printer 1:LaserWriter@My Zone</i>).</p>
<p>Systems using a BSD printing system should make use of a pipe to the printing command in question within the <i>pr</i> option (e.g. <i>pr=|/usr/bin/lpr</i>).</p>
<p>When CUPS support is compiled in, then <i>cupsautoadd</i> as the first entry in papd.conf will automatically configure and make all CUPS printers available to papd (customizable – see below). This can be overwritten for individual printers by subsequently adding individual entries using the CUPS queue name as <i>pr</i> entry. Note: CUPS support is mutually exclusive with System V support described above.</p>
<p>The possible options are colon delimited (<i>:</i>), and lines must be terminated with colons. The available options and flags are:</p>
<p><b>am=(uams list)</b></p> <p>The <b>am</b> option allows specific UAMs to be specified for a particular printer. It takes effect when authentication is enabled via <b>ca</b> or <b>sp</b>. Note: possible values are <i>uams_guest.so</i> and <i>uams_clrtxt.so</i> only. The first method requires a valid username, but no password. The second requires both a valid username and the correct password.</p> <p><b>ca=(path)</b></p> <p>Enables CAP-style authenticated printing. The path specifies a directory where authenticated print jobs are staged. Implicitly enables authentication for the printer.</p> <p><b>co=(CUPS options)</b></p> <p>The <i>co</i> option allows options to be passed through to CUPS (e.g. <i>co=“protocol=TBCP”</i> or <i>co=“raw”</i>).</p> <p><b>cupsautoadd[:type][@zone]</b></p> <p>If used as the first entry in papd.conf this will share all CUPS printers via papd. type/zone settings as well as other parameters assigned to this special shared printer will apply to all CUPS printers. Unless the <i>pd</i> option is set, the CUPS PPDs will be used. To overwrite these global settings for individual printers simply add them subsequently to papd.conf and assign different settings.</p> <p><b>fo</b></p> <p>If present, this flag enables a hack to translate line endings originating from pre-Mac OS X LaserWriter drivers to let <i>foomatic-rip</i> recognize foomatic PPD options set in the printer dialog. Attention: Use with caution since this might corrupt binary print jobs!</p> <p><b>op=(operator)</b></p> <p>This specifies the operator name, for lpd spooling. Default value is “operator”.</p> <p><b>pa=(appletalk address)</b></p> <p>Allows specification of AppleTalk addresses. Usually not needed.</p> <p><b>pd=(path to ppd file)</b></p> <p>Specifies a particular PPD (printer description file) to associate with the selected printer.</p> <p><b>pr=(lpd/CUPS printer name or pipe command)</b></p> <p>Sets the <i>lpd</i> or <i>CUPS</i> printer that this is spooled to. Default value is “lp”.</p> <p><b>sp</b></p> <p>If present, this flag enables PSSP authenticated printing. Implicitly enables authentication for the printer.</p> <h2>Examples</h2>
<p>Unless CUPS support has been compiled in (which is default from Netatalk 2.0 on) one simply defines the lpd queue in question by setting the <b>pr</b> parameter to the queue name, in the following example “ps”. If no <b>pr</b> parameter is set, the default printer will be used.</p> <h3>Example: papd.conf System V printing system examples</h3>
<p>The first spooler is known by the AppleTalk name Mac Printer Spooler, and uses a PPD file located in <i>/usr/share/lib/ppd</i>. In addition, the user mcs will be the owner of all jobs that are spooled. The second spooler is known as HP Printer and all options are the default.</p>
<dl> 
 
<dd> <pre>Mac Printer Spooler:\
   :pr=ps:\
   :pd=/usr/share/lib/ppd/HPLJ_4M.PPD:\
   :op=mcs:
HP Printer:\
   :
</pre> </dd>
</dl>
<p>An alternative to the technique outlined above is to direct papd’s output via a pipe into another program. Almost any printing system can be driven using this mechanism.</p> <h3>Example: papd.conf examples using pipes</h3>
<p>The first spooler is known as HP 8100. It pipes the print job to <i>/usr/bin/lpr</i> for printing. PSSP authenticated printing is enabled, as is CAP-style authenticated printing. Both methods support guest and cleartext authentication as specified by the ‘<b>am</b>’ option. The PPD used is <i>/etc/atalk/ppds/hp8100.ppd</i>.</p>
<dl> 
 
<dd> <pre>HP 8100:\
   :pr=|/usr/bin/lpr -Plp:\
   :sp:\
   :ca=/tmp/print:\
   :am=uams_guest.so,uams_clrtxt.so:\
   :pd=/etc/atalk/ppds/hp8100.ppd:
</pre> </dd>
</dl>
<p>Starting with Netatalk 2.0, direct CUPS integration is available. In this case, defining only a queue name as <b>pr</b> parameter won’t invoke the SysV lpd daemon but uses CUPS instead. Unless a specific PPD has been assigned using the <b>pd</b> switch, the PPD configured in CUPS will be used by <b>papd</b>, too.</p>
<p>There exists one special share named “cupsautoadd”. If this is present as the first entry then all available CUPS queues will be served automatically using the parameters assigned to this global share. But subsequent printer definitions can be used to override these global settings for individual spoolers.</p> <h3>Example: papd.conf CUPS examples</h3>
<p>The first entry sets up automatic sharing of all CUPS printers. All those shares appear in the zone “1st floor” and since no additional settings have been made, they use the CUPS printer name as NBP name and use the PPD configured in CUPS. The second entry defines different settings for one single CUPS printer. Its NBP name is differing from the printer’s name and the registration happens in another zone.</p>
<dl> 
 
<dd> <pre>cupsautoadd@1st floor:op=root:
Boss' LaserWriter@2nd floor:\
   :pr=laserwriter-chief:
</pre> </dd>
</dl> <h2>Caveats</h2>
<p>If you are using more than 15 printers in your network, you must specify AppleTalk zones for the papd printer configurations. Otherwise, only some of the printers may appear in the Chooser on Mac clients.</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-papd/">papd</a>(8), atalkd.conf(5), lpd(8), lpoptions(8)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>

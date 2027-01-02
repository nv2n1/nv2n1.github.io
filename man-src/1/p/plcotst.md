---
title: "plcotst(1)"
name: "plcotst"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcotst/"
description: "plcotst – PLC One-Time Self-Test Manager"
---

<p>plcotst – PLC One-Time Self-Test Manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcotst [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Manage the PLC One-Time Self-Test feature on Atheros powerline devices. Normally, selftest is performed once, on startup at the factory, but it can also be configured and run again using this utility. Selftest results are stored by the firmware and can be read using this utility, as well. The selftest is configured when configuration options are specified on the command line; otherwise, selftest results are read or cleared.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b><i> version</i></dt> 
<dd>Configuration version number. Permitted values are <b>0</b> through <b>255</b>. The default is <b>0</b>. This option applies to both selftest configuration and selftest results.  </dd> 
<dt>-<b>C</b></dt> 
<dd>Clear stored selftest results. This option clears stored selftest results. This option implies selftest results and supercedes options <b>-d</b>, <b>-f</b>, <b>-m</b>, <b>-r</b> and <b>-R</b>, if present on the command line.  </dd> 
<dt>-<b>d</b><i> seconds</i></dt> 
<dd>Delay selftest after reboot. Permitted delay times are <b>0</b> through <b>UINT_MAX</b> seconds. The default is <b>0</b> seconds. This option implies selftest configuration and supercedes option <b>-C</b>, if present on the command line.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>f</b><i> count</i></dt> 
<dd>Run the flash memory selftest <i>count</i> times. Valid values are <b>0</b> through <b>UINT_MAX</b>. The default is <b>0</b> which effectively suppresses the test. This option implies selftest configuration and supercedes option <b>-C</b>, if present on the command line.  </dd> 
<dt>-<b>m</b><i> count</i></dt> 
<dd>Run the memory selftest <i>count</i> times. Valid values are <b>0</b> through <b>UINT_MAX</b>. The default is <b>0</b> which suppresses effectively the test. This option implies selftest configuration and supercedes option <b>-C</b>, if present on the command line.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r</b><i> flag</i></dt> 
<dd>Run selftest after reboot. Permitted values are <b>0</b> through <b>255</b>. Expected values are <b>0</b> for <b>false</b> and <b>1</b> for <b>true</b>. The default is <b>1</b>. If the memory test <i>count</i> and flash test <i>count</i> are both <b>0</b> no testing will occur when the time comes. This option implies selftest configuration and supercedes option <b>-C</b>, if present on the command line.  </dd> 
<dt>-<b>R</b><i> flag</i></dt> 
<dd>Reset device after selftest. Permitted values are <b>0</b> through <b>255</b>. Expected values are <b>0</b> for <b>false</b> and <b>1</b> for <b>true</b>. The default is <b>0</b>. This option applies to selftest configuration only and supercedes option <b>-C</b>, if present on the command line.  </dd> 
<dt>-<b>t </b><i>timeout</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The Ethernet hardware address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. as explained in the <b>DEVICES</b> section.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example prints stored test results for the local device on stdout because no options are specified on the command line.</p>

<p> <br/> # plcotst</p>

<p>The next example prints stored test results for remote device <b>00:B0:52:BA:BE:DE</b> and clears them afterwards.</p>

<p> <br/> # plcotst -C</p>

<p>The next example configures the PLC selftest to wait <b>5</b> seconds before execution because option <b>-d</b> is present. It also configures the selftest to reset the device after execution because option <b>-R</b> is present</p>

<p> <br/> # plcotst -d 5 -R</p>
 <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>Powerline Firmware Technical Reference Manual</i> for more information about firmware selftest.</p>
 <h2>DISCLAIMER</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

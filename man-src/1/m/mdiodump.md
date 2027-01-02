---
title: "mdiodump(1)"
name: "mdiodump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdiodump/"
description: "mdiodump – Qualcomm Atheros MDIO Custom Module Analyser"
---

<p>mdiodump – Qualcomm Atheros MDIO Custom Module Analyser</p>
 <h2>SYNOPSIS</h2>
<pre><code>mdiodump [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read one or more binary MDIO program files and output MDIO instructions on stdout. These instructions are suitable as input to program <b>mdioblock</b> which outputs MDIO programs. See the <b>mdioblock</b> manpage for more information.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>PLC</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>s</b></dt> 
<dd>Print summary information on stdout instead of MDIO instructions.  </dd> 
<dt>-<b>t </b><i>phy_type</i></dt> 
<dd>Specify the PHY chipset that this MDIO module will be used with. The only supported option arguments are &quot;ar8236&quot; and &quot;generic&quot;. Argument &quot;ar8236&quot; indicates that the MDIO register instructions are Atheros AR8236 specific. The AR8236 supports special MDIO registers and instructions in addition to generic MDIO registers and instructions. The default is &quot;generic&quot; which displays instructions as standard MDIO instructions. This option and option <b>-b</b> are mutually exclusive.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option causes mdiodump to display every MDIO command present instead of just the simulation summary.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The MDIO custom module file to operate on.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros <i>HomePlug AV Firmware Technical Reference Manual</i> for information about generic MDIO register instruction. See the Qualcomm Atheros <i>AR8236 Six-Port Fast Ethernet Switch Data Sheet</i> for detailed information about AR8236 specific MDIO registers and instructions.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kmod</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>int6kmdio2</b>(<b>1</b>), <b>mdioblock</b>(<b>1</b>), <b>mdioblock2</b>(<b>1</b>), <b>mdiogen</b>(<b>1</b>), <b>plcmdio16</b>(<b>1</b>), <b>plcmdio32</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Nathaniel Houghton <br/> Charles Maier <br/> Marc Bertola</p>

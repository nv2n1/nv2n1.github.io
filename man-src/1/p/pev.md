---
title: "pev(1)"
name: "pev"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pev/"
description: "pev – Qualcomm Atheros Plug-in Electric Vehicle Emulator"
---

<p>pev – Qualcomm Atheros Plug-in Electric Vehicle Emulator</p>
 <h2>SYNOPSIS</h2>
<pre><code>pev [options]</code></pre><h2>DESCRIPTION</h2>
<p>Emulate the PEV part of the HomePlug AV Signal Level Attentuation Characterization (SLAC) protocol where a <b>PEV</b> is a &quot;<b>Plug-in Electric Vehicle</b>&quot; and an <b>EVSE</b> is an &quot;<b>Electric Vehicle Supply Equipment</b>&quot; or charging station. This program will remain active until it detects and connects to an available EVSE-HLE on the powerline network. Once connected, it charges a virtual vehicle for about 10 seconds then disconnects and terminates. See the <i>HomePlug Green PHY Specification Release Version 1.1</i> for more information on this protocol.</p>

<p>Signal Level Attenuation Characterization (SLAC) enables a station to measure the signal level of its transmission at other stations in the network. It is designed for automotive applications where there are multiple plug-in vehicle (PEVs) and electric vehicle supply equipment (EVSE) on the network. The PEV signal level is measured at multiple EVSEs to determine which EVSE the PEV is actually plugged into. The process leading to this determination is called &quot;<b>Green PHY PEV-EVSE Association</b>&quot; (GreenPPEA).</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b></dt> 
<dd>Print the PEV-HLE configuration profile on stdout. The configuration profile specifies program defaults in a format that you, as a user, can edit and save. Use options <b>-p</b> and <b>-s</b> to read named profiles and sections.  </dd> 
<dt>-<b>C</b></dt> 
<dd>Compare confirmation counter and warn (or exit - if <b>-x</b> is givenv) if a mismatch is detected.  </dd> 
<dt>-<b>d</b></dt> 
<dd>Print the contents of the PEV-HLE session variable on stdout. The session variable is an program data structure that stores information passed between the PEV-HLE and EVSE-HLE during SLAC association. This option is used to inspect and veriify information relevant to the process. <p>If the program was compiled with variable SLAC_DEBUG defined then this option also prints MME message fields before messages are sent or after they are received. Interested parties can follow along in the source code.</p>  </dd> 
<dt>-<b>i</b></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>K</b></dt> 
<dd>Skip the step which sets the Network Membership Key and focus on sounding only.  </dd> 
<dt>-<b>l</b></dt> 
<dd>Normally, this tool exits after one run. Use this parameter to loop indefinitely. Note, that this parameter has inverse logic compared to <b>evse</b> tool.  </dd> 
<dt>-<b>p </b><i>profile</i></dt> 
<dd>The PEV-HLE configuration profile name. The program will supply default values for missing profile elements. See the example profile shown below. The default profile name is &quot;<b>pev.ini</b>&quot;.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Enter quiet mode. Progress messages are suppressed.  </dd> 
<dt>-<b>s </b><i>section</i></dt> 
<dd>The configuration profile section name. The program will supply default values for missing configuration profile elements. See the example profile shown below. The default section name is &quot;<b>default</b>&quot;.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Enter verbose mode. All Ethernet frames sent or received by the program are displayed on stdout.  </dd> 
<dt>-<b>x</b></dt> 
<dd>Exit on error.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>PROFILES</h2>
<p>The default configuration profile for this program is &quot;<b>pev.ini</b>&quot;. The default profile section is &quot;<b>default</b>&quot;. Users may create additional profiles and reference them with option <b>-p</b> or add additional sections to an existing profiles and reference them with option <b>-s</b>.</p>

<dl> 
<dt><b>Attenuation Theshold</b></dt> 
<dd>The average attenuation above which the PEV will not connect to an EVSE. The default value is <b>10</b>db.  </dd> 
<dt><b>MSound Pause</b></dt> 
<dd>The time in milliseconds between each MSound sent by the PEV-HLE to the EVSE-HLE. Sending MSounds too frequently overloads the EVSE-PLC. Sending them too infrequently wastes time. This value is derived and does not appear in the HPGP specification. The default pause is <b>10</b> milliseconds.  </dd> 
<dt><b>Vehicle Identifier</b></dt> 
<dd>Vehicle identification. The 17-byte Vehicle Identification Number to be placed in CM_MNBC_SOUND.IND.SenderID. This value is not used but is can be changed here so that the field is easy to spot within network message traces.  </dd> 
<dt><b>Network Membership Key</b></dt> 
<dd>The 16-byte Network Memberhip Key (NMK) for the PEV-PLC device. This program uses CM_SET_KEY to sets the PEV-PLC NMK to this value after disconnecting. The default value is the key for Network Password &quot;<b>HomePlugAV</b>&quot;.  </dd> 
<dt><b>Network Identifier</b></dt> 
<dd>The 7-byte Network Identifier (NID) for the PEV-PLC device. This program uses CM_SET_KEY to sets the PEV-PLC NID to this value after disconnecting. The default value is the same as that for Network Password &quot;<b>HomePlugAV</b>&quot;.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the <i>Qualcomm Atheros AR7420, QCA6410 IEEE 1901, HomePlug AV and QCA7000 HomePlug Green PHY PLC Chipset Programmer's Guide</i> or the <i>HomePlug Green PHY Specification Release Version 1.1</i> for more information on this protocol.</p>
 <h2>EXAMPLES</h2>
<p>The following example starts a PEV session on interface <b>eth0</b> and wait up to 2000 milliseconds (or 2 seconds) for the EVSE to respond during any given exchange.</p>

<p> <br/> # pev -ieth0 -w2000</p>

<p>The default PEV-HLE configuration profile, &quot;<b>pev.ini</b>&quot;, looks something like this but it can be changed using a normal text editor. Use option <b>-P</b> to produce a template profile, if one is needed.</p>

<p> <br/> # file: pev.ini <br/> # ======================================================== <br/> # PEV-HLE initialization; <br/> # -------------------------------------------------------- <br/> [default] <br/> attenuation threshold = 10 <br/> msound pause = 10 <br/> vehicle identifier = AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA <br/> network membership key = 50D3E4933F855B7040784DF815AA8DB7 <br/> network identifier = B0F2E695666B03</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>evse</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>

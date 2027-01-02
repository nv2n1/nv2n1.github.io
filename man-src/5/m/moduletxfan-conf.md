---
title: "ModuleTxFan.conf(5)"
name: "moduletxfan-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduletxfan-conf/"
description: "ModuleTxFan.conf – Configuration file for the SvxLink server Transmitter Fan module"
---

<p>ModuleTxFan.conf – Configuration file for the SvxLink server Transmitter Fan module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the TxFan module.</p>
<p>The TxFan module is used to control auxiliary fans that are triggered by a PTT GPIO event.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink TxFan module understands.</p> <h3>ModuleTxFan</h3>
<dl> 
<dt><b>MODE</b></dt> 
<dd>The MODE variable has 2 acceptable values &quot;COUNT_DOWN&quot; and &quot;FOLLOW_PTT&quot;. The COUNT_DOWN starts at the value set in DELAY variable, and counts down by 1 every second until zero is reached. At the start of the count down, the FAN_GPIO pin will be set to logic high. When the timer reaches zero, the FAN_GPIO will be set to logic low. The FOLLOW_PTT mode will Activate the FAN_GPIO pin when PTT is activated (accurate to 1 second) and will deactivate the FAN_GPIO pin when PTT is deactivated (accurate to 1 second).</dd> 
<dt><b>DELAY</b></dt> 
<dd>Number of seconds to count down after last PTT gpio is deactivated.</dd> 
<dt><b>PATH_PTT_#</b></dt> 
<dd>The absolute path to the value file that controls the PTT pin for a given channel. By default the module supports 2 PTT signals, but can easily be expanded to support additional channels. Be certain to include these pins in the svxlink_gpio.conf file.</dd> 
<dt><b>FAN_GPIO</b></dt> 
<dd>The absolute path to the value file that controls the FAN gpio pin. Be certain to include these pins in the svxlink_gpio.conf file.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleTxFan.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleTxFan.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dan Loranger (KG7PAR) &lt;support at ICS-CTRL dot com&gt;</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

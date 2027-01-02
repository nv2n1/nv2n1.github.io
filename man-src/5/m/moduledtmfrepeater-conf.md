---
title: "ModuleDtmfRepeater.conf(5)"
name: "moduledtmfrepeater-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduledtmfrepeater-conf/"
description: "ModuleDtmfRepeater.conf – Configuration file for the SvxLink server DTMF Repeater module"
---

<p>ModuleDtmfRepeater.conf – Configuration file for the SvxLink server DTMF Repeater module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the DTMF Repeater module.</p>
<p>The DTMF Repeater module retransmits all received DTMF digits. This can be used to control remote systems that is also DTMF controlled. The DTMF muting feature should be used on a repeater to not retransmit the received DTMF audio.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>The amplitude, tone length and tone spacing of the generated DTMF digits is configured in the configuration section for the LocalTx that is actually transmitting the DTMF. Have a look at the documentation for the <b>DTMF_TONE_*</b> configuration variables for a full explanation.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink DtmfRepeater module understands.</p> <h3>ModuleDtmfRepeater</h3>
<dl> 
<dt><b>REPEAT_DELAY</b></dt> 
<dd>Specify a time, in milliseconds, that the DTMF Repeater module will wait after digit reception and squelch close before retransmitting received DTMF digits. If zero or not specified, SvxLink will try to send the digits as soon as they are received. <p>This variable does not apply when DTMF digits are sent in non-activated mode. Digits will then be retransmitted as soon as possible.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleDtmfRepeater.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleDtmfRepeater.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

---
title: "ModuleSelCallEnc.conf(5)"
name: "moduleselcallenc-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduleselcallenc-conf/"
description: "ModuleSelCallEnc.conf – Configuration file for the SvxLink server SelCallEnc module"
---

<p>ModuleSelCallEnc.conf – Configuration file for the SvxLink server SelCallEnc module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the SelCallEnc module.</p>
<p>The SelCallEnc module implements the possibility to send Selective Tone Sequences like CCIR, ZVEI, EEA etc.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>The SelCallEnc module does not have any module specific configuration variables.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleSelCallEnc.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleSelCallEnc.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Martin Burkhardt (DF1AMB) &lt;df1amb at t minuns online dot de&gt;</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

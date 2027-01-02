---
title: "ModuleHelp.conf(5)"
name: "modulehelp-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-modulehelp-conf/"
description: "ModuleHelp.conf – Configuration file for the SvxLink server Help module"
---

<p>ModuleHelp.conf – Configuration file for the SvxLink server Help module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the Help module.</p>
<p>The Help module implements a simple help system.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>The Help module does not have any module specific configuration variables.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleHelp.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleHelp.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

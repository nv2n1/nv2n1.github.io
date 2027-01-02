---
title: "ModuleTclVoiceMail.conf(5)"
name: "moduletclvoicemail-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduletclvoicemail-conf/"
description: "ModuleTclVoiceMail.conf – Configuration file for the SvxLink server TclVoiceMail module"
---

<p>ModuleTclVoiceMail.conf – Configuration file for the SvxLink server TclVoiceMail module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the TclVoiceMail module.</p>
<p>The TclVoiceMail module implements a simple voice mail system.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>The TclVoiceMail module does not have any module specific configuration variables. It is configured in another configuration file. Its default location is /etc/svxlink/TclVoiceMail.conf. The configuration file is also looked for in directory &quot;$HOME/.svxlink/&quot;. The comments in that file should be enough to understand how to configure the voice mail module.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleTclVoiceMail.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleTclVoiceMail.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>/etc/svxlink/TclVoiceMail.conf</i></dt> 
<dd>System wide configuration file for the TclVoiceMail module.</dd> 
<dt><i>~/.svxlink/TclVoiceMail.conf</i></dt> 
<dd>Per user configuration file for the TclVoiceMail module.</dd> 
<dt><i>/var/spool/svxlink/voice_mail</i></dt> 
<dd>Spool directory for voice mails.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

---
title: "ModuleParrot.conf(5)"
name: "moduleparrot-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-moduleparrot-conf/"
description: "ModuleParrot.conf – Configuration file for the SvxLink server Parrot module"
---

<p>ModuleParrot.conf – Configuration file for the SvxLink server Parrot module</p> <h2>DESCRIPTION</h2>
<p><b>svxlink</b> is a general purpose voice service system for ham radio use. This man-page describe the SvxLink server configuration for the Parrot module.</p>
<p>The Parrot module record audio as long as the squelch is open and then plays it back. This can be used as a simplex repeater or for tests. It also plays back (spelling the digits) the DTMF digits it receives.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>There are a couple of configuration variables that are common to all modules. The documentation for these can be found in the <b>svxlink.conf</b>(5) manual page.</p>
<p>Here is the description of all module specific configuration variables that the SvxLink Parrot module understands.</p> <h3>ModuleParrot</h3>
<dl> 
<dt><b>FIFO_LEN</b></dt> 
<dd>The length, in seconds, of the FIFO (First In First Out) audio buffer where audio is recorded to. When the squelch has been opened for longer than the time specified here, the oldest audio in the buffer will be thrown away.</dd> 
<dt><b>REPEAT_DELAY</b></dt> 
<dd>Specify a time, in milliseconds, that the parrot module will wait after squelch close before playing back the recorded message. This is mostly a way to prevent the parrot module to start sending if the squlech momentarily closes on weak signals.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxlink.conf</i> (or deprecated <i>/etc/svxlink.conf</i>)</dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxlink.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxlink.d/ModuleParrot.conf</i></dt> 
<dd>Global modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd> 
<dt><i>~/.svxlink/svxlink.d/ModuleParrot.conf</i></dt> 
<dd>Per user modularized configuration file. Depends on the CFG_DIR configuration variable setting.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxlink.conf</b>(5)</p>

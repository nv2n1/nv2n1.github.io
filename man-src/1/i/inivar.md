---
title: "inivar(1)"
name: "inivar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inivar/"
description: "inivar – Query an INI file"
---

<p>inivar – Query an INI file</p> <h2>SYNOPSIS</h2>
<pre><code>inivar -var &lt;variable&gt; {-sec &lt;section&gt;} {-ini &lt;INI file&gt;}</code></pre><h2>DESCRIPTION</h2>
<p><b>inivar</b> does stuff for LinuxCNC</p>
<p>Prints to stdout the INI file result of a variable-in-section search, useful for scripts that want to pick things out of INI files.</p>
<p>syntax: inivar -var &lt;variable&gt; {-sec &lt;section&gt;} {-ini <i>&lt;INI file&gt;</i>}</p>
<p>Uses emc.ini as default. &lt;variable&gt; needs to be supplied. If &lt;section&gt; is omitted, first instance of &lt;variable&gt; will be looked for in any section. Otherwise only a match of the variable in &lt;section&gt; will be returned.</p>
 <h2>SEE ALSO</h2>
<p><b>LinuxCNC(1)</b></p>
<p>Much more information about LinuxCNC and HAL is available in the LinuxCNC and HAL User Manuals, found at /usr/share/doc/LinuxCNC/.</p>
 <h2>BUGS</h2>
<p>None known at this time.</p> <h2>AUTHOR</h2>
<p>This man page written by andypugh, as part of the LinuxCNC project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 andypugh. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

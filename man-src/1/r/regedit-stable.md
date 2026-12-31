---

title: "regedit-stable(1)"
name: "regedit-stable"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regedit-stable/"
description: "regedit – Wine registry editor"
---

<p>regedit – Wine registry editor</p> <h2>SYNOPSIS</h2>
<pre><code>regedit [text file]</code></pre><h2>DESCRIPTION</h2>
<p><b>regedit</b> is the Wine registry editor, designed to be compatible with its Microsoft Windows counterpart. If called without any options, it will start the full GUI editor.</p>
<p>The switches are case-insensitive and can be prefixed either by '-' or '/'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b> <i>file</i> [<i>regpath</i>]</dt> 
<dd>Exports the content of the specified registry key to the specified <i>file</i>. It exports the whole registry if no key is specified.</dd>
</dl>
<dl> 
<dt><b>-D</b> <i>regpath</i></dt> 
<dd>Deletes the specified registry key.</dd> 
<dt><b>-S</b></dt> 
<dd>Run regedit silently (ignored, CLI mode is always silent). This exists for compatibility with Windows regedit.</dd> 
<dt><b>-V</b></dt> 
<dd>Run regedit in advanced mode (ignored). This exists for compatibility with Windows regedit.</dd> 
<dt><b>-L</b> <i>location</i></dt> 
<dd>Specifies the location of the system.dat registry file (ignored). This exists for compatibility with Windows regedit.</dd> 
<dt><b>-R</b> <i>location</i></dt> 
<dd>Specifies the location of the user.dat registry file (ignored). This exists for compatibility with Windows regedit.</dd> 
<dt><b>-?</b></dt> 
<dd>Prints a help message. Any other options are ignored.</dd> 
<dt><b>-C</b> <i>file.reg</i></dt> 
<dd>Create registry from <i>file.reg</i> (unimplemented).</dd>
</dl> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>regedit</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>

---

title: "amulegui(1)"
name: "amulegui"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amulegui/"
description: "amulegui – aMule control program with GUI"
---

<p>amulegui – aMule control program with GUI</p> <h2>SYNOPSIS</h2>
<p>amulegui [-c &lt;path&gt;] [-geometry &lt;geom&gt;] [-o] [-r] [-s] [--configure-autostart &lt;on|off&gt;] [-d] [-i] [-t &lt;num&gt;]</p><p>amulegui [-v]</p><p>amulegui [-h]</p><h2>DESCRIPTION</h2>
<p><b>amulegui</b> is a client program, and can be connected to amule or amuled via EC. You can manage your amule program with it. It provides almost the same functionalities as amule, even if the core works on another computer.</p>
<dl> 
<dt><b>[ -c</b> <i>&lt;path&gt;</i>, <b>--config-dir</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Read config from <i>&lt;path&gt;</i> instead of home</dd> 
<dt><b>[ -geometry </b><i>&lt;geom&gt;</i> <b>]</b></dt> 
<dd>Sets the geometry of the app. <i>&lt;geom&gt;</i> uses the same format as standard X11 apps:	[<b>=</b>][<i>&lt;width&gt;</i>{<b>xX</b>}<i>&lt;height&gt;</i>][{<b>+-</b>}<i>&lt;xoffset&gt;</i>{<b>+-</b>}<i>&lt;yoffset&gt;</i>]</dd> 
<dt><b>[ -o, <b>--log-stdout ]</b></b></dt> 
<dd>Prints log messages to stdout.</dd> 
<dt><b>[ -r, <b>--reset-config ]</b></b></dt> 
<dd>Resets config to default values.</dd> 
<dt><b>[ -s, <b>--skip ]</b></b></dt> 
<dd>Skip connection dialog.</dd> 
<dt><b>[ --configure-autostart=<i>&lt;on|off&gt;</i> <b>]</b></b></dt> 
<dd>Enable or disable starting amulegui on user login, then exit. The OS-specific store is selected automatically: Windows registry Run key, macOS LaunchAgent, Linux XDG <i>.desktop</i> autostart entry.</dd> 
<dt><b>[ -d, <b>--disable-fatal ]</b></b></dt> 
<dd>Don't catch fatal exceptions and don't block exit on assertions. Useful for headless / supervised setups (systemd, watchdog scripts) where the otherwise-modal assertion dialog prevents auto-restart.</dd> 
<dt><b>[ -i, <b>--enable-stdin ]</b></b></dt> 
<dd>Does not disable stdin.</dd> 
<dt><b>[ -t</b>, <b>--category</b>=<i>&lt;num&gt;</i> <b>]</b></dt> 
<dd>Set category for passed eD2k links to <i>&lt;num&gt;</i></dd> 
<dt><b>[ -h, <b>--help ]</b></b></dt> 
<dd>Prints a short usage description.</dd> 
<dt><b>[ -v, <b>--version ]</b></b></dt> 
<dd>Displays the current version number.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs either on our forum (<i>https://github.com/amule-org/amule/discussions</i>), or in our bugtracker (<i>https://github.com/amule-org/amule/issues</i>). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.</p> <h2>COPYRIGHT</h2>
<p>aMule and all of its related utilities are distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-alc/">alc</a>(1), <b><a href="/docs/linux/man/1-alcc/">alcc</a></b>(1), <b><a href="/docs/linux/man/1-amuled/">amuled</a></b>(1), <b><a href="/docs/linux/man/1-amulecmd/">amulecmd</a></b>(1), <b><a href="/docs/linux/man/1-amuleweb/">amuleweb</a></b>(1), <b><a href="/docs/linux/man/1-cas/">cas</a></b>(1), <b><a href="/docs/linux/man/1-ed2k/">ed2k</a></b>(1), <b><a href="/docs/linux/man/1-wxcas/">wxcas</a></b>(1)</b></p> <h2>AUTHOR</h2>
<p>This manpage was written by Julien Delange for Debian &lt;julien AT gunnm DOT org&gt;</p>
<p>This manpage was rewritten by Vollstrecker &lt;amule@vollstreckernet.de&gt;</p>

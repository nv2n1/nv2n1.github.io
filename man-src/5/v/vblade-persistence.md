---
title: "vblade-persistence(5)"
name: "vblade-persistence"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vblade-persistence/"
description: "vblade-persistence – description of the vblade persistence"
---

<p>vblade-persistence – description of the vblade persistence</p> <h2>DESCRIPTION</h2>
<p>vblade-persistence uses the files in /etc/vblade.conf.d/ to manage exports. File names must end in .conf. The &quot;instance&quot; name is the file name without .conf.</p>
<p>The file format is a POSIX shell fragment.</p>
<p>The following variables <b>must</b> be defined: netif, shelf, slot, and filename. See vblade(8) for their meaning. Incomplete configuration files are ignored, so are files that are not a valid shell syntax.</p>
<p>Additionally, the following variables may be defined:</p>

<p>•options</p>
<p>Any options as provided by vblade(7).</p>

<p>•ionice</p>
<p>Use these to define an I/O scheduling class and level for that export. The value must be understood by <a href="/docs/linux/man/1-ionice/">ionice</a>(1).</p> <h2>EXAMPLE</h2> <pre>    shelf=14
    slot=2
    netif=ens3
    filename=/dev/mapper/export
    options='-r -m 11:22:33:44:55:66,22:33:44:55:66:77 -o 8'
    ionice='--class best-effort --classdata 7'</pre> <h2>USAGE</h2> <h3>On systems using systemd</h3>
<p>Install vblade-generator in /lib/systemd/system-generators/, and both vblade.service and vblade@.service in /lib/systemd/system/. Enable the vblade service, reload systemd. Additional units for each export should appear, named vblade@&lt;instance&gt;.service.</p> <h3>On systems using SysV init</h3>
<p>Individual instances may be controlled by providing their name as a second option, e.g.</p>
 <pre>    /etc/init.d/vblade status demo</pre> <p>Two different init scripts are available:</p> <h3>vblade.init.lsb-daemon</h3>
<p>Uses LSB functions and daemon(1) program to control the instance.</p>
<p>Pros: daemon(1) is a very fine tool for this, providing also respawning and output redirection.</p> <h3>vblade.init.daemon</h3>
<p>As above, but without using LSB functions.</p>
<p>Pros: Should be fairly portable, no thrills.</p> <h3>Template</h3>
<p>The template for these scripts is vblade.init.in, the actual templating is done using <a href="/docs/linux/man/1-tpage/">tpage</a>(1p), see vblade.init.generate.</p>
<p>Support for using Debian’s start-stop-daemon has been prepared but requires pid file supprt in vblade to be usable.</p> <h2>BUGS</h2>
<p>On SysV init systems, the configuration files are always sourced as shell scripts. On systemd systems, the configuration file is just a key/value store without shell expansion.</p>
<p>It’s a wise idea to run sh -n against a configuration file after any modification for basic format validation.</p> <h2>SEE ALSO</h2>
<p>daemon: <i></i> &lt;http://www.libslack.org/daemon/&gt;</p>
<p><a href="/docs/linux/man/1-tpage/">tpage</a>(1p)</p>
<p>vblade(8)</p> <h2>AUTHOR</h2>
<p>Christoph Biedl <i></i> &lt;sourceforge.bnwi@manchmal.in-ulm.de&gt;</p>

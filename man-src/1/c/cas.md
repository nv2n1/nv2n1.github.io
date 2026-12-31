---

title: "cas(1)"
name: "cas"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cas/"
description: "cas – c aMule statistics"
---

<p>cas – c aMule statistics</p> <h2>SYNOPSIS</h2>
<p>cas [-o] [-p] [-c &lt;path&gt;]</p><p>cas [-h]</p><h2>DESCRIPTION</h2>
<p><b>cas</b> is a program for displaying the contents of your aMule online signature file to console (in a human readable form). For this to work, you must enable the &quot;Online Signature&quot; option in aMule's preferences.</p>
<dl> 
<dt><b>[ -o, <b>--picture</b>, <b>-P ]</b></b></dt> 
<dd>Writes the online signature picture. The long form <b>--picture</b> accepts an optional <i>=&lt;PATH&gt;</i> to specify the output location; the short forms <b>-o</b> / <b>-P</b> do not (<b>-P</b> requires an immediately following <i>&lt;PATH&gt;</i> argument, and <b>-o</b> is a no-argument switch). Requires GD support compiled in (<i>__GD__</i>); this option is silently ignored otherwise.</dd> 
<dt><b>[ -p, <b>--html</b>, <b>-H ]</b></b></dt> 
<dd>HTML page with stats and picture. The long form <b>--html</b> accepts an optional <i>=&lt;PATH&gt;</i> to specify the output location; the short forms <b>-p</b> / <b>-H</b> do not (<b>-H</b> requires an immediately following <i>&lt;PATH&gt;</i> argument, and <b>-p</b> is a no-argument switch).</dd> 
<dt><b>[ -c</b> <i>&lt;path&gt;</i>, <b>--config-dir</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Read config from <i>&lt;path&gt;</i> instead of home</dd> 
<dt><b>[ -h, <b>--help ]</b></b></dt> 
<dd>Prints a short usage description.</dd>
</dl>
<p>Without any options, it prints online signature data to stdout.</p>
<p><b>cas</b> was written by Pedro de Oliveira &lt;falso@rdk.homeip.net&gt;</p> <h2>FILES</h2>
<p>~/.aMule/casrc <br/> aMule-online-sign.png (or .jpg, when <b>-o</b> / <b>--picture</b> is used and GD is available) <br/> aMule-online-sign.html (when <b>-p</b> / <b>--html</b> is used)</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs either on our forum (<i>https://github.com/amule-org/amule/discussions</i>), or in our bugtracker (<i>https://github.com/amule-org/amule/issues</i>). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.</p> <h2>COPYRIGHT</h2>
<p>aMule and all of its related utilities are distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amule/">amule</a>(1), <b><a href="/docs/linux/man/1-wxcas/">wxcas</a></b>(1)</b></p> <h2>AUTHOR</h2>
<p>This manpage was written by Vollstrecker &lt;amule@vollstreckernet.de&gt;</p>

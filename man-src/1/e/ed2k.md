---

title: "ed2k(1)"
name: "ed2k"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ed2k/"
description: "ed2k – aMule eD2k link parser"
---

<p>ed2k – aMule eD2k link parser</p> <h2>SYNOPSIS</h2>
<p>ed2k [-c &lt;path&gt;] [-t &lt;num&gt;] [-e] [-l] &lt;eD2k-link&gt;</p><p>ed2k [-h]</p><p>ed2k [-v]</p><h2>DESCRIPTION</h2>
<p>Sends the given <i>&lt;eD2k-link&gt;</i> to aMule, i.e. writes it to the file ~/.aMule/ED2KLinks, which will be checked by aMule every second for links.</p>
<dl> 
<dt><b>[ -c</b> <i>&lt;path&gt;</i>, <b>--config-dir</b>=<i>&lt;path&gt;</i> <b>]</b></dt> 
<dd>Read config from <i>&lt;path&gt;</i> instead of home</dd> 
<dt><b>[ -t</b> <i>&lt;num&gt;</i>, <b>--category</b> <i>&lt;num&gt;</i> <b>]</b></dt> 
<dd>Set category for passed eD2k links to <i>&lt;num&gt;</i>. Unlike <b>--config-dir</b>, the parser reads the value as the next argument and does not accept <b>--category</b>=<i>&lt;num&gt;</i> syntax.</dd> 
<dt><b>[ -e, <b>--emulecollection ]</b></b></dt> 
<dd>Loads all links found in the emulecollection given as <i>&lt;ed2k-link&gt;</i></dd> 
<dt><b>[ -l, <b>--list ]</b></b></dt> 
<dd>Lists all links found in the emulecollection given as <i>&lt;ed2k-link&gt;</i></dd> 
<dt><b>[ -h, <b>--help ]</b></b></dt> 
<dd>Prints a short usage description.</dd> 
<dt><b>[ -v, <b>--version ]</b></b></dt> 
<dd>Displays the current version number.</dd> 
<dt><b>[ eD2k-link ]</b></dt> 
<dd>Adds an eD2k-link to the core.</dd>
</dl>
<p>The eD2k link to be added can be:</p> <ul> <li>a file link (ed2k://|file|...), it will be added to the download queue;</li> <li>a server link (ed2k://|server|...), it will be added to the server list;</li> <li>a serverlist link, in which case all servers in the list will be added to the server list;</li> <li>a magnet link;</li> <li>an emulecollection file.</li>
</ul> <p><b>The order in which you give the parameters is important.</b> You can give more than one link, and every link can have it's own params. For example <b>ed2k &lt;link1&gt; -t2 &lt;link2&gt;</b> will download <i>&lt;link1&gt;</i> in standard category and <i>&lt;link2&gt;</i> in category 2.</p> <h2>FILES</h2>
<p>~/.aMule/ED2KLinks</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs either on our forum (<i>https://github.com/amule-org/amule/discussions</i>), or in our bugtracker (<i>https://github.com/amule-org/amule/issues</i>). Please do not report bugs in e-mail, neither to our mailing list nor directly to any team member.</p> <h2>COPYRIGHT</h2>
<p>aMule and all of its related utilities are distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-amule/">amule</a>(1)</b></p> <h2>AUTHOR</h2>
<p>This manpage was written by Vollstrecker &lt;amule@vollstreckernet.de&gt;</p>

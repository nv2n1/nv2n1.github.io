---

title: "znc(1)"
name: "znc"
section: "1"
letter: "z"
url: "/docs/linux/man/1-znc/"
description: "znc – An advanced IRC bouncer"
---

<p>znc – An advanced IRC bouncer</p> <h2>SYNOPSIS</h2>
<pre><code>znc --help
znc --version
znc --makepass
znc [-n] [-d datadir] [-D] [-f]
znc [-n] [-d datadir] [-D] [-f] --makeconf
znc [-n] [-d datadir] [-D] [-f] --makepem</code></pre><h2>DESCRIPTION</h2>
<p><b>znc</b> is an IRC proxy. It runs as a daemon and connects to IRC server, then allows you to connect from a workstation and work as the user that is logged in to the IRC server. After you disconnect, it maintains the connection to the server. It acts like any normal IRC server, so you can use any IRC client to connect to it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Output a brief help message.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the full version number.</dd> 
<dt><b>-n</b>, <b>--no-color</b></dt> 
<dd>Don't use any color escape sequences.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Don't fork the ZNC process into the background.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Print debug output to the console. Implies <b>--foreground</b>.</dd> 
<dt><b>-d</b><i> DATADIR</i><b>, --datadir=</b><i>DATADIR</i></dt> 
<dd>Specify another datadir. This is where <b>znc</b> saves everything.</dd> 
<dt><b>-c</b>, <b>--makeconf</b></dt> 
<dd>Interactively create a new configuration.</dd> 
<dt><b>-s</b>, <b>--makepass</b></dt> 
<dd>Hash a password for use in <i>znc.conf</i>.</dd> 
<dt><b>-p</b>, <b>--makepem</b></dt> 
<dd>Generate <i>znc.pem</i>. This is the server certificate <b>znc</b> uses. You need this for SSL.</dd> 
<dt><b>-r</b>, <b>--allow-root</b></dt> 
<dd>Don't complain if ZNC is run with root privileges.</dd>
</dl> <h2>SIGNALS</h2>
<p>This section explains how <b>znc</b> reacts to different signals:</p>
<dl> 
<dt><b>SIGINT</b></dt> 
<dd>Exit ZNC. This is equivalent to <i>/znc shutdown</i></dd> 
<dt><b>SIGHUP</b></dt> 
<dd>Reload znc.conf. This is equivalent to <i>/znc rehash.</i> <b>DO NOT</b> do this very often, things can break badly!</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Rewrite znc.conf. This is equivalent to <i>/znc saveconfig</i></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/local/share/znc/</i></dt> 
<dd>Static module data like webadmin skins</dd> 
<dt><i>/usr/local/lib/znc/</i></dt> 
<dd><b>znc</b> installs its modules to this directory.</dd> 
<dt><i>/usr/local/include/znc/</i></dt> 
<dd>These are the headers needed for compiling own modules.</dd> 
<dt><i>~/.znc</i></dt> 
<dd>This is the default datadir. The following paths assume that you use this. If you change this via <i>--datadir</i> then the following lines are relative to that dir.</dd> 
<dt><i>~/.znc/znc.pem</i></dt> 
<dd>This is the server certificate <b>znc</b> uses for listening on SSL ports. You can generate this via <i>--makepem</i> and you may replace this with your own certificate, if you want to.</dd> 
<dt><i>~/.znc/modules/</i></dt> 
<dd>If you compile your own modules, you can save them here.</dd> 
<dt><i>~/.znc/configs/znc.conf</i></dt> 
<dd>This is the path to <i>znc.conf</i>. Use <i>--makeconf</i> for an easy way to generate it.</dd> 
<dt><i>~/.znc/users/</i><b>USERNAME</b><i>/</i></dt> 
<dd>The data for every user is saved in this dir. <b>USERNAME</b> refers to the user name of that user.</dd> 
<dt><i>~/.znc/users/</i><b>USERNAME</b><i>/moddata/</i><b>MODULENAME</b><i>/</i></dt> 
<dd>This is where each module can save some stuff. This is mainly used for remembering module settings that are not part of <i>znc.conf</i>.</dd> 
<dt><i>~/.znc/moddata/</i><b>MODULENAME</b><i>/</i></dt> 
<dd>This is where global modules may save their settings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-znc-buildmod/">znc-buildmod</a></b>(1)</p>
<p>Full documentation at: <i>https://znc.in/</i></p>

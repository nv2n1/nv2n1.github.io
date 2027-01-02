---
title: "xastir(1)"
name: "xastir"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xastir/"
description: "Xastir – graphical application that interfaces HAM radio and APRS(tm) internet access to real-time mapping software."
---

<p>Xastir – graphical application that interfaces HAM radio and APRS(tm) internet access to real-time mapping software.</p> <h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>Xastir</b> commands.</p> <h2>SYNOPSIS</h2>
<pre><code>xastir [options] Language ...</code></pre><h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with one dash (`-'). A summary of options is included below. <br/> <b>-c /path/dir</b> Specify an optional config directory. Defaults to ~/.xastir <br/> <b>-f callsign</b> Track callsign <br/> <b>-i</b> Use a private colormap <br/> <b>-geometry WxH+x+y</b> Set Window Geometry/Position <br/> <b>-l Language</b> Xastir remembers the language once you set it the first time. <br/> <b>-m</b> Deselect Maps <br/> <b>-p</b> Disable popups <br/> <b>-t</b> Internal SIGSEGV handler enabled <br/> <b>-v Level</b> Set the debug level <br/> <b>-?</b> Show summary of options available.</p> <h2>AVAILABLE LANGUAGES</h2>
<p>Current choices are: <br/> <b>Dutch English French German Italian Portuguese Spanish.</b></p> <h2>Usage is:</h2>
<p><b>xastir -i -v 2047 -l Dutch &amp;</b></p> <h2>SIGNALS</h2>
<p><b>SIGINT, SIQQUIT, SIGTERM</b> Cause Xastir to exit. <br/> <b>SIGHUP</b> Causes a restart. <br/> <b>SIGUSR1</b> Causes a snapshot to occur.</p> <h2>NETWORK PORTS</h2>
<p>Enable these ports on this menu: &quot;Interface-&gt;Enable Server Ports&quot; <br/>
</p>
<p><b>TCP:2023</b> Bidirectional TCP port for clients to connect to. Requires login if client will be transmitting. <br/> <b>UDP:2023</b> Unidirectional UDP input port for clients to inject packets. See the documentation for the format. <br/>
</p> <h2>SEE ALSO</h2>
<p>The program is documented fully by <i>help-English.dat</i>, available via the HELP menu option in Xastir, plus the various README and INSTALL text files that come with the program. Also see &lt;http://xastir.org&gt; and the Documentation Wiki there. <br/>
</p>
<p><b>Xastir</b> is a program for APRS(tm)... <br/>
</p>
<p><b>APRS[tm]</b> is a Trademark of Bob Bruninga, his home page is at &quot;http://www.aprs.org/aprs.html&quot;</p> <h2>COPYING</h2>
<p>Copyright (C) 1999,2000 Frank Giannandrea KC2GJS <br/> Copyright (C) 2000-2026 The Xastir Group</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jose &lt;hi8gn@amsat.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

---

title: "wineserver-stable(1)"
name: "wineserver-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wineserver-stable/"
description: "wineserver – the Wine server"
---

<p>wineserver – the Wine server</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/x86_64-linux-gnu/wine/wineserver [options] (amd64)</code></pre><p>or</p><pre><code>/usr/lib/i386-linux-gnu/wine/wineserver [options] (i386)</code></pre><p>or</p><pre><code>/usr/lib/aarch64-linux-gnu/wine/wineserver [options] (arm64)</code></pre><p>or</p><pre><code>/usr/lib/arm-linux-gnueabihf/wine/wineserver [options] (armhf)</code></pre><h2>DESCRIPTION</h2>
<p><b>wineserver</b> is a daemon process that provides to Wine roughly the same services that the Windows kernel provides on Windows.</p>
<p><b>wineserver</b> is normally launched automatically when starting <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), so you shouldn't have to worry about it. In some cases however, it can be useful to start <b>wineserver</b> explicitly with different options, as explained below.</p>
<p>In Debian, the <b>wineserver</b> binaries are provided as internal details in /usr/lib rather than exposed to call directly via /usr/bin.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>[<i>n</i>], <b>--debug</b>[<b>=</b><i>n</i>]</dt> 
<dd>Set the debug level to <i>n</i>. 0 means no debugging information, 1 is the normal level, and 2 is for extra verbose debugging. If <i>n</i> is not specified, the default is 1. The debug output will be sent to stderr. <b><a href="/docs/linux/man/1-wine/">wine</a></b>(1) will automatically enable normal level debugging when starting <b>wineserver</b> if the +server option is set in the <b>WINEDEBUG</b> variable.</dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>Make the server remain in the foreground for easier debugging, for instance when running it under a debugger.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-k</b>[<i>n</i>], <b>--kill</b>[<b>=</b><i>n</i>]</dt> 
<dd>Kill the currently running <b>wineserver</b>, optionally by sending signal <i>n</i>. If no signal is specified, sends a <b>SIGINT</b> first and then a <b>SIGKILL</b>. The instance of <b>wineserver</b> that is killed is selected based on the <b>WINEPREFIX</b> environment variable.</dd> 
<dt><b>-p</b>[<i>n</i>], <b>--persistent</b>[<b>=</b><i>n</i>]</dt> 
<dd>Specify the <b>wineserver</b> persistence delay, i.e. the amount of time that the server will keep running when all client processes have terminated. This avoids the cost of shutting down and starting again when programs are launched in quick succession. The timeout <i>n</i> is in seconds, the default value is 0 seconds. If <i>n</i> is not specified, the server stays around forever.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait until the currently running <b>wineserver</b> terminates.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WINEPREFIX</b></dt> 
<dd>If set, the content of this variable is taken as the name of the directory where <b>wineserver</b> stores its data (the default is <i>$HOME/.wine</i>). All <b>wine</b> processes using the same <b>wineserver</b> (i.e.: same user) share certain things like registry, shared memory and kernel objects. By setting <b>WINEPREFIX</b> to different values for different Wine processes, it is possible to run a number of truly independent Wine sessions.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.wine</b></dt> 
<dd>Directory containing user specific data managed by <b>wine</b>.</dd> 
<dt><b>/tmp/.wine-</b><i>uid</i></dt> 
<dd>Directory containing the server Unix socket and the lock file. These files are created in a subdirectory generated from the <b>WINEPREFIX</b> directory device and inode numbers.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original author of <b>wineserver</b> is Alexandre Julliard. Many other people have contributed new features and bug fixes. For a complete list, see the git commit logs.</p> <h2>BUGS</h2>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>wineserver</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>

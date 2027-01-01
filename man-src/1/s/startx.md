---

title: "startx(1)"
name: "startx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-startx/"
description: "startx – initialize an X session"
---

<p>startx – initialize an X session</p> <h2>SYNOPSIS</h2>
<pre><code>startx [ [ client ] options ... ] [ -- [ server ] [ display ] options ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>startx</b> script is a front end to <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1) that provides a somewhat nicer user interface for running a single session of the X Window System. It is often run with no arguments.</p>
<p>Arguments immediately following the <i>startx</i> command are used to start a client in the same manner as <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1). The special argument '--' marks the end of client arguments and the beginning of server options. It may be convenient to specify server options with startx to change them on a per-session basis. Some examples of specifying server arguments follow; consult the manual page for your X server to determine which arguments are legal.</p> <p>startx -- -depth 16</p>
<p>startx -- -dpi 100</p>
<p>startx -- -layout Multihead</p> <p>Note that in the Debian system, what many people traditionally put in the <i>.xinitrc</i> file should go in <i>.xsession</i> instead; this permits the same X environment to be presented whether <i>startx</i>, <i>xdm</i>, or <i>xinit</i> is used to start the X session. All discussion of the <i>.xinitrc</i> file in the <i><a href="/docs/linux/man/1-xinit/">xinit</a></i>(1) manual page applies equally well to <i>.xsession.</i> Keep in mind that <i>.xinitrc</i> is used only by <i><a href="/docs/linux/man/1-xinit/">xinit</a></i>(1) and completely ignored by <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1).</p>
<p>To determine the client to run, <b>startx</b> first checks the environment variable <i>XINITRC</i> for a filename. If that variable is unset, or does not contain a filename, it looks for a file called <i>.xinitrc</i> in the user's home directory. If that is not found, it uses the file <i>xinitrc</i> in the <i>xinit</i> library directory. If command line client options are given, they override this behavior and revert to the <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1) behavior. To determine the server to run, <b>startx</b> checks the environment variable <i>XSERVERRC</i> for a filename. If that variable is unset, or does not contain a filename, it looks for a file called <i>.xserverrc</i> in the user's home directory. If that is not found, it uses the file <i>xserverrc</i> in the <i>xinit</i> library directory. If command line server options are given, they override this behavior and revert to the <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1) behavior. Users rarely need to provide a <i>.xserverrc</i> file. See the <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1) manual page for more details on the arguments.</p>
<p>The system-wide <i>xinitrc</i> and <i>xserverrc</i> files are found in the <i>/etc/X11/xinit</i> directory.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>DISPLAY</dt> 
<dd>This variable gets set to the name of the display to which clients should connect. Note that this gets <i>set</i>, not read.</dd> 
<dt>XAUTHORITY</dt> 
<dd>This variable, if not already defined, gets set to <i>$(HOME)/.Xauthority</i>. This is to prevent the X server, if not given the <i>-auth</i> argument, from automatically setting up insecure host-based authentication for the local host. See the <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1) and <i><a href="/docs/linux/man/7-xsecurity/">Xsecurity</a></i>(7) manual pages for more information on X client/server authentication.</dd> 
<dt>XINITRC</dt> 
<dd>This variable should contain the location of an xinitrc file. If unset, <i>$(HOME)/.xinitrc</i> or <i>/etc/X11/xinit/xinitrc</i> will be used.</dd> 
<dt>XSERVERRC</dt> 
<dd>This variable should contain the location of an xserver file. If unset, <i>$(HOME)/.xinitrc</i> or <i>/etc/X11/xinit/xserverrc</i> will be used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$(HOME)/.xinitrc</i></dt> 
<dd>Client to run. Typically a shell script which runs many programs in the background.</dd> 
<dt><i>$(HOME)/.xserverrc</i></dt> 
<dd>Server to run. The default is <i>X</i>.</dd> 
<dt><i>/etc/X11/xinit/xinitrc</i></dt> 
<dd>Client to run if the user has no <i>.xinitrc</i> file.</dd> 
<dt><i>/etc/X11/xinit/xserverrc</i></dt> 
<dd>Server to run if the user has no <i>.xserverrc</i> file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1), <b><a href="/docs/linux/man/7-x/">X</a></b>(7), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5)</p>

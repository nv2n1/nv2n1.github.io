---
title: "Xdummy(8)"
name: "xdummy"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xdummy/"
description: "Xdummy – A hack to run Xorg or XFree86 X server with the \"dummy\" video driver"
---

<p>Xdummy – A hack to run Xorg or XFree86 X server with the &quot;dummy&quot; video driver</p> <h2>SYNOPSIS</h2>
<pre><code>Xdummy &lt;Xdummy-args&gt; &lt;Xserver-args&gt;</code></pre><h2>DESCRIPTION</h2><p> A hack to run a stock <a href="/docs/linux/man/1-xorg/">Xorg</a>(1) or XFree86(1) X server with the &quot;dummy&quot; <br/> (RAM-only framebuffer) video driver such that it AVOIDS the Linux VT <br/> switching, opening device files in /dev, keyboard and mouse conflicts, <br/> and other problems associated with the normal use of &quot;dummy&quot;.</p>
<p> <br/> In other words, it tries to make Xorg/XFree86 with the &quot;dummy&quot; <br/> device driver act more like <a href="/docs/linux/man/1-xvfb/">Xvfb</a>(1).</p>
<p> <br/> The primary motivation for the Xdummy script is to provide a virtual X <br/> server for x11vnc but with more features than Xvfb (or Xvnc); however <br/> it could be used for other reasons (e.g. better automated testing <br/> than with Xvfb.) One nice thing is the dummy server supports RANDR <br/> dynamic resizing while Xvfb does not.</p>
<p> <br/> So, for example, x11vnc+Xdummy terminal services are a little better <br/> than x11vnc+Xvfb.</p>
<p> <br/> To achieve this, while running the real Xserver Xdummy intercepts <br/> system and library calls via the LD_PRELOAD method and modifies <br/> the behavior to make it work correctly (e.g. avoid the VT stuff.) <br/> LD_PRELOAD tricks are usually &quot;clever hacks&quot; and so might not work <br/> in all situations or break when something changes.</p>
<p> <br/> WARNING: Take care in using Xdummy, although it never has it is <br/> possible that it could damage hardware. One can use the -prconf <br/> option to have it print out the xorg.conf config that it would use <br/> and then inspect it carefully before actually using it.</p>
<p> <br/> This program no longer needs to be run as root as of 12/2009. <br/> However, if there are problems for certain situations (usually older <br/> servers) it may perform better if run as root (use the -root option.) <br/> When running as root remember the previous paragraph and that Xdummy <br/> comes without any warranty.</p>
<p> <br/> gcc/cc and other build tools are required for this script to be able <br/> to compile the LD_PRELOAD shared object. Be sure they are installed <br/> on the system. See -install and -uninstall described below.</p>
<p> <br/> Your Linux distribution may not install the dummy driver by default, <br/> e.g:</p>
<p> <br/> /usr/lib/xorg/modules/drivers/dummy_drv.so</p>
<p> <br/> some have it in a package named xserver-xorg-video-dummy you that <br/> need to install.</p>
 <h2>OPTIONS</h2><p> Xdummy-args:</p>
<p> <br/> -install Compile the LD_PRELOAD shared object and install it <br/> next to the Xdummy script file as:</p>
<p> <br/> /usr/bin/Xdummy.so</p>
<p> <br/> When that file exists it is used as the LD_PRELOAD <br/> shared object without recompiling. Otherwise, <br/> each time Xdummy is run the LD_PRELOAD shared <br/> object is compiled as a file in /tmp (or -tmpdir)</p>
<p> <br/> If you set the environment variable <br/> INTERPOSE_GETUID=1 when building, then when <br/> Xdummy is run as an ordinary user, the shared <br/> object will interpose getuid() calls and pretend <br/> to be root. Otherwise it doesn't pretend to <br/> be root.</p>
<p> <br/> You can also set the CFLAGS environment variable <br/> to anything else you want on the compile cmdline.</p>
<p> <br/> -uninstall Remove the file:</p>
<p> <br/> /usr/bin/Xdummy.so</p>
<p> <br/> The LD_PRELOAD shared object will then be compiled <br/> each time this program is run.</p>
<p> <br/> The X server is not started under -install, -uninstall, or -prconf.</p>

<p> <br/> :N The DISPLAY (e.g. :15) is often the first <br/> argument. It is passed to the real X server and <br/> also used by the Xdummy script as an identifier.</p>
<p> <br/> -geom geom1[,geom2...] Take the geometry (e.g. 1024x768) or list <br/> of geometries and insert them into the Screen <br/> section of the tweaked X server config file. <br/> Use this to have a different geometry than the <br/> one(s) in the system config file.</p>
<p> <br/> The option -geometry can be used instead of -geom; <br/> x11vnc calls Xdummy and Xvfb this way.</p>
<p> <br/> -nomodelines When you specify -geom/-geometry, Xdummy will <br/> create Modelines for each geometry and put them <br/> in the Monitor section. If you do not want this <br/> then supply -nomodelines.</p>
<p> <br/> -depth n Use pixel color depth n (e.g. 8, 16, or 24). This <br/> makes sure the X config file has a Screen.Display <br/> subsection of this depth. Note this option is <br/> ALSO passed to the X server.</p>
<p> <br/> -DEPTH n Same as -depth, except not passed to X server.</p>
<p> <br/> -tmpdir dir Specify a temporary directory, owned by you and <br/> only writable by you. This is used in place of <br/> /tmp/Xdummy.$USER/.. to place the Xdummy.so <br/> shared object, tweaked config files, etc.</p>
<p> <br/> -nonroot Run in non-root mode (working 12/2009, now default)</p>
<p> <br/> -root Run as root (may still be needed in some <br/> environments.) Same as XDUMMY_RUN_AS_ROOT=1.</p>
<p> <br/> -nosudo Do not try to use <a href="/docs/linux/man/1-sudo/">sudo</a>(1) when re-running as root, <br/> use <a href="/docs/linux/man/1-su/">su</a>(1) instead.</p>
<p> <br/> -xserver path Specify the path to the Xserver to use. Default <br/> is to try &quot;Xorg&quot; first and then &quot;XFree86&quot;. If <br/> those are not in $PATH, it tries these locations: <br/> /usr/bin/Xorg <br/> /usr/X11R6/bin/Xorg <br/> /usr/X11R6/bin/XFree86</p>
<p> <br/> -n Do not run the command to start the X server, <br/> just show the command that Xdummy would run. <br/> The LD_PRELOAD shared object will be built, <br/> if needed. Also note any XDUMMY* environment <br/> variables that need to be set.</p>
<p> <br/> -prconf Print, to stdout, the tweaked Xorg/XFree86 <br/> config file (-config and -xf86config server <br/> options, respectively.) The Xserver is not <br/> started.</p>
<p> <br/> -notweak Do not tweak (modify) the Xorg/XFree86 config file <br/> (system or server command line) at all. The -geom <br/> and similar config file modifications are ignored.</p>
<p> <br/> It is up to you to make sure it is a working <br/> config file (e.g. &quot;dummy&quot; driver, etc.) <br/> Perhaps you want to use a file based on the <br/> -prconf output.</p>
<p> <br/> -debug Extra debugging output.</p>
<p> <br/> -strace <a href="/docs/linux/man/1-strace/">strace</a>(1) the Xserver process (for troubleshooting.) <br/> -ltrace <a href="/docs/linux/man/1-ltrace/">ltrace</a>(1) instead of strace (can be slow.)</p>
<p> <br/> -h, -help Print out this help.</p>

<p> <br/> Xserver-args:</p>
<p> <br/> Most of the Xorg and XFree86 options will work and are simply <br/> passed along if you supply them. Important ones that may be <br/> supplied if missing:</p>
<p> <br/> :N X Display number for server to use.</p>
<p> <br/> vtNN Linux virtual terminal (VT) to use (a VT is currently <br/> still used, just not switched to and from.)</p>
<p> <br/> -config file Driver &quot;dummy&quot; tweaked config file, a <br/> -xf86config file number of settings are tweaked besides Driver.</p>
<p> <br/> If -config/-xf86config is not given, the system one <br/> (e.g. /etc/X11/xorg.conf) is used. If the system one cannot be <br/> found, a built-in one is used. Any settings in the config file <br/> that are not consistent with &quot;dummy&quot; mode will be overwritten <br/> (unless -notweak is specified.)</p>
<p> <br/> Use -config xdummy-builtin to force usage of the builtin config.</p>
<p> <br/> If &quot;file&quot; is only a basename (e.g. &quot;xorg.dummy.conf&quot;) with no /'s, <br/> then no tweaking of it is done: the X server will look for that <br/> basename via its normal search algorithm. If the found file does <br/> not refer to the &quot;dummy&quot; driver, etc, then the X server will fail.</p>
 <h2>EXAMPLES:</h2><p> Xdummy -install</p>
<p> <br/> Xdummy :1</p>
<p> <br/> Xdummy -debug :1</p>
<p> <br/> Xdummy -tmpdir ~/mytmp :1 -nolisten tcp</p>
<p>startx example:</p>
<p> <br/> startx -e bash -- Xdummy :2 -depth 16</p>
<p> <br/> (if startx needs to be run as root, you can <a href="/docs/linux/man/1-su/">su</a>(1) to a normal <br/> user in the bash shell and then launch ~/.xinitrc or ~/.xsession, <br/> gnome-session, startkde, startxfce4, etc.)</p>
<p>xdm example:</p>
<p> <br/> xdm -config /usr/local/dummy/xdm-config -nodaemon</p>
<p> <br/> where the xdm-config file has line:</p>
<p> <br/> DisplayManager.servers: /usr/local/dummy/Xservers</p>
<p> <br/> and /usr/local/dummy/Xservers has lines:</p>
<p> <br/> :1 local /usr/local/dummy/Xdummy :1 -debug <br/> :2 local /usr/local/dummy/Xdummy :2 -debug</p>
<p> <br/> (-debug is optional)</p>
<p>gdm/kdm example:</p>
<p> <br/> TBD.</p>
<p>Root permission and x11vnc:</p>
<p> <br/> Update: as of 12/2009 this program no longer must be run as root. <br/> So try it as non-root before running it as root and/or the <br/> following schemes.</p>
<p> <br/> In some circumstances X server program may need to be run as root. <br/> If so, one could run x11vnc as root with -unixpw (it switches <br/> to the user that logs in) and that may be OK, some other ideas:</p>
<p> <br/> - add this to sudo via visudo:</p>
<p> <br/> ALL ALL = NOPASSWD: /usr/local/bin/Xdummy</p>
<p> <br/> - use this little suid wrapper: /* <br/> * xdummy.c <br/> * <br/> cc -o ./xdummy xdummy.c <br/> sudo cp ./xdummy /usr/local/bin/xdummy <br/> sudo chown root:root /usr/local/bin/xdummy <br/> sudo chmod u+s /usr/local/bin/xdummy <br/> * <br/> */ #include &lt;unistd.h&gt; #include &lt;stdlib.h&gt; #include &lt;sys/types.h&gt; #include &lt;stdio.h&gt;</p>
<p>int main (int argc, char *argv[]) { <br/> extern char **environ; <br/> char str[100]; <br/> sprintf(str, &quot;XDUMMY_UID=%d&quot;, (int) getuid()); <br/> putenv(str); <br/> setuid(0); <br/> setgid(0); <br/> execv(&quot;/usr/local/bin/Xdummy&quot;, argv); <br/> <a href="/docs/linux/man/1-exit/">exit</a>(1); <br/> return 1; }</p>

 <h2>NOTES</h2><p> The Xorg/XFree86 &quot;dummy&quot; driver is currently undocumented. It works <br/> well in this mode, but it is evidently not intended for end-users. <br/> So it could be removed or broken at any time.</p>
<p> <br/> If the display Xserver-arg (e.g. :1) is not given, or &quot;:&quot; is given <br/> that indicates Xdummy should try to find a free one (based on <br/> tcp ports.)</p>
<p> <br/> If the display virtual terminal, VT, (e.g. vt9) is not given that <br/> indicates Xdummy should try to find a free one (or guess a high one.)</p>
<p> <br/> This program is not completely secure WRT files in /tmp (but it tries <br/> to a good degree.) Better is to use the -tmpdir option to supply a <br/> directory only writable by you. Even better is to get rid of users <br/> on the local machine you do not trust :-)</p>
<p> <br/> Set XDUMMY_SET_XV=1 to turn on debugging output for this script.</p>

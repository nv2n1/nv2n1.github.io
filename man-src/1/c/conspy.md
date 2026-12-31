---

title: "conspy(1)"
name: "conspy"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conspy/"
description: "conspy – virtual console spy tool"
---

<p>conspy – virtual console spy tool</p> <h2>SYNOPSIS</h2>
<pre><code>conspy [ options ] [ console ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Conspy</i> allows the user to take control of a Linux virtual console. The user can see what is displayed on the console and their keystrokes are sent to it.</p>
<p>To exit from <i>conspy</i> press the escape key three times in quick succession.</p> <h2>COMMAND LINE</h2>
<dl> 
<dt><b>-g </b><i>COLSxROWS</i><b>, </b><b>--geometry </b><i>COLSxROWS</i><b></b></dt> 
<dd>Specify the console size. <i>Conspy</i> can almost always correctly guess the size so this is only useful when it complains it can't.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program's version and exit.</dd> 
<dt><b>-v</b>, <b>--viewonly</b></dt> 
<dd>Don't send keystrokes to the virtual console.</dd> 
<dt><i>console</i></dt> 
<dd>If supplied, <i>console</i> must be a number in the range 1 .. 63, corresponding to the virtual console device /dev/tty1 .. /dev/tty63. If not supplied the currently active virtual console is opened and tracked.</dd>
</dl> <h2>LIMITATIONS</h2>
<p><i>Conspy</i> will not pass keystrokes to a virtual console whose keyboard is configured to send scan codes. X configures its keyboard like this. If the terminal does not have at least 64 colours no colour will be displayed. <i>Conspy</i> ignores the mouse. <i>Conspy</i> may display some non-ASCII characters incorrectly.</p>
<p>The kernel reports the console geometry and cursor position using bytes which limits both to 255 maximum. <i>Conspy</i> reconstructs the true display size from the truncated header by factoring the buffer length, but if that is ambiguous you must supply <b>--geometry.</b> The cursor position will still be placed incorrectly if it is beyond line 255 or column 255.</p>
<p><i>Conspy</i> depends on terminfo and curses working correctly for your terminal, and sometimes they don't. Konsole is/was one example of where they don't. Typing control-L will redraw the screen, which usually fixes the mess created. It also sends a control-L to the virtual console, of course.</p> <h2>PERMISSIONS</h2>
<p>Reading a virtual console requires read access to the corresponding <b>/dev/vcsaX</b> device, which on most distributions is granted via the <b>tty</b> group.</p>
<p>Injecting keystrokes uses the <b>TIOCSTI</b> ioctl, which since Linux 6.2 requires the <b>CAP_SYS_ADMIN</b> capability (controlled by the <b>dev.tty.legacy_tiocsti</b> sysctl, off by default). In practice this means <i>conspy</i> must be run as root, or be granted the capability with e.g. <b>setcap cap_sys_admin+ep /usr/bin/conspy .</b> Use <b>--viewonly</b> to spy on a console without needing this privilege.</p> <h2>FILES</h2>
<dl> 
<dt><b>/dev/ttyX</b>, <b>/dev/vc/X</b></dt> 
<dd>The characters typed are sent to this device. The latter is for devfs. It is only used if the former does not exist.</dd> 
<dt><b>/dev/vcsaX</b>, <b>/dev/vcc/aX</b></dt> 
<dd>The display of the virtual console is read from here. The latter is for devfs. It is only used if the former does not exist.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russell Stuart, &lt;russell-conspy@stuart.id.au&gt;.</p>

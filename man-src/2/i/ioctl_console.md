---

title: "ioctl_console(2)"
name: "ioctl_console"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_console/"
description: "ioctl_console – ioctls for console terminal and virtual consoles"
---

<p>ioctl_console – ioctls for console terminal and virtual consoles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The following Linux-specific <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are supported for console terminals and virtual consoles.</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-kdgetled/">KDGETLED</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdsetled/">KDSETLED</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbled/">KDGKBLED</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdskbled/">KDSKBLED</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbtype/">KDGKBTYPE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdaddio/">KDADDIO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kddelio/">KDDELIO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdenabio/">KDENABIO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kddisabio/">KDDISABIO</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdsetmode/">KDSETMODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgetmode/">KDGETMODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdmktone/">KDMKTONE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kiocsound/">KIOCSOUND</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_cmap/">GIO_CMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_cmap/">PIO_CMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_font/">GIO_FONT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_fontx/">GIO_FONTX</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_font/">PIO_FONT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_fontx/">PIO_FONTX</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_fontreset/">PIO_FONTRESET</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_scrnmap/">GIO_SCRNMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_uniscrnmap/">GIO_UNISCRNMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_scrnmap/">PIO_SCRNMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_uniscrnmap/">PIO_UNISCRNMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-gio_unimap/">GIO_UNIMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_unimap/">PIO_UNIMAP</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-pio_unimapclr/">PIO_UNIMAPCLR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbmode/">KDGKBMODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdskbmode/">KDSKBMODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbmeta/">KDGKBMETA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdskbmeta/">KDSKBMETA</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbent/">KDGKBENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdskbent/">KDSKBENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbsent/">KDGKBSENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdskbsent/">KDSKBSENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgkbdiacr/">KDGKBDIACR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdgetkeycode/">KDGETKEYCODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdsetkeycode/">KDSETKEYCODE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-kdsigaccept/">KDSIGACCEPT</a></b>(2const)</dt> 
<dd>See <b>ioctl_kd</b>(2).</dd> 
<dt><b>TIOCLINUX</b>(2const)</dt> 
 
<dt><b>VT_OPENQRY</b>(2const)</dt> 
 
<dt><b>VT_GETMODE</b>(2const)</dt> 
 
<dt><b>VT_SETMODE</b>(2const)</dt> 
 
<dt><b>VT_GETSTATE</b>(2const)</dt> 
 
<dt><b>VT_RELDISP</b>(2const)</dt> 
 
<dt><b>VT_ACTIVATE</b>(2const)</dt> 
 
<dt><b>VT_WAITACTIVE</b>(2const)</dt> 
 
<dt><b>VT_DISALLOCATE</b>(2const)</dt> 
 
<dt><b>VT_RESIZE</b>(2const)</dt> 
 
<dt><b>VT_RESIZEX</b>(2const)</dt> 
<dd>See <b>ioctl_vt</b>(2).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned (except where indicated). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>CAVEATS</h2>
<p>Do not regard this man page as documentation of the Linux console ioctls. This is provided for the curious only, as an alternative to reading the source. Ioctl's are undocumented Linux internals, liable to be changed without warning. (And indeed, this page more or less describes the situation as of kernel version 1.1.94; there are many minor and not-so-minor differences with earlier versions.)</p>
<p>Very often, ioctls are introduced for communication between the kernel and one particular well-known program (fdisk, hdparm, setserial, tunelp, loadkeys, selection, setfont, etc.), and their behavior will be changed when required by this particular program.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>TIOCLINUX</b>(2const), <b>ioctl_kd</b>(2), <b>ioctl_vt</b>(2), <b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), <b><a href="/docs/linux/man/1-kbd_mode/">kbd_mode</a></b>(1), <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/1-setleds/">setleds</a></b>(1), <b><a href="/docs/linux/man/1-setmetamode/">setmetamode</a></b>(1), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_tty/">ioctl_tty</a></b>(2), <b><a href="/docs/linux/man/2-ioperm/">ioperm</a></b>(2), <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4), <b>mt</b>(4), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4), <b><a href="/docs/linux/man/4-tty/">tty</a></b>(4), <b><a href="/docs/linux/man/4-ttys/">ttyS</a></b>(4), <b><a href="/docs/linux/man/4-vcs/">vcs</a></b>(4), <b><a href="/docs/linux/man/4-vcsa/">vcsa</a></b>(4), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b>termios</b>(7), <b><a href="/docs/linux/man/8-mapscrn/">mapscrn</a></b>(8), <b><a href="/docs/linux/man/8-resizecons/">resizecons</a></b>(8), <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8)</p>

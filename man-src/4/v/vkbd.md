---
title: "vkbd(4)"
name: "vkbd"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vkbd/"
description: "vkbd – the virtual AT keyboard interface"
---

<p><code>vkbd</code> – the virtual AT keyboard interface</p> <h2>SYNOPSIS</h2>
<pre><code>device vkbd</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vkbd</code> interface is a software loopback mechanism that can be loosely described as the virtual AT keyboard analog of the pty(4), that is, <code>vkbd</code> does for virtual AT keyboards what the pty(4) driver does for terminals.</p>
<p>The <code>vkbd</code> driver, like the pty(4) driver, provides two interfaces: a keyboard interface like the usual facility it is simulating (a virtual AT keyboard in the case of <code>vkbd</code>, or a terminal for pty(4)), and a character-special device “control” interface.</p>
<p>The virtual AT keyboards are named vkbd0, vkbd1, etc., one for each control device that has been opened.</p>
<p>The <code>vkbd</code> interface permits opens on the special control device /dev/vkbdctl. When this device is opened, <code>vkbd</code> will return a handle for the lowest unused vkbdctl device (use devname(3) to determine which).</p>
<p>Each virtual AT keyboard supports the usual keyboard interface <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)s, and thus can be used with kbdcontrol(1) like any other keyboard. The control device supports exactly the same <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)s as the virtual AT keyboard device. Writing AT scan codes to the control device generates an input on the virtual AT keyboard, as if the (non-existent) hardware had just received it.</p>
<p>The virtual AT keyboard control device, normally /dev/vkbdctl⟨<var>N</var>⟩, is exclusive-open (it cannot be opened if it is already open) and is restricted to the super-user. A <a href="/docs/linux/man/2-read/">read</a>(2) call will return the virtual AT keyboard status structure (defined in <code>&lt;dev/vkbd/vkbd_var.h&gt;</code>) if one is available; if not, it will either block until one is or return <code>EWOULDBLOCK</code>, depending on whether non-blocking I/O has been enabled.</p>
<p>A <a href="/docs/linux/man/2-write/">write</a>(2) call passes AT scan codes to be “received” from the virtual AT keyboard. Each AT scan code must be passed as <var>unsigned int</var>. Although AT scan codes must be passes as <var>unsigned int</var>s, the size of the buffer passed to <a href="/docs/linux/man/2-write/">write</a>(2) still should be in bytes, i.e.,</p> <pre>static unsigned int     codes[] =
{
/*      Make    Break */
        0x1e,   0x9e
};

int
main(void)
{
        int     fd, len;

        fd = open(&quot;/dev/vkbdctl0&quot;, O_RDWR);
        if (fd &lt; 0)
                err(1, &quot;open&quot;);

        /* Note sizeof(codes) - not 2! */
        len = write(fd, codes, sizeof(codes));
        if (len &lt; 0)
                err(1, &quot;write&quot;);

        close(fd);

        return (0);
}</pre> <p>Write will block if there is not enough space in the input queue.</p>
<p>The control device also supports <a href="/docs/linux/man/2-select/">select</a>(2) for read and write.</p>
<p>On the last close of the control device, the virtual AT keyboard is removed. All queued scan codes are thrown away.</p> <h2>SEE ALSO</h2>
<p>kbdcontrol(1), atkbdc(4), psm(4), syscons(4), vt(4)</p> <h2>HISTORY</h2>
<p>The <code>vkbd</code> module was implemented in FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>Maksim Yevmenkin &lt;<a href="mailto:m_evmenkin@yahoo.com">m_evmenkin@yahoo.com</a>&gt;</p> <h2>CAVEATS</h2>
<p>The <code>vkbd</code> interface is a software loopback mechanism, and, thus ddb(4) will not work with it. Current implementation of the syscons(4) driver can accept input from only one keyboard, even if it is virtual. Thus it is not possible to have both wired and virtual keyboard to be active at the same time. It is, however, in principal possible to obtain AT scan codes from the different sources and write them into the same virtual keyboard. The virtual keyboard state synchronization is the user's responsibility.</p>

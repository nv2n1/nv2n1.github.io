---
title: "TIOCLINUX(2)"
name: "tioclinux"
section: "2"
letter: "t"
url: "/docs/linux/man/2-tioclinux/"
description: "TIOCLINUX – ioctls for console terminal and virtual consoles"
---

<p>TIOCLINUX – ioctls for console terminal and virtual consoles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/tiocl.h&gt;  /* Definition of TIOCL_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, TIOCLINUX, void *argp);</code></pre><h2>DESCRIPTION</h2>
<p>The action of the following ioctls depends on the first byte in the struct pointed to by <i>argp</i>, referred to here as the <i>subcode</i>. These are legal only for the superuser or the owner of the current terminal.</p>
<dl> 
<dt><b>subcode</b>=<b>0</b></dt> 
<dd>Dump the screen. Disappeared in Linux 1.1.92. (With Linux 1.1.92 or later, read from <i>/dev/vcs</i>N or <i>/dev/vcsa</i>N instead.)</dd> 
<dt><b>subcode</b>=<b>1</b></dt> 
<dd>Get task information. Disappeared in Linux 1.1.92.</dd> 
<dt><b>subcode</b>=<b>TIOCL_SETSEL</b></dt> 
<dd>Set selection. <i>argp</i> points to a</dd>
<dd><pre>struct {
    char  subcode;
    short xs, ys, xe, ye;
    short sel_mode;
};
    </pre> </dd> 
 
<dd><i>xs</i> and <i>ys</i> are the starting column and row. <i>xe</i> and <i>ye</i> are the ending column and row. (Upper left corner is row=column=1.) <i>sel_mode</i> may be one of the following operations:</dd></dl> <dl> 
<dt><b>TIOCL_SELCHAR</b></dt> 
<dd>Select character-by-character. The indicated screen characters are highlighted and saved in a kernel buffer.</dd>
<dd>Since Linux 6.7, using this selection mode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl>
<dl> 
<dt><b>TIOCL_SELWORD</b></dt> 
<dd>Select word-by-word, expanding the selection outwards to align with word boundaries. The indicated screen characters are highlighted and saved in a kernel buffer.</dd>
<dd>Since Linux 6.7, using this selection mode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl>
<dl> 
<dt><b>TIOCL_SELLINE</b></dt> 
<dd>Select line-by-line, expanding the selection outwards to select full lines. The indicated screen characters are highlighted and saved in a kernel buffer.</dd>
<dd>Since Linux 6.7, using this selection mode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl>
<dl> 
<dt><b>TIOCL_SELPOINTER</b></dt> 
<dd>Show the pointer at position (<i>xs</i>, <i>ys</i>) or (<i>xe</i>, <i>ye</i>), whichever is later in text flow order.</dd> 
<dt><b>TIOCL_SELCLEAR</b></dt> 
<dd>Remove the current selection highlight, if any, from the console holding the selection.</dd>
<dd>This does not affect the stored selected text.</dd></dl>
<dl> 
<dt><b>TIOCL_SELMOUSEREPORT</b></dt> 
<dd>Make the terminal report (<i>xs</i>, <i>ys</i>) as the current mouse location using the <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) mouse tracking protocol (see <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4)). The lower 4 bits of <i>sel_mode</i> (<b>TIOCL_SELBUTTONMASK</b>) indicate the desired button press and modifier key information for the mouse event.</dd>
<dd>If mouse reporting is not enabled for the terminal, this operation yields an <b>EINVAL</b> error.</dd> 
 
<dd>Since Linux 6.7, using this selection mode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl> <dl> 
<dt><b>subcode</b>=<b>TIOCL_PASTESEL</b></dt> 
<dd>Paste selection. The characters in the selection buffer are written to <i>fd</i>.</dd>
<dd>Since Linux 6.7, using this subcode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl>
<dl> 
<dt><b>subcode</b>=<b>TIOCL_UNBLANKSCREEN</b></dt> 
<dd>Unblank the screen.</dd> 
<dt><b>subcode</b>=<b>TIOCL_SELLOADLUT</b></dt> 
<dd>Sets contents of a 256-bit look up table defining characters in a &quot;word&quot;, for word-by-word selection. (Since Linux 1.1.32.)</dd>
<dd>Since Linux 6.7, using this subcode requires the <b>CAP_SYS_ADMIN</b> capability.</dd></dl>
<dl> 
<dt><b>subcode</b>=<b>TIOCL_GETSHIFTSTATE</b></dt> 
<dd><i>argp</i> points to a char which is set to the value of the kernel variable <i>shift_state</i>. (Since Linux 1.1.32.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_GETMOUSEREPORTING</b></dt> 
<dd><i>argp</i> points to a char which is set to the value of the kernel variable <i>report_mouse</i>. (Since Linux 1.1.33.)</dd> 
<dt><b>subcode</b>=<b>8</b></dt> 
<dd>Dump screen width and height, cursor position, and all the character-attribute pairs. (Linux 1.1.67 through Linux 1.1.91 only. With Linux 1.1.92 or later, read from <i>/dev/vcsa*</i> instead.)</dd> 
<dt><b>subcode</b>=<b>9</b></dt> 
<dd>Restore screen width and height, cursor position, and all the character-attribute pairs. (Linux 1.1.67 through Linux 1.1.91 only. With Linux 1.1.92 or later, write to <i>/dev/vcsa*</i> instead.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_SETVESABLANK</b></dt> 
<dd>Handles the Power Saving feature of the new generation of monitors. VESA screen blanking mode is set to <i>argp[1]</i>, which governs what screen blanking does:</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Screen blanking is disabled.</dd> 
<dt><b>1</b></dt> 
<dd>The current video adapter register settings are saved, then the controller is programmed to turn off the vertical synchronization pulses. This puts the monitor into &quot;standby&quot; mode. If your monitor has an Off_Mode timer, then it will eventually power down by itself.</dd> 
<dt><b>2</b></dt> 
<dd>The current settings are saved, then both the vertical and horizontal synchronization pulses are turned off. This puts the monitor into &quot;off&quot; mode. If your monitor has no Off_Mode timer, or if you want your monitor to power down immediately when the blank_timer times out, then you choose this option. (<i>Caution:</i> Powering down frequently will damage the monitor.) (Since Linux 1.1.76.)</dd>
</dl> <dl> 
<dt><b>subcode</b>=<b>TIOCL_SETKMSGREDIRECT</b></dt> 
<dd>Change target of kernel messages (&quot;console&quot;): by default, and if this is set to <b>0</b>, messages are written to the currently active VT. The VT to write to is a single byte following <b>subcode</b>. (Since Linux 2.5.36.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_GETFGCONSOLE</b></dt> 
<dd>Returns the number of VT currently in foreground. (Since Linux 2.5.36.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_SCROLLCONSOLE</b></dt> 
<dd>Scroll the foreground VT by the specified amount of <i>lines</i> down, or half the screen if <b>0</b>. <i>lines</i> is *(((int32_t *)&amp;subcode) + 1). (Since Linux 2.5.67.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_BLANKSCREEN</b></dt> 
<dd>Blank the foreground VT, ignoring &quot;pokes&quot; (typing): can only be unblanked explicitly (by switching VTs, to text mode, etc.). (Since Linux 2.5.71.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_BLANKEDSCREEN</b></dt> 
<dd>Returns the number of VT currently blanked, <b>0</b> if none. (Since Linux 2.5.71.)</dd> 
<dt><b>subcode</b>=<b>16</b></dt> 
<dd>Never used.</dd> 
<dt><b>subcode</b>=<b>TIOCL_GETKMSGREDIRECT</b></dt> 
<dd>Returns target of kernel messages. (Since Linux 2.6.17.)</dd> 
<dt><b>subcode</b>=<b>TIOCL_GETBRACKETEDPASTE</b></dt> 
<dd>Returns <b>1</b> if the application advertised bracketed paste compatibility to the terminal, <b>0</b> otherwise. (Since Linux 6.16.)</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned (except where indicated). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp</i> is invalid.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Insufficient permission.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2)</p>

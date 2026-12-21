---
title: "GIO_UNISCRNMAP(2)"
name: "gio_uniscrnmap"
section: "2"
letter: "g"
url: "/docs/linux/man/2-gio_uniscrnmap/"
description: "ioctl_kd – ioctls for console terminal and virtual consoles"
---

<p>ioctl_kd – ioctls for console terminal and virtual consoles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/kd.h&gt;  /* Definition of op constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op, void *argp);</code></pre><h2>DESCRIPTION</h2>
<p>The following Linux-specific <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are supported for console terminals and virtual consoles.</p>
<dl> 
<dt><b>KDGETLED</b></dt> 
<dd>Get state of LEDs. <i>argp</i> points to a <i>uint8_t</i>. The lower three bits of <i>*argp</i> are set to the state of the LEDs, as follows: <table> <tr> <td>LED_CAP</td> <td>0x04</td> <td>caps lock led</td> </tr> <tr> <td>LED_NUM</td> <td>0x02</td> <td>num lock led</td> </tr> <tr> <td>LED_SCR</td> <td>0x01</td> <td>scroll lock led</td> </tr> </table> </dd> 
<dt><b>KDSETLED</b></dt> 
<dd>Set the LEDs. The LEDs are set to correspond to the lower three bits of the unsigned long integer in <i>argp</i>. However, if a higher order bit is set, the LEDs revert to normal: displaying the state of the keyboard functions of caps lock, num lock, and scroll lock.</dd>
</dl>
<p>Before Linux 1.1.54, the LEDs just reflected the state of the corresponding keyboard flags, and KDGETLED/KDSETLED would also change the keyboard flags. Since Linux 1.1.54 the LEDs can be made to display arbitrary information, but by default they display the keyboard flags. The following two ioctls are used to access the keyboard flags.</p>
<dl> 
<dt><b>KDGKBLED</b></dt> 
<dd>Get keyboard flags CapsLock, NumLock, ScrollLock (not lights). <i>argp</i> points to a <i>uint8_t</i> which is set to the flag state. The low order three bits (mask 0x7) get the current flag state, and the low order bits of the next nibble (mask 0x70) get the default flag state. (Since Linux 1.1.54.)</dd> 
<dt><b>KDSKBLED</b></dt> 
<dd>Set keyboard flags CapsLock, NumLock, ScrollLock (not lights). <i>argp</i> is an unsigned long integer that has the desired flag state. The low order three bits (mask 0x7) have the flag state, and the low order bits of the next nibble (mask 0x70) have the default flag state. (Since Linux 1.1.54.)</dd> 
<dt><b>KDGKBTYPE</b></dt> 
<dd>Get keyboard type. This returns the value KB_101, defined as 0x02.</dd> 
<dt><b>KDADDIO</b></dt> 
<dd>Add I/O port as valid. Equivalent to <i>ioperm(arg,1,1)</i>.</dd> 
<dt><b>KDDELIO</b></dt> 
<dd>Delete I/O port as valid. Equivalent to <i>ioperm(arg,1,0)</i>.</dd> 
<dt><b>KDENABIO</b></dt> 
<dd>Enable I/O to video board. Equivalent to <i>ioperm(0x3b4, 0x3df-0x3b4+1, 1)</i>.</dd> 
<dt><b>KDDISABIO</b></dt> 
<dd>Disable I/O to video board. Equivalent to <i>ioperm(0x3b4, 0x3df-0x3b4+1, 0)</i>.</dd> 
<dt><b>KDSETMODE</b></dt> 
<dd>Set text/graphics mode. <i>argp</i> is an unsigned integer containing one of: <table> <tr> <td>KD_TEXT</td> <td>0x00</td> </tr> <tr> <td>KD_GRAPHICS</td> <td>0x01</td> </tr> </table> </dd> 
<dt><b>KDGETMODE</b></dt> 
<dd>Get text/graphics mode. <i>argp</i> points to an <i>int</i> which is set to one of the values shown above for <b>KDSETMODE</b>.</dd> 
<dt><b>KDMKTONE</b></dt> 
<dd>Generate tone of specified length. The lower 16 bits of the unsigned long integer in <i>argp</i> specify the period in clock cycles, and the upper 16 bits give the duration in msec. If the duration is zero, the sound is turned off. Control returns immediately. For example, <i>argp</i> = (125&lt;&lt;16) + 0x637 would specify the beep normally associated with a ctrl-G. (Thus, since Linux 0.99pl1; broken in Linux 2.1.49-50.)</dd> 
<dt><b>KIOCSOUND</b></dt> 
<dd>Start or stop sound generation. The lower 16 bits of <i>argp</i> specify the period in clock cycles (that is, <i>argp</i> = 1193180/frequency). <i>argp</i> = 0 turns sound off. In either case, control returns immediately.</dd> 
<dt><b>GIO_CMAP</b></dt> 
<dd>Get the current default color map from kernel. <i>argp</i> points to a 48-byte array. (Since Linux 1.3.3.)</dd> 
<dt><b>PIO_CMAP</b></dt> 
<dd>Change the default text-mode color map. <i>argp</i> points to a 48-byte array which contains, in order, the Red, Green, and Blue values for the 16 available screen colors: 0 is off, and 255 is full intensity. The default colors are, in order: black, dark red, dark green, brown, dark blue, dark purple, dark cyan, light grey, dark grey, bright red, bright green, yellow, bright blue, bright purple, bright cyan, and white. (Since Linux 1.3.3.)</dd> 
<dt><b>GIO_FONT</b></dt> 
<dd>Gets 256-character screen font in expanded form. <i>argp</i> points to an 8192-byte array. Fails with error code <b>EINVAL</b> if the currently loaded font is a 512-character font, or if the console is not in text mode.</dd> 
<dt><b>GIO_FONTX</b></dt> 
<dd>Gets screen font and associated information. <i>argp</i> points to a <i>struct consolefontdesc</i> (see <b>PIO_FONTX</b>). On call, the <i>charcount</i> field should be set to the maximum number of characters that would fit in the buffer pointed to by <i>chardata</i>. On return, the <i>charcount</i> and <i>charheight</i> are filled with the respective data for the currently loaded font, and the <i>chardata</i> array contains the font data if the initial value of <i>charcount</i> indicated enough space was available; otherwise, the buffer is untouched and <i>errno</i> is set to <b>ENOMEM</b>. (Since Linux 1.3.1.)</dd> 
<dt><b>PIO_FONT</b></dt> 
<dd>Sets 256-character screen font. Load font into the EGA/VGA character generator. <i>argp</i> points to an 8192-byte map, with 32 bytes per character. Only the first <i>N</i> of them are used for an 8x<i>N</i> font (0 &lt; <i>N</i> &lt;= 32). This call also invalidates the Unicode mapping.</dd> 
<dt><b>PIO_FONTX</b></dt> 
<dd>Sets screen font and associated rendering information. <i>argp</i> points to a</dd>
<dd><pre>struct consolefontdesc {
    unsigned short charcount;  /* characters in font
                                  (256 or 512) */
    unsigned short charheight; /* scan lines per
                                  character (1-32) */
    char          *chardata;   /* font data in
                                  expanded form */
};
    </pre> </dd> 
 
<dd>If necessary, the screen will be appropriately resized, and <b>SIGWINCH</b> sent to the appropriate processes. This call also invalidates the Unicode mapping. (Since Linux 1.3.1.)</dd></dl>
<dl> 
<dt><b>PIO_FONTRESET</b></dt> 
<dd>Resets the screen font, size, and Unicode mapping to the bootup defaults. <i>argp</i> is unused, but should be set to NULL to ensure compatibility with future versions of Linux. (Since Linux 1.3.28.)</dd> 
<dt><b>GIO_SCRNMAP</b></dt> 
<dd>Get screen mapping from kernel. <i>argp</i> points to an area of size E_TABSZ, which is loaded with the font positions used to display each character. This call is likely to return useless information if the currently loaded font is more than 256 characters.</dd> 
<dt><b>GIO_UNISCRNMAP</b></dt> 
<dd>Get full Unicode screen mapping from kernel. <i>argp</i> points to an area of size <i>E_TABSZ*sizeof(unsigned short)</i>, which is loaded with the Unicodes each character represent. A special set of Unicodes, starting at U+F000, are used to represent &quot;direct to font&quot; mappings. (Since Linux 1.3.1.)</dd> 
<dt><b>PIO_SCRNMAP</b></dt> 
<dd>Loads the &quot;user definable&quot; (fourth) table in the kernel which maps bytes into console screen symbols. <i>argp</i> points to an area of size E_TABSZ.</dd> 
<dt><b>PIO_UNISCRNMAP</b></dt> 
<dd>Loads the &quot;user definable&quot; (fourth) table in the kernel which maps bytes into Unicodes, which are then translated into screen symbols according to the currently loaded Unicode-to-font map. Special Unicodes starting at U+F000 can be used to map directly to the font symbols. (Since Linux 1.3.1.)</dd> 
<dt><b>GIO_UNIMAP</b></dt> 
<dd>Get Unicode-to-font mapping from kernel. <i>argp</i> points to a</dd>
<dd><pre>struct unimapdesc {
    unsigned short  entry_ct;
    struct unipair *entries;
};
    </pre> </dd> 
 
<dd>where <i>entries</i> points to an array of</dd> 
 
<dd><pre>struct unipair {
    unsigned short unicode;
    unsigned short fontpos;
};
    </pre> </dd> 
 
<dd>(Since Linux 1.1.92.)</dd></dl>
<dl> 
<dt><b>PIO_UNIMAP</b></dt> 
<dd>Put unicode-to-font mapping in kernel. <i>argp</i> points to a <i>struct unimapdesc</i>. (Since Linux 1.1.92)</dd> 
<dt><b>PIO_UNIMAPCLR</b></dt> 
<dd>Clear table, possibly advise hash algorithm. <i>argp</i> points to a</dd>
<dd><pre>struct unimapinit {
    unsigned short advised_hashsize;  /* 0 if no opinion */
    unsigned short advised_hashstep;  /* 0 if no opinion */
    unsigned short advised_hashlevel; /* 0 if no opinion */
};
    </pre> </dd> 
 
<dd>(Since Linux 1.1.92.)</dd></dl>
<dl> 
<dt><b>KDGKBMODE</b></dt> 
<dd>Gets current keyboard mode. <i>argp</i> points to a <i>long</i> which is set to one of these: <table> <tr> <td>K_RAW</td> <td>0x00 /* Raw (scancode) mode */</td> </tr> <tr> <td>K_XLATE</td> <td>0x01 /* Translate keycodes using keymap */</td> </tr> <tr> <td>K_MEDIUMRAW</td> <td>0x02 /* Medium raw (scancode) mode */</td> </tr> <tr> <td>K_UNICODE</td> <td>0x03 /* Unicode mode */</td> </tr> <tr> <td>K_OFF</td> <td>0x04 /* Disabled mode (since Linux 2.6.39) */</td> </tr> </table> </dd> 
<dt><b>KDSKBMODE</b></dt> 
<dd>Sets current keyboard mode. <i>argp</i> is a <i>long</i> equal to one of the values shown for <b>KDGKBMODE</b>.</dd> 
<dt><b>KDGKBMETA</b></dt> 
<dd>Gets meta key handling mode. <i>argp</i> points to a <i>long</i> which is set to one of these: <table> <tr> <td>K_METABIT</td> <td>0x03</td> <td>set high order bit</td> </tr> <tr> <td>K_ESCPREFIX</td> <td>0x04</td> <td>escape prefix</td> </tr> </table> </dd> 
<dt><b>KDSKBMETA</b></dt> 
<dd>Sets meta key handling mode. <i>argp</i> is a <i>long</i> equal to one of the values shown above for <b>KDGKBMETA</b>.</dd> 
<dt><b>KDGKBENT</b></dt> 
<dd>Gets one entry in key translation table (keycode to action code). <i>argp</i> points to a</dd>
<dd><pre>struct kbentry {
    unsigned char  kb_table;
    unsigned char  kb_index;
    unsigned short kb_value;
};
    </pre> </dd> 
 
<dd>with the first two members filled in: <i>kb_table</i> selects the key table (0 &lt;= <i>kb_table</i> &lt; MAX_NR_KEYMAPS), and <i>kb_index</i> is the keycode (0 &lt;= <i>kb_index</i> &lt; NR_KEYS). <i>kb_value</i> is set to the corresponding action code, or K_HOLE if there is no such key, or K_NOSUCHMAP if <i>kb_table</i> is invalid.</dd></dl>
<dl> 
<dt><b>KDSKBENT</b></dt> 
<dd>Sets one entry in translation table. <i>argp</i> points to a <i>struct kbentry</i>.</dd> 
<dt><b>KDGKBSENT</b></dt> 
<dd>Gets one function key string. <i>argp</i> points to a</dd>
<dd><pre>struct kbsentry {
    unsigned char kb_func;
    unsigned char kb_string[512];
};
    </pre> </dd> 
 
<dd><i>kb_string</i> is set to the (null-terminated) string corresponding to the <i>kb_func</i>th function key action code.</dd></dl>
<dl> 
<dt><b>KDSKBSENT</b></dt> 
<dd>Sets one function key string entry. <i>argp</i> points to a <i>struct kbsentry</i>.</dd> 
<dt><b>KDGKBDIACR</b></dt> 
<dd>Read kernel accent table. <i>argp</i> points to a</dd>
<dd><pre>struct kbdiacrs {
    unsigned int   kb_cnt;
    struct kbdiacr kbdiacr[256];
};
    </pre> </dd> 
 
<dd>where <i>kb_cnt</i> is the number of entries in the array, each of which is a</dd> 
 
<dd><pre>struct kbdiacr {
    unsigned char diacr;
    unsigned char base;
    unsigned char result;
};
    </pre> </dd></dl>
<dl> 
<dt><b>KDGETKEYCODE</b></dt> 
<dd>Read kernel keycode table entry (scan code to keycode). <i>argp</i> points to a</dd>
<dd><pre>struct kbkeycode {
    unsigned int scancode;
    unsigned int keycode;
};
    </pre> </dd> 
 
<dd><i>keycode</i> is set to correspond to the given <i>scancode</i>. (89 &lt;= <i>scancode</i> &lt;= 255 only. For 1 &lt;= <i>scancode</i> &lt;= 88, <i>keycode</i>==<i>scancode</i>.) (Since Linux 1.1.63.)</dd></dl>
<dl> 
<dt><b>KDSETKEYCODE</b></dt> 
<dd>Write kernel keycode table entry. <i>argp</i> points to a <i>struct kbkeycode</i>. (Since Linux 1.1.63.)</dd> 
<dt><b>KDSIGACCEPT</b></dt> 
<dd>The calling process indicates its willingness to accept the signal <i>argp</i> when it is generated by pressing an appropriate key combination. (1 &lt;= <i>argp</i> &lt;= NSIG). (See <i>spawn_console</i>() in <i>linux/drivers/char/keyboard.c</i>.)</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned (except where indicated). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>argp</i> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_console/">ioctl_console</a></b>(2)</p>

---
title: "sysmouse(4)"
name: "sysmouse"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sysmouse/"
description: "sysmouse – virtualized mouse driver"
---

<p><code>sysmouse</code> – virtualized mouse driver</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mouse.h&gt;
#include &lt;sys/consio.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The console driver, in conjunction with the mouse daemon moused(8), supplies mouse data to the user process in the standardized way via the <code>sysmouse</code> driver. This arrangement makes it possible for the console and the user process (such as the X Window System) to share the mouse.</p>
<p>The user process which wants to utilize mouse operation simply opens /dev/sysmouse with a <a href="/docs/linux/man/2-open/">open</a>(2) call and reads mouse data from the device via <a href="/docs/linux/man/2-read/">read</a>(2). Make sure that moused(8) is running, otherwise the user process will not see any data coming from the mouse.</p> <h3>Operation Levels</h3>
<p>The <code>sysmouse</code> driver has two levels of operation. The current operation level can be referred to and changed via ioctl calls.</p>
<p>The level zero, the basic level, is the lowest level at which the driver offers the basic service to user programs. The <code>sysmouse</code> driver provides horizontal and vertical movement of the mouse and state of up to three buttons in the MouseSystems format as follows.</p>

<dl> 
<dt>Byte 1</dt> 
<dd> <dl> 
<dt>bit 7</dt> 
<dd>Always one.</dd> 
<dt>bit 6..3</dt> 
<dd>Always zero.</dd> 
<dt>bit 2</dt> 
<dd>Left button status; cleared if pressed, otherwise set.</dd> 
<dt>bit 1</dt> 
<dd>Middle button status; cleared if pressed, otherwise set. Always one, if the device does not have the middle button.</dd> 
<dt>bit 0</dt> 
<dd>Right button status; cleared if pressed, otherwise set.</dd> </dl> </dd> 
<dt>Byte 2</dt> 
<dd>The first half of horizontal movement count in two's complement; -128 through 127.</dd> 
<dt>Byte 3</dt> 
<dd>The first half of vertical movement count in two's complement; -128 through 127.</dd> 
<dt>Byte 4</dt> 
<dd>The second half of the horizontal movement count in two's complement; -128 through 127. To obtain the full horizontal movement count, add the byte 2 and 4.</dd> 
<dt>Byte 5</dt> 
<dd>The second half of the vertical movement count in two's complement; -128 through 127. To obtain the full vertical movement count, add the byte 3 and 5.</dd>
</dl>
<p>At the level one, the extended level, mouse data is encoded in the standard format <code>MOUSE_PROTO_SYSMOUSE</code> as defined in <a href="/docs/linux/man/4-mouse/">mouse</a>(4).</p> <h2>IOCTLS</h2>
<p>This section describes two classes of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands: commands for the <code>sysmouse</code> driver itself, and commands for the console and the console control drivers.</p> <h3>Sysmouse Ioctls</h3>
<p>There are a few commands for mouse drivers. General description of the commands is given in <a href="/docs/linux/man/4-mouse/">mouse</a>(4). Following are the features specific to the <code>sysmouse</code> driver.</p>

<dl> 
<dt><code>MOUSE_GETLEVEL</code> <var>int *level</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>MOUSE_SETLEVEL</code> <var>int *level</var></dt> 
<dd>These commands manipulate the operation level of the mouse driver.  </dd> 
<dt><code>MOUSE_GETHWINFO</code> <var>mousehw_t *hw</var></dt> 
<dd>Returns the hardware information of the attached device in the following structure. Only the <var>iftype</var> field is guaranteed to be filled with the correct value in the current version of the <code>sysmouse</code> driver. <pre>typedef struct mousehw {
    int buttons;    /* number of buttons */
    int iftype;     /* I/F type */
    int type;       /* mouse/track ball/pad... */
    int model;      /* I/F dependent model ID */
    int hwid;       /* I/F dependent hardware ID */
} mousehw_t;</pre> <p>The <var>buttons</var> field holds the number of buttons detected by the driver.</p> <p>The <var>iftype</var> is always <code>MOUSE_IF_SYSMOUSE</code>.</p> <p>The <var>type</var> tells the device type: <code>MOUSE_MOUSE</code>, <code>MOUSE_TRACKBALL</code>, <code>MOUSE_STICK</code>, <code>MOUSE_PAD</code>, or <code>MOUSE_UNKNOWN</code>.</p> <p>The <var>model</var> is always <code>MOUSE_MODEL_GENERIC</code> at the operation level 0. It may be <code>MOUSE_MODEL_GENERIC</code> or one of <code>MOUSE_MODEL_XXX</code> constants at higher operation levels.</p> <p>The <var>hwid</var> is always zero.</p>  </dd> 
<dt><code>MOUSE_GETMODE</code> <var>mousemode_t *mode</var></dt> 
<dd>The command gets the current operation parameters of the mouse driver. <pre>typedef struct mousemode {
    int protocol;    /* MOUSE_PROTO_XXX */
    int rate;        /* report rate (per sec) */
    int resolution;  /* MOUSE_RES_XXX, -1 if unknown */
    int accelfactor; /* acceleration factor */
    int level;       /* driver operation level */
    int packetsize;  /* the length of the data packet */
    unsigned char syncmask[2]; /* sync. bits */
} mousemode_t;</pre> <p>The <var>protocol</var> field tells the format in which the device status is returned when the mouse data is read by the user program. It is <code>MOUSE_PROTO_MSC</code> at the operation level zero. <code>MOUSE_PROTO_SYSMOUSE</code> at the operation level one.</p> <p>The <var>rate</var> is always set to -1.</p> <p>The <var>resolution</var> is always set to -1.</p> <p>The <var>accelfactor</var> is always 0.</p> <p>The <var>packetsize</var> field specifies the length of the data packet. It depends on the operation level.</p>  <dl> 
<dt><i>level 0</i></dt> 
<dd>5 bytes</dd> 
<dt><i>level 1</i></dt> 
<dd>8 bytes</dd> </dl> <p>The array <var>syncmask</var> holds a bit mask and pattern to detect the first byte of the data packet. <var>syncmask[0]</var> is the bit mask to be ANDed with a byte. If the result is equal to <var>syncmask[1]</var>, the byte is likely to be the first byte of the data packet. Note that this method of detecting the first byte is not 100% reliable; thus, it should be taken only as an advisory measure.</p>  </dd> 
<dt><code>MOUSE_SETMODE</code> <var>mousemode_t *mode</var></dt> 
<dd>The command changes the current operation parameters of the mouse driver as specified in <var>mode</var>. Only <var>level</var> may be modifiable. Setting values in the other field does not generate error and has no effect.  </dd> 
<dt><code>MOUSE_READDATA</code> <var>mousedata_t *data</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>MOUSE_READSTATE</code> <var>mousedata_t *state</var></dt> 
<dd>These commands are not supported by the <code>sysmouse</code> driver.  </dd> 
<dt><code>MOUSE_GETSTATUS</code> <var>mousestatus_t *status</var></dt> 
<dd>The command returns the current state of buttons and movement counts in the structure as defined in <a href="/docs/linux/man/4-mouse/">mouse</a>(4).</dd>
</dl> <h3>Console and Consolectl Ioctls</h3>
<p>The user process issues console <code>ioctl</code>() calls to the current virtual console in order to control the mouse pointer. The console <code>ioctl</code>() also provides a method for the user process to receive a <a href="/docs/linux/man/3-signal/">signal</a>(3) when a button is pressed.</p>
<p>The mouse daemon moused(8) uses <code>ioctl</code>() calls to the console control device /dev/consolectl to inform the console of mouse actions including mouse movement and button status.</p>
<p>Both classes of <code>ioctl</code>() commands are defined as <code>CONS_MOUSECTL</code> which takes the following argument.</p> <pre>struct mouse_info {
    int operation;
    union {
        struct mouse_data data;
        struct mouse_mode mode;
        struct mouse_event event;
    } u;
};</pre> 
<dl> 
<dt><var>operation</var></dt> 
<dd>This can be one of  <dl> 
<dt><code>MOUSE_SHOW</code></dt> 
<dd>Enables and displays mouse cursor.</dd> 
<dt><code>MOUSE_HIDE</code></dt> 
<dd>Disables and hides mouse cursor.</dd> 
<dt><code>MOUSE_MOVEABS</code></dt> 
<dd>Moves mouse cursor to position supplied in <var>u.data</var>.</dd> 
<dt><code>MOUSE_MOVEREL</code></dt> 
<dd>Adds position supplied in <var>u.data</var> to current position.</dd> 
<dt><code>MOUSE_GETINFO</code></dt> 
<dd>Returns current mouse position in the current virtual console and button status in <var>u.data</var>.</dd> 
<dt><code>MOUSE_MODE</code></dt> 
<dd>This sets the <a href="/docs/linux/man/3-signal/">signal</a>(3) to be delivered to the current process when a button is pressed. The signal to be delivered is set in <var>u.mode</var>.</dd> </dl> <p>The above operations are for virtual consoles. The operations defined below are for the console control device and are used by moused(8) to pass mouse data to the console driver.</p>  <dl> 
<dt><code>MOUSE_ACTION</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>MOUSE_MOTION_EVENT</code></dt> 
<dd>These operations take the information in <var>u.data</var> and act upon it. Mouse data will be sent to the <code>sysmouse</code> driver if it is open. <code>MOUSE_ACTION</code> also processes button press actions and sends signal to the process if requested or performs cut and paste operations if the current console is a text interface.</dd> 
<dt><code>MOUSE_BUTTON_EVENT</code></dt> 
<dd><var>u.data</var> specifies a button and its click count. The console driver will use this information for signal delivery if requested or for cut and paste operations if the console is in text mode.</dd> </dl> <p><code>MOUSE_MOTION_EVENT</code> and <code>MOUSE_BUTTON_EVENT</code> are newer interface and are designed to be used together. They are intended to replace functions performed by <code>MOUSE_ACTION</code> alone.</p>  </dd> 
<dt><var>u</var></dt> 
<dd>This union is one of  <dl> 
<dt><var>data</var></dt> 
<dd> <pre>struct mouse_data {
    int x;
    int y;
    int z;
    int buttons;
};</pre> <p><var>x</var>, <var>y</var> and <var>z</var> represent movement of the mouse along respective directions. <var>buttons</var> tells the state of buttons. It encodes up to 31 buttons in the bit 0 though the bit 30. If a button is held down, the corresponding bit is set.</p>  </dd> 
<dt><var>mode</var></dt> 
<dd> <pre>struct mouse_mode {
    int mode;
    int signal;
};</pre> <p>The <var>signal</var> field specifies the signal to be delivered to the process. It must be one of the values defined in <code>&lt;signal.h&gt;</code>. The <var>mode</var> field is currently unused.</p>  </dd> 
<dt><var>event</var></dt> 
<dd> <pre>struct mouse_event {
    int id;
    int value;
};</pre> <p>The <var>id</var> field specifies a button number as in <var>u.data.buttons</var>. Only one bit/button is set. The <var>value</var> field holds the click count: the number of times the user has clicked the button successively.</p> </dd> </dl> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/consolectl</dt> 
<dd>device to control the console</dd> 
<dt>/dev/sysmouse</dt> 
<dd>virtualized mouse driver</dd> 
<dt>/dev/ttyv%d</dt> 
<dd>virtual consoles</dd>
</dl> <h2>SEE ALSO</h2>
<p>vidcontrol(1), <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/3-signal/">signal</a>(3), <a href="/docs/linux/man/4-mouse/">mouse</a>(4), moused(8)</p> <h2>HISTORY</h2>
<p>The <code>sysmouse</code> driver first appeared in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>This manual page was written by John-Mark Gurney &lt;<a href="mailto:jmg@FreeBSD.org">jmg@FreeBSD.org</a>&gt; and Kazutaka Yokota &lt;<a href="mailto:yokota@FreeBSD.org">yokota@FreeBSD.org</a>&gt;.</p>

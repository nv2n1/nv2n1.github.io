---
title: "mse(4)"
name: "mse"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mse/"
description: "mse – bus and InPort mice driver"
---

<p><code>mse</code> – bus and InPort mice driver</p> <h2>SYNOPSIS</h2>
<p>device mse</p><p>In /boot/device.hints: hint.mse.0.at="isa" hint.mse.0.port="0x23c" hint.mse.0.irq="5"</p><h2>DESCRIPTION</h2>
<p>The <code>mse</code> driver provides support for the bus mouse and the InPort mouse, which are often collectively called ``bus'' mice, as these mice are sold with an interface card which needs to be installed in an expansion bus slot. The interface circuit may come on an integrated I/O card or as an option on video cards.</p>
<p>The bus and InPort mice have two or three buttons, and a D-sub 9-pin male connector or a round DIN 9-pin male connector.</p>
<p>The primary port address of the bus and InPort mouse interface cards is usually 0x23c. Some cards may also be set to use the secondary port address at 0x238. The interface cards require a single IRQ, which may be 2, 3, 4 or 5. Some cards may offer additional IRQs. The port number and the IRQ number are configured by jumpers on the cards or by software provided with the card.</p>
<p>Frequency, or report rate, at which the device sends movement and button state reports to the host system, may also be configurable on some interface cards. It may be 15, 30, 60 or 120Hz.</p>
<p>The difference between the two types of the mice is not in mouse devices (in fact they are exactly the same). But in the circuit on the interface cards. This means that the device from a bus mouse package can be connected to the interface card from an InPort mouse package, or vice versa, provided that their connectors match.</p> <h3>Operation Levels</h3>
<p>The <code>mse</code> driver has two levels of operation. The current operation level can be set via an ioctl call.</p>
<p>At the level zero the basic support is provided; the device driver will report horizontal and vertical movement of the attached device and state of up to three buttons in the format described below. It is a subset of the MouseSystems protocol.</p>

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
<dd>Horizontal movement count in two's compliment; -128 through 127.</dd> 
<dt>Byte 3</dt> 
<dd>Vertical movement count in two's compliment; -128 through 127.</dd> 
<dt>Byte 4</dt> 
<dd>Always zero.</dd> 
<dt>Byte 5</dt> 
<dd>Always zero.</dd>
</dl>
<p>This is the default level of operation and the driver is initially at this level when opened by the user program.</p>
<p>At the operation level one (extended level), a data packet is encoded in the standard format <code>MOUSE_PROTO_SYSMOUSE</code> as defined in <a href="/docs/linux/man/4-mouse/">mouse</a>(4).</p> <h3>Acceleration</h3>
<p>The <code>mse</code> driver can somewhat `accelerate' the movement of the pointing device. The faster you move the device, the further the pointer travels on the screen. The driver has an internal variable which governs the effect of the acceleration. Its value can be modified via the driver flag or via an ioctl call.</p> <h3>Device Number</h3>
<p>The minor device number of the <code>mse</code> is made up of:</p> <pre>minor = (`unit' &lt;&lt; 1) | `non-blocking'</pre> <p>where `unit' is the device number (usually 0) and the `non-blocking' bit is set to indicate ``do not block waiting for mouse input, return immediately''. The `non-blocking' bit should be set for <i>XFree86</i>, therefore the minor device number usually used for <i>XFree86</i> is 1. See FILES for device node names.</p> <h2>DRIVER CONFIGURATION</h2> <h3>Driver Flags</h3>
<p>The <code>mse</code> driver accepts the following driver flag. Set it in the kernel configuration file (see config(8)) or in the User Configuration Menu at the boot time (see boot(8)).</p>
<dl> 
<dt>bit 4..7 ACCELERATION</dt> 
<dd>This flag controls the amount of acceleration effect. The smaller the value of this flag is, more sensitive the movement becomes. The minimum value allowed, thus the value for the most sensitive setting, is one. Setting this flag to zero will completely disables the acceleration effect.</dd>
</dl> <h2>IOCTLS</h2>
<p>There are a few <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) commands for mouse drivers. These commands and related structures and constants are defined in <code>&lt;sys/mouse.h&gt;</code>. General description of the commands is given in <a href="/docs/linux/man/4-mouse/">mouse</a>(4). This section explains the features specific to the <code>mse</code> driver.</p>

<dl> 
<dt><code>MOUSE_GETLEVEL</code> <var>int *level</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>MOUSE_SETLEVEL</code> <var>int *level</var></dt> 
<dd>These commands manipulate the operation level of the <code>mse</code> driver.  </dd> 
<dt><code>MOUSE_GETHWINFO</code> <var>mousehw_t *hw</var></dt> 
<dd>Returns the hardware information of the attached device in the following structure. Only the <code>iftype</code> field is guaranteed to be filled with the correct value by the current version of the <code>mse</code> driver. <pre>typedef struct mousehw {
    int buttons;    /* number of buttons */
    int iftype;     /* I/F type */
    int type;       /* mouse/track ball/pad... */
    int model;      /* I/F dependent model ID */
    int hwid;       /* I/F dependent hardware ID */
} mousehw_t;</pre> <p>The <code>buttons</code> field holds the number of buttons on the device.</p> <p>The <code>iftype</code> is either <code>MOUSE_IF_BUS</code> or <code>MOUSE_IF_INPORT</code>.</p> <p>The <code>type</code> may be <code>MOUSE_MOUSE</code>, <code>MOUSE_TRACKBALL</code>, <code>MOUSE_STICK</code>, <code>MOUSE_PAD</code>, or <code>MOUSE_UNKNOWN</code>.</p> <p>The <code>model</code> is always <code>MOUSE_MODEL_GENERIC</code> at the operation level 0. It may be <code>MOUSE_MODEL_GENERIC</code> or one of <code>MOUSE_MODEL_XXX</code> constants at higher operation levels.</p> <p>The <code>hwid</code> is always 0.</p>  </dd> 
<dt><code>MOUSE_GETMODE</code> <var>mousemode_t *mode</var></dt> 
<dd>The command gets the current operation parameters of the mouse driver. <pre>typedef struct mousemode {
    int protocol;    /* MOUSE_PROTO_XXX */
    int rate;        /* report rate (per sec), -1 if unknown */
    int resolution;  /* MOUSE_RES_XXX, -1 if unknown */
    int accelfactor; /* acceleration factor */
    int level;       /* driver operation level */
    int packetsize;  /* the length of the data packet */
    unsigned char syncmask[2]; /* sync. bits */
} mousemode_t;</pre> <p>The <code>protocol</code> is either <code>MOUSE_PROTO_BUS</code> or <code>MOUSE_PROTO_INPORT</code> at the operation level zero. <code>MOUSE_PROTO_SYSMOUSE</code> at the operation level one.</p> <p>The <code>rate</code> is the status report rate (reports/sec) at which the device will send movement report to the host computer. As there is no standard to detect the current setting, this field is always set to -1.</p> <p>The <code>resolution</code> is always set to -1.</p> <p>The <code>accelfactor</code> field holds a value to control acceleration feature (see Acceleration). It is zero or greater. If it is zero, acceleration is disabled.</p> <p>The <code>packetsize</code> field specifies the length of the data packet. It depends on the operation level.</p>  <dl> 
<dt><i>level 0</i></dt> 
<dd>5 bytes</dd> 
<dt><i>level 1</i></dt> 
<dd>8 bytes</dd> </dl> <p>The array <code>syncmask</code> holds a bit mask and pattern to detect the first byte of the data packet. <code>syncmask[0]</code> is the bit mask to be ANDed with a byte. If the result is equal to <code>syncmask[1]</code>, the byte is likely to be the first byte of the data packet. Note that this detection method is not 100% reliable, thus, should be taken only as an advisory measure.</p> <p>Only <code>level</code> and <code>accelfactor</code> are modifiable by the <code>MOUSE_SETMODE</code> command. Changing the other field does not cause error, but has no effect.</p>  </dd> 
<dt><code>MOUSE_SETMODE</code> <var>mousemode_t *mode</var></dt> 
<dd>The command changes the current operation parameters of the mouse driver as specified in <var>mode</var>. Only <code>level</code> and <code>accelfactor</code> may be modifiable. Setting values in the other field does not generate error and has no effect.  </dd> 
<dt><code>MOUSE_READDATA</code> <var>mousedata_t *data</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>MOUSE_READSTATE</code> <var>mousedata_t *state</var></dt> 
<dd>These commands are not supported by the <code>mse</code> driver.  </dd> 
<dt><code>MOUSE_GETSTATUS</code> <var>mousestatus_t *status</var></dt> 
<dd>The command returns the current state of buttons and movement counts as described in <a href="/docs/linux/man/4-mouse/">mouse</a>(4).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/mse0</dt> 
<dd>`non-blocking' device node in the system without <i>devfs</i>, `blocking' under <i>devfs</i>.</dd> 
<dt>/dev/nmse0</dt> 
<dd>`non-blocking' device node under <i>devfs</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>device mse</code></p>
<p>In /boot/device.hints:</p>
<p><code>hint.mse.0.at=&quot;isa&quot;</code></p>
<p><code>hint.mse.0.port=&quot;0x23c&quot;</code></p>
<p><code>hint.mse.0.irq=&quot;5&quot;</code></p>
<p>Add the <code>mse</code> driver at the primary port address with the IRQ 5.</p>

<p><code>device mse</code></p>

<p><code>hint.mse.1.at=&quot;isa&quot;</code></p>
<p><code>hint.mse.1.port=&quot;0x238&quot;</code></p>
<p><code>hint.mse.1.irq=&quot;4&quot;</code></p>
<p><code>hint.mse.1.flags=&quot;0x30&quot;</code></p>
<p>Define the <code>mse</code> driver at the secondary port address with the IRQ 4 and the acceleration factor of 3.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), <a href="/docs/linux/man/4-mouse/">mouse</a>(4), psm(4), sysmouse(4), moused(8)</p> <h2>CAVEATS</h2>
<p>Some bus mouse interface cards generate interrupts at the fixed report rate when enabled, whether or not the mouse state is changing. The others generate interrupts only when the state is changing.</p>

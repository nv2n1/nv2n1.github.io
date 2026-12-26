---
title: "xquerydevicestate(3)"
name: "xquerydevicestate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerydevicestate/"
description: "XQueryDeviceState – query the state of an extension input device."
---

<p>XQueryDeviceState – query the state of an extension input device.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
XDeviceState* XQueryDeviceState( Display *display,
                                 XDevice *device);
display
       Specifies the connection to the X server.
device
       Specifies the device whose state is to be queried.</code></pre><h2>DESCRIPTION</h2> <pre>The XQueryDeviceState request queries the state of an input
device. The current state of keys and buttons (up or down), and
valuators (current value) on the device is reported by this
request. Each key or button is represented by a bit in the
XDeviceState structure that is returned. Valuators on the
device report 0 if they are reporting relative information, and
the current value if they are reporting absolute information.</pre>  <pre>XQueryDeviceState can generate a BadDevice error.</pre>  <pre>Structures:</pre>  <pre>The XDeviceState structure contains:</pre>  <pre>typedef struct {
    XID device_id;
    int num_classes;
    XInputClass *data;
} XDeviceState;</pre>  <pre>The XValuatorState structure contains:</pre>  <pre>typedef struct {
    unsigned char class;
    unsigned char length;
    unsigned char num_valuators;
    unsigned char mode;
    int *valuators;
} XValuatorState;</pre>  <pre>The XKeyState structure contains:</pre>  <pre>typedef struct {
    unsigned char class;
    unsigned char length;
    short     num_keys;
    char keys[32];
} XKeyState;</pre>  <pre>The XButtonState structure contains:</pre>  <pre>typedef struct {
    unsigned char class;
    unsigned char length;
    short     num_buttons;
    char buttons[32];
} XButtonState;</pre> <h2>DIAGNOSTICS</h2> <pre>BadDevice
       An invalid device was specified. The specified device
       does not exist or has not been opened by this client via
       XOpenInputDevice. This error may also occur if some
       other client has caused the specified device to become
       the X keyboard or X pointer device via the
       XChangeKeyboardDevice or XChangePointerDevice requests.</pre>

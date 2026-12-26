---
title: "xclosedevice(3)"
name: "xclosedevice"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xclosedevice/"
description: "XOpenDevice, XCloseDevice – open or close an extension input device"
---

<p>XOpenDevice, XCloseDevice – open or close an extension input device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
XDevice *XOpenDevice( Display *display,
                      XID device_id);
XCloseDevice( Display *display,
              XDevice *device);
display
       Specifies the connection to the X server.
device_id
       Specifies the id of the device to be opened
device
       Specifies the device to be closed</code></pre><h2>DESCRIPTION</h2> <pre>The XOpenDevice request makes an input device accessible to a
client through input extension protocol requests. If
successful, it returns a pointer to an XDevice structure.</pre>  <pre>The XCloseDevice request makes an input device inaccessible to
a client through input extension protocol requests. Before
terminating, and client that has opened input devices through
the input extension should close them via CloseDevice.</pre>  <pre>When a client makes an XCloseDevice request, any active grabs
that the client has on the device are released. Any event
selections that the client has are deleted, as well as any
passive grabs. If the requesting client is the last client
accessing the device, the server may disable all access by X to
the device.</pre>  <pre>XOpenDevice and XCloseDevice can generate a BadDevice error.</pre> <p>Structures</p>
 <pre>The XDevice structure returned by XOpenDevice contains:
             typedef struct {
             XID device_id;
             int num_classes;
             XInputClassInfo *classes;
             } XDevice;</pre>  <pre>The classes field is a pointer to an array of XInputClassInfo
structures. Each element of this array contains an event type
base for a class of input supported by the specified device.
The num_classes field indicates the number of elements in the
classes array.</pre>  <pre>The XInputClassInfo structure contains:</pre>  <pre>typedef struct {
    unsigned char input_class;
    unsigned char event_type_base;
} XInputClassInfo;</pre>  <pre>The input_class field identifies one class of input supported
by the device. Defined types include KeyClass, ButtonClass,
ValuatorClass, ProximityClass, FeedbackClass, FocusClass, and
OtherClass. The event_type_base identifies the event type of
the first event in that class.</pre>  <pre>The information contained in the XInputClassInfo structure is
used by macros to obtain the event classes that clients use in
making XSelectExtensionEvent requests. Currently defined macros
include DeviceKeyPress, DeviceKeyRelease, DeviceButtonPress,
DeviceButtonRelease, DeviceMotionNotify, DeviceFocusIn,
DeviceFocusOut, ProximityIn, ProximityOut, DeviceStateNotify,
DeviceMappingNotify, ChangeDeviceNotify,
DevicePointerMotionHint, DeviceButton1Motion,
DeviceButton2Motion, DeviceButton3Motion, DeviceButton4Motion,
DeviceButton5Motion, DeviceButtonMotion, DeviceOwnerGrabButton,
DeviceButtonPressGrab, and NoExtensionEvent.</pre>  <pre>To obtain the proper event class for a particular device, one
of the above macros is invoked using the XDevice structure for
that device. For example,
             DeviceKeyPress (*device, type, eventclass);</pre>  <pre>returns the DeviceKeyPress event type and the eventclass for
DeviceKeyPress events from the specified device.</pre>  <pre>This eventclass can then be used in an XSelectExtensionEvent
request to ask the server to send DeviceKeyPress events from
this device. When a selected event is received via XNextEvent,
the type can be used for comparison with the type in the event.</pre> <h2>DIAGNOSTICS</h2> <pre>BadDevice
       An invalid device was specified. The specified device
       does not exist, or is the X keyboard or X pointer. This
       error may also occur if some other client has caused the
       specified device to become the X keyboard or X pointer
       device via the XChangeKeyboardDevice or
       XChangePointerDevice requests.</pre>

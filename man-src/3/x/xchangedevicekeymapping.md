---
title: "xchangedevicekeymapping(3)"
name: "xchangedevicekeymapping"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xchangedevicekeymapping/"
description: "XGetDeviceKeyMapping, XChangeDeviceKeyMapping – query or change device key mappings"
---

<p>XGetDeviceKeyMapping, XChangeDeviceKeyMapping – query or change device key mappings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
KeySym *XGetDeviceKeyMapping( Display *display,
                              XDevice *device,
                              KeyCode first_keycode,
                              int keycode_count,
                              int *keysyms_per_keycode_return);
display
       Specifies the connection to the X server.
device
       Specifies the device whose key mapping is to be queried
       or modified.
first_keycode
       Specifies the first KeyCode to be returned.
keycode_count
       Specifies the number of KeyCodes to be returned or
       modified.
keysyms_per_keycode
       Specifies the number of KeySyms per KeyCode.
keysyms_per_keycode_return
       Specifies the address of a variable into which the
       number of KeySyms per KeyCode will be returned.
keysyms
       Specifies the address of an array of KeySyms.</code></pre><h2>DESCRIPTION</h2> <pre>For the specified device, the XGetDeviceKeyMapping request
returns the symbols for the specified number of KeyCodes
starting with first_keycode. The value specified in
first_keycode must be greater than or equal to min_keycode as
returned by XListInputDevices, or a BadValue error results. In
addition, the following expression must be less than or equal
to max_keycode as returned by XListInputDevices:</pre>  <pre>first_keycode + keycode_count - 1</pre>  <pre>If this is not the case, a BadValue error results. The number
of elements in the KeySyms list is:</pre>  <pre>keycode_count * keysyms_per_keycode_return</pre>  <pre>KeySym number N, counting from zero, for KeyCode K has the
following index in the list, counting from zero: (K -
first_code) * keysyms_per_code_return + N</pre>  <pre>The X server arbitrarily chooses the keysyms_per_keycode_return
value to be large enough to report all requested symbols. A
special KeySym value of NoSymbol is used to fill in unused
elements for individual KeyCodes. To free the storage returned
by XGetDeviceKeyMapping, use XFree.</pre>  <pre>If the specified device does not support input class keys, a
BadMatch error will result.</pre>  <pre>XGetDeviceKeyMapping can generate a BadDevice, BadMatch, or
BadValue error.</pre>  <pre>For the specified device, the XChangeDeviceKeyMapping request
defines the symbols for the specified number of KeyCodes
starting with first_keycode. The symbols for KeyCodes outside
this range remain unchanged. The number of elements in keysyms
must be:</pre>  <pre>num_codes * keysyms_per_keycode</pre>  <pre>The specified first_keycode must be greater than or equal to
min_keycode returned by XListInputDevices, or a BadValue error
results. In addition, the following expression must be less
than or equal to max_keycode as returned by XListInputDevices,
or a BadValue error results:</pre>  <pre>first_keycode + num_codes - 1</pre>  <pre>KeySym number N, counting from zero, for KeyCode K has the
following index in keysyms, counting from zero:</pre>  <pre>(K - first_keycode) * keysyms_per_keycode + N</pre>  <pre>The specified keysyms_per_keycode can be chosen arbitrarily by
the client to be large enough to hold all desired symbols. A
special KeySym value of NoSymbol should be used to fill in
unused elements for individual KeyCodes. It is legal for
NoSymbol to appear in nontrailing positions of the effective
list for a KeyCode. XChangeDeviceKeyMapping generates a
DeviceMappingNotify event that is sent to all clients that have
selected that type of event.</pre>  <pre>There is no requirement that the X server interpret this
mapping. It is merely stored for reading and writing by
clients.</pre>  <pre>If the specified device does not support input class keys, a
BadMatch error results.</pre>  <pre>XChangeDeviceKeyMapping can generate a BadDevice, BadMatch,
BadAlloc, or BadValue error.</pre> <h2>DIAGNOSTICS</h2> <pre>BadDevice
       An invalid device was specified. The specified device
       does not exist or has not been opened by this client via
       XOpenInputDevice. This error may also occur if the
       specified device is the X keyboard or X pointer device.</pre>  <pre>BadMatch
       This error may occur if an XGetDeviceKeyMapping or
       XChangeDeviceKeyMapping request was made specifying a
       device that has no keys.</pre>  <pre>BadValue
       Some numeric value falls outside the range of values
       accepted by the request. Unless a specific range is
       specified for an argument, the full range defined by the
       argument's type is accepted. Any argument defined as a
       set of alternatives can generate this error.</pre>  <pre>BadAlloc
       The server failed to allocate the requested resource or
       server memory.</pre> <h2>SEE ALSO</h2> <pre>XSetDeviceButtonMapping(3), XSetDeviceModifierMapping(__3_)</pre>

---

title: "xinput(1)"
name: "xinput"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xinput/"
description: "xinput – utility to configure and test X input devices"
---

<p>xinput – utility to configure and test X input devices</p>
 <h2>SYNOPSIS</h2>
<pre><code>xinput [COMMAND] [OPTIONS] [DEVICE]</code></pre><h2>DESCRIPTION</h2>
<p>xinput is a utility to list available input devices, query information about a device and change input device settings.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Test if the X Input extension is available and return the version number of the program and the version supported by the server. This option does not require a device name.</dd> 
<dt><b>list [--short || --long || --name-only || --id-only] [<i>device</i>]</b></dt> 
<dd>If no argument is given list all the input devices. If an argument is given, show all the features of <i>device</i>. If --long is provided, the output includes detailed information about the capabilities of each devices. Otherwise, or if --short is provided, only the device names and some minimal information is listed. If --name-only is provided, the output is limited to the device names. One device name is listed per line. Note that the order the devices are listed is undefined. If --id-only is provided, the output is limited to the device IDs. One device ID is listed per line. Note that the order the devices are listed is undefined.</dd> 
<dt><b>get-feedbacks <i>device</i></b></dt> 
<dd>Display the feedbacks of <i>device</i>.</dd> 
<dt><b>set-pointer <i>device</i></b></dt> 
<dd>Switch <i>device</i> in core pointer. This option does nothing on X servers 1.5 and later.</dd> 
<dt><b>set-mode <i>device</i> <i>ABSOLUTE|RELATIVE</i></b></dt> 
<dd>Change the mode of <i>device</i>.</dd> 
<dt><b>set-ptr-feedback <i>device</i> <i>threshold</i> <i>num</i> <i>denom</i></b></dt> 
<dd>Change the pointer acceleration (or feedback) parameters of <i>device</i>. The <a href="/docs/linux/man/1-xset/">xset</a>(1) man page has more details. For X.Org Server 1.7 and above, there are additional device properties pertaining to pointer acceleration. These do not replace, but complement the pointer feedback setting.</dd> 
<dt><b>set-integer-feedback <i>device</i> <i>index</i> <i>value</i></b></dt> 
<dd>Change the value of an integer feedback of <i>device</i>.</dd> 
<dt><b>set-button-map <i>device</i> <i>map_button_1</i> [<i>map_button_2</i> [<i>...</i>]]</b></dt> 
<dd>Change the button mapping of <i>device</i>. The buttons are specified in physical order (starting with button 1) and are mapped to the logical button provided. 0 disables a button. The default button mapping for a device is 1 2 3 4 5 6 etc.</dd> 
<dt><b>query-state <i>device</i></b></dt> 
<dd>Query the device state.</dd> 
<dt><b>list-props <i>device</i> [<i>device</i> [<i>...</i>]]</b></dt> 
<dd>Lists properties that can be set for the given device(s).</dd> 
<dt><b>set-int-prop <i>device</i> <i>property</i> <i>format</i> <i>value</i></b></dt> 
<dd>Sets an integer property for the device. Appropriate values for <i>format</i> are 8, 16, or 32, depending on the property. Deprecated, use <b>set-prop</b> instead.</dd> 
<dt><b>set-float-prop <i>device</i> <i>property</i> <i>value</i></b></dt> 
<dd>Sets a float property for the device. Deprecated, use <b>set-prop</b> instead.</dd> 
<dt><b>set-prop [--type=<i>atom|float|int</i>] [--format=<i>8|16|32</i>] <i>device</i> <i>property</i> <i>value</i> [...]</b></dt> 
<dd>Set the property to the given value(s). If not specified, the format and type of the property are left as-is. The arguments are interpreted according to the property type. See Section <i>CHANGING PROPERTIES</i>.</dd> 
<dt><b>watch-props <i>device</i></b></dt> 
<dd>Prints to standard out when property changes occur.</dd> 
<dt><b>delete-prop <i>device</i> <i>property</i></b></dt> 
<dd>Delete the property from the device.</dd> 
<dt><b>test [-proximity] <i>device</i></b></dt> 
<dd>Register all extended events from <i>device</i> and enter an endless loop displaying events received. If the -proximity is given, ProximityIn and ProximityOut are registered.</dd> 
<dt><b>test-xi2 [--root] [<i>device</i>]</b></dt> 
<dd>Register for a number of XI2 events and display them. If a device is given, only events on this device are displayed. If --root is given, events are selected on the root window only. Otherwise, a new client window is created (similar to xev).</dd> 
<dt><b>create-master <i>prefix</i> [sendCore] [enable]</b></dt> 
<dd>Create a new pair of master devices on an XI2-enabled server with the given <i>prefix</i>. The server will create one master pointer named &quot;<i>prefix</i> pointer&quot; and one master keyboard named &quot;<i>prefix</i> keyboard&quot;. If <i>sendCore</i> is 1, this pair of master devices is set to send core events (default). If <i>enable</i> is 1, this master device pair will be enabled immediately (default).</dd> 
<dt><b>remove-master <i>master</i> [Floating|AttachToMaster] [returnPointer] [returnKeyboard]</b></dt> 
<dd>Remove <i>master</i> and its paired master device. Attached slave devices are set floating if <i>Floating</i> is specified or the argument is omitted. If the second argument is <i>AttachToMaster</i>, <i>returnPointer</i> specifies the master pointer to attach all slave pointers to and <i>returnKeyboard</i> specifies the master keyboard to attach all slave keyboards to.</dd> 
<dt><b>reattach <i>slave</i> <i>master</i></b></dt> 
<dd>Reattach <i>slave</i> to <i>master</i>.</dd> 
<dt><b>float <i>slave</i></b></dt> 
<dd>Remove <i>slave</i> from its current master device.</dd> 
<dt><b>set-cp <i>window</i> <i>master</i></b></dt> 
<dd>Set the ClientPointer for the client owning <i>window</i> to <i>master</i>. <i>master</i> must specify a master pointer.</dd> 
<dt><b>map-to-output <i>device</i> <i>crtc</i></b></dt> 
<dd>Restricts the movements of the absolute <i>device</i> to the RandR <i>crtc</i>. The output name must match a currently connected output (see <i><a href="/docs/linux/man/1-xrandr/">xrandr</a>(1)</i>). If the NVIDIA binary driver is detected or RandR 1.2 or later is not available, a Xinerama output may be specified as &quot;HEAD-N&quot;, with N being the Xinerama screen number. This option has no effect on relative devices. If crtc is set to &quot;all&quot;, the default behavior is applied.</dd> 
<dt><b>enable <i>device</i></b></dt> 
<dd>Enable the <i>device</i>. This call is equivalent to <b>xinput --set-prop device <i>&quot;Device Enabled&quot;</i> 1</b></dd> 
<dt><b>disable <i>device</i></b></dt> 
<dd>Disable the <i>device</i>. This call is equivalent to <b>xinput --set-prop device <i>&quot;Device Enabled&quot;</i> 0</b></dd>
</dl>
<p><i>device</i> can be the device name as a string or the XID of the device.</p>
<p><i>slave</i> can be the device name as a string or the XID of a slave device.</p>
<p><i>master</i> can be the device name as a string or the XID of a master device.</p>
<p><i>property</i> can be the property as a string or the Atom value.</p> <h2>CHANGING PROPERTIES</h2>
<p>When xinput should modify an existing driver property value, it is sufficient to provide the device name and property name as string, followed by the new value(s) of the property. For example:</p>
<dl> 
 
<dd><b>xinput set-prop &quot;my device&quot; &quot;my prop&quot; 1 2 3</b><b></b>  </dd>
</dl> <h2>XWAYLAND</h2>
<p>Xwayland is an X server that uses a Wayland Compositor as backend. Xwayland acts as translation layer between the X protocol and the Wayland protocol but does not have direct access to the hardware. The X Input Extension devices created by Xwayland (&quot;xwayland-pointer&quot;, &quot;xwayland-keyboard&quot;, etc.) map to the Wayland protocol devices, not to physical devices.</p>
<p>These X Input Extension devices are only visible to other X clients connected to the same Xwayland process. Changing properties on Xwayland devices only affects the behavior of those clients. For example, disabling an Xwayland device with xinput does not disable the device in Wayland-native applications. Other changes may not have any effect at all.</p>
<p>In most instances, using xinput with an Xwayland device is indicative of a bug in a shell script and xinput will print a warning. Use the Wayland Compositor's native device configuration methods instead.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7), <a href="/docs/linux/man/1-xset/">xset</a>(1), <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1996,1997, Frederic Lepied.</p>
<p>Copyright 2007, Peter Hutterer.</p>
<p>Copyright 2008, Philip Langdale.</p>
<p>Copyright 2009-2011, Red Hat, Inc.</p>
 <h2>AUTHORS</h2>
<pre>Peter Hutterer &lt;peter.hutterer@who-t.net&gt;
Philip Langdale, &lt;philipl@alumni.utexas.net&gt;
Frederic Lepied, France &lt;Frederic.Lepied@sugix.frmug.org&gt;
Julien Cristau &lt;jcristau@debian.org&gt;
Thomas Jaeger &lt;ThJaeger@gmail.com&gt;
and more.</pre>

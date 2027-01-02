---
title: "sway-ipc(7)"
name: "sway-ipc"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sway-ipc/"
description: "sway-ipc – IPC protocol for sway"
---

<p>sway-ipc – IPC protocol for sway</p> <h2>DESCRIPTION</h2>
<p>This details the interprocess communication (IPC) protocol for <b>sway</b>(1). This IPC protocol can be used to control or obtain information from a sway process.</p>
<p>The IPC protocol uses a UNIX socket as the method of communication. The path to the socket is stored in the environment variable <i>SWAYSOCK</i> and, for backwards compatibility with i3, <i>I3SOCK</i>. You can also retrieve the socket path by calling <i>sway --get-socketpath</i>.</p> <h2>MESSAGE AND REPLY FORMAT</h2>
<p>The format for messages and replies is:</p>
<p>&lt;magic-string&gt; &lt;payload-length&gt; &lt;payload-type&gt; &lt;payload&gt;</p><p>Where
<br/>
&lt;magic-string&gt; is <i>i3-ipc</i>, for compatibility with i3
<br/>
&lt;payload-length&gt; is a 32-bit integer in native byte order
<br/>
&lt;payload-type&gt; is a 32-bit integer in native byte order</p><p>For example, sending the <i>exit</i> command would look like the following hexdump:</p> <pre>00000000 | 69 33 2d 69 70 63 04 00 00 00 00 00 00 00 65 78 |i3-ipc........ex|
00000010 | 69 74                                           |it              |</pre> <p>The payload for replies will be a valid serialized JSON data structure.</p> <h2>MESSAGES AND REPLIES</h2>
<p>The following message types and their corresponding reply types are currently supported. <b>For all replies, any properties not listed are subject to removal.</b></p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>TYPE NUMBER</b></td> <td style="text-align: center;"><b>MESSAGE NAME</b></td> <td style="text-align: center;"><b>PURPOSE</b></td> </tr> <tr> <td style="text-align: center;">0</td> <td style="text-align: center;">RUN_COMMAND</td> <td>Runs the payload as sway commands</td> </tr> <tr> <td style="text-align: center;">1</td> <td style="text-align: center;">GET_WORKSPACES</td> <td>Get the list of current workspaces</td> </tr> <tr> <td style="text-align: center;">2</td> <td style="text-align: center;">SUBSCRIBE</td> <td>Subscribe the IPC connection to the events listed in the payload</td> </tr> <tr> <td style="text-align: center;">3</td> <td style="text-align: center;">GET_OUTPUTS</td> <td>Get the list of current outputs</td> </tr> <tr> <td style="text-align: center;">4</td> <td style="text-align: center;">GET_TREE</td> <td>Get the node layout tree</td> </tr> <tr> <td style="text-align: center;">5</td> <td style="text-align: center;">GET_MARKS</td> <td>Get the names of all the marks currently set</td> </tr> <tr> <td style="text-align: center;">6</td> <td style="text-align: center;">GET_BAR_CONFIG</td> <td>Get the specified bar config or a list of bar config names</td> </tr> <tr> <td style="text-align: center;">7</td> <td style="text-align: center;">GET_VERSION</td> <td>Get the version of sway that owns the IPC socket</td> </tr> <tr> <td style="text-align: center;">8</td> <td style="text-align: center;">GET_BINDING_MODES</td> <td>Get the list of binding mode names</td> </tr> <tr> <td style="text-align: center;">9</td> <td style="text-align: center;">GET_CONFIG</td> <td>Returns the config that was last loaded</td> </tr> <tr> <td style="text-align: center;">10</td> <td style="text-align: center;">SEND_TICK</td> <td>Sends a tick event with the specified payload</td> </tr> <tr> <td style="text-align: center;">11</td> <td style="text-align: center;">SYNC</td> <td>Replies failure object for i3 compatibility</td> </tr> <tr> <td style="text-align: center;">12</td> <td style="text-align: center;">GET_BINDING_STATE</td> <td>Request the current binding state, e.g. the currently active binding mode name.</td> </tr> <tr> <td style="text-align: center;">100</td> <td style="text-align: center;">GET_INPUTS</td> <td>Get the list of input devices</td> </tr> <tr> <td style="text-align: center;">101</td> <td style="text-align: center;">GET_SEATS</td> <td>Get the list of seats</td> </tr>
</table>
 <h3>0. RUN_COMMAND</h3>
<p><b>MESSAGE</b> <br/> Parses and runs the payload as sway commands</p>
<p><b>REPLY</b> <br/> An array of objects corresponding to each command that was parsed. Each object has the property <i>success</i>, which is a boolean indicating whether the command was successful. The object may also contain the properties <i>error</i> and <i>parse_error</i>. The <i>error</i> property is a human readable error message while <i>parse_error</i> is a boolean indicating whether the reason the command failed was because the command was unknown or not able to be parsed.</p>
<p><b>Example Reply:</b></p> <pre>[
	{
		&quot;success&quot;: true
	},
	{
		&quot;success&quot;: false,
		&quot;parse_error&quot;: true,
		&quot;error&quot;: &quot;Invalid/unknown command&quot;
	}
]</pre> <h3>1. GET_WORKSPACES</h3>
<p><b>MESSAGE</b> <br/> Retrieves the list of workspaces.</p>
<p><b>REPLY</b> <br/> The reply is an array of objects corresponding to each workspace. Each object has the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">num</td> <td style="text-align: center;">integer</td> <td>The workspace number or -1 for workspaces that do not start with a number</td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>The name of the workspace</td> </tr> <tr> <td style="text-align: center;">visible</td> <td style="text-align: center;">boolean</td> <td>Whether the workspace is currently visible on any output</td> </tr> <tr> <td style="text-align: center;">focused</td> <td style="text-align: center;">boolean</td> <td>Whether the workspace is currently focused by the default seat (<i>seat0</i>)</td> </tr> <tr> <td style="text-align: center;">urgent</td> <td style="text-align: center;">boolean</td> <td>Whether a window on the workspace has the urgent flag set</td> </tr> <tr> <td style="text-align: center;">rect</td> <td style="text-align: center;">object</td> <td>The bounds of the workspace. It consists of <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i></td> </tr> <tr> <td style="text-align: center;">output</td> <td style="text-align: center;">string</td> <td>The name of the output that the workspace is on</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>[
	{
		&quot;num&quot;: 1,
		&quot;name&quot;: &quot;1&quot;,
		&quot;visible&quot;: true,
		&quot;focused&quot;: true,
		&quot;rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 23,
			&quot;width&quot;: 1920,
			&quot;height&quot;: 1057
		},
		&quot;output&quot;: &quot;eDP-1&quot;
	},
]</pre> <h3>2. SUBSCRIBE</h3>
<p><b>MESSAGE</b> <br/> Subscribe this IPC connection to the event types specified in the message payload. The payload should be a valid JSON array of events. See the <i>EVENTS</i> section for the list of supported events.</p>
<p><b>REPLY</b> <br/> A single object that contains the property <i>success</i>, which is a boolean value indicating whether the subscription was successful or not.</p>
<p><b>Example Reply:</b></p> <pre>{
	&quot;success&quot;: true
}</pre> <h3>3. GET_OUTPUTS</h3>
<p><b>MESSAGE</b> <br/> Retrieve the list of outputs</p>
<p><b>REPLY</b> <br/> An array of objects corresponding to each output. Each object has the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>The name of the output. On DRM, this is the connector</td> </tr> <tr> <td style="text-align: center;">make</td> <td style="text-align: center;">string</td> <td>The make of the output</td> </tr> <tr> <td style="text-align: center;">model</td> <td style="text-align: center;">string</td> <td>The model of the output</td> </tr> <tr> <td style="text-align: center;">serial</td> <td style="text-align: center;">string</td> <td>The output's serial number as a hexadecimal string</td> </tr> <tr> <td style="text-align: center;">active</td> <td style="text-align: center;">boolean</td> <td>Whether this output is active/enabled</td> </tr> <tr> <td style="text-align: center;">dpms</td> <td style="text-align: center;">boolean</td> <td>(Deprecated, use <i>power</i> instead) Whether this output is on/off (via DPMS)</td> </tr> <tr> <td style="text-align: center;">power</td> <td style="text-align: center;">boolean</td> <td>Whether this output is on/off</td> </tr> <tr> <td style="text-align: center;">primary</td> <td style="text-align: center;">boolean</td> <td>For i3 compatibility, this will be false. It does not make sense in Wayland</td> </tr> <tr> <td style="text-align: center;">scale</td> <td style="text-align: center;">float</td> <td>The scale currently in use on the output or <i>-1</i> for disabled outputs</td> </tr> <tr> <td style="text-align: center;">subpixel_hinting</td> <td style="text-align: center;">string</td> <td>The subpixel hinting current in use on the output. This can be <i>rgb</i>, <i>bgr</i>, <i>vrgb</i>, <i>vbgr</i>, or <i>none</i></td> </tr> <tr> <td style="text-align: center;">transform</td> <td style="text-align: center;">string</td> <td>The transform currently in use for the output. This can be <i>normal</i>, <i>90</i>, <i>180</i>, <i>270</i>, <i>flipped-90</i>, <i>flipped-180</i>, or <i>flipped-270</i></td> </tr> <tr> <td style="text-align: center;">current_workspace</td> <td style="text-align: center;">string</td> <td>The workspace currently visible on the output or <i>null</i> for disabled outputs</td> </tr> <tr> <td style="text-align: center;">modes</td> <td style="text-align: center;">array</td> <td>An array of supported mode objects. Each object contains <i>width</i>, <i>height</i>, and <i>refresh</i></td> </tr> <tr> <td style="text-align: center;">current_mode</td> <td style="text-align: center;">object</td> <td>An object representing the current mode containing <i>width</i>, <i>height</i>, and <i>refresh</i></td> </tr> <tr> <td style="text-align: center;">rect</td> <td style="text-align: center;">object</td> <td>The bounds for the output consisting of <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i></td> </tr> <tr> <td style="text-align: center;">hdr</td> <td style="text-align: center;">boolean</td> <td>Whether HDR is enabled</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>[
	{
		&quot;name&quot;: &quot;HDMI-A-2&quot;,
		&quot;make&quot;: &quot;Unknown&quot;,
		&quot;model&quot;: &quot;NS-19E310A13&quot;,
		&quot;serial&quot;: &quot;0x00000001&quot;,
		&quot;active&quot;: true,
		&quot;primary&quot;: false,
		&quot;scale&quot;: 1.0,
		&quot;subpixel_hinting&quot;: &quot;rgb&quot;,
		&quot;transform&quot;: &quot;normal&quot;,
		&quot;current_workspace&quot;: &quot;1&quot;,
		&quot;modes&quot;: [
			{
				&quot;width&quot;: 640,
				&quot;height&quot;: 480,
				&quot;refresh&quot;: 59940
			},
			{
				&quot;width&quot;: 800,
				&quot;height&quot;: 600,
				&quot;refresh&quot;: 60317
			},
			{
				&quot;width&quot;: 1024,
				&quot;height&quot;: 768,
				&quot;refresh&quot;: 60004
			},
			{
				&quot;width&quot;: 1920,
				&quot;height&quot;: 1080,
				&quot;refresh&quot;: 60000
			}
		],
		&quot;current_mode&quot;: {
			&quot;width&quot;: 1920,
			&quot;height&quot;: 1080,
			&quot;refresh&quot;: 60000
		}
	}
]</pre> <h3>4. GET_TREE</h3>
<p><b>MESSAGE</b> <br/> Retrieve a JSON representation of the tree</p>
<p><b>REPLY</b> <br/> An array of objects that represent the current tree. Each object represents one node and will have the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">id</td> <td style="text-align: center;">integer</td> <td>The internal unique ID for this node</td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>The name of the node such as the output name or window title. For the scratchpad, this will be <i>__i3_scratch</i> for compatibility with i3.</td> </tr> <tr> <td style="text-align: center;">type</td> <td style="text-align: center;">string</td> <td>The node type. It can be <i>root</i>, <i>output</i>, <i>workspace</i>, <i>con</i>, or <i>floating_con</i></td> </tr> <tr> <td style="text-align: center;">border</td> <td style="text-align: center;">string</td> <td>The border style for the node. It can be <i>normal</i>, <i>none</i>, <i>pixel</i>, or <i>csd</i></td> </tr> <tr> <td style="text-align: center;">current_border_width</td> <td style="text-align: center;">integer</td> <td>Number of pixels used for the border width</td> </tr> <tr> <td style="text-align: center;">layout</td> <td style="text-align: center;">string</td> <td>The node's layout. It can either be <i>splith</i>, <i>splitv</i>, <i>stacked</i>, <i>tabbed</i>, or <i>output</i></td> </tr> <tr> <td style="text-align: center;">orientation</td> <td style="text-align: center;">string</td> <td>The node's orientation. It can be <i>vertical</i>, <i>horizontal</i>, or <i>none</i></td> </tr> <tr> <td style="text-align: center;">percent</td> <td style="text-align: center;">float</td> <td>The percentage of the node's parent that it takes up or <i>null</i> for the root and other special nodes such as the scratchpad</td> </tr> <tr> <td style="text-align: center;">rect</td> <td style="text-align: center;">object</td> <td>The absolute geometry of the node. The window decorations are excluded from this, but borders are included.</td> </tr> <tr> <td style="text-align: center;">window_rect</td> <td style="text-align: center;">object</td> <td>The geometry of the content inside the node. These coordinates are relative to the node itself. Window decorations and borders are outside the <i>window_rect</i></td> </tr> <tr> <td style="text-align: center;">deco_rect</td> <td style="text-align: center;">object</td> <td>The geometry of the decorations for the node relative to the parent node</td> </tr> <tr> <td style="text-align: center;">geometry</td> <td style="text-align: center;">object</td> <td>The natural geometry of the contents if it were to size itself</td> </tr> <tr> <td style="text-align: center;">urgent</td> <td style="text-align: center;">boolean</td> <td>Whether the node or any of its descendants has the urgent hint set. Note: This may not exist when compiled without <i>xwayland</i> support</td> </tr> <tr> <td style="text-align: center;">sticky</td> <td style="text-align: center;">boolean</td> <td>Whether the node is sticky (shows on all workspaces)</td> </tr> <tr> <td style="text-align: center;">marks</td> <td style="text-align: center;">array</td> <td>List of marks assigned to the node</td> </tr> <tr> <td style="text-align: center;">focused</td> <td style="text-align: center;">boolean</td> <td>Whether the node is currently focused by the default seat (<i>seat0</i>)</td> </tr> <tr> <td style="text-align: center;">focus</td> <td style="text-align: center;">array</td> <td>Array of child node IDs in the current focus order</td> </tr> <tr> <td style="text-align: center;">nodes</td> <td style="text-align: center;">array</td> <td>The tiling children nodes for the node</td> </tr> <tr> <td style="text-align: center;">floating_nodes</td> <td style="text-align: center;">array</td> <td>The floating children nodes for the node</td> </tr> <tr> <td style="text-align: center;">representation</td> <td style="text-align: center;">string</td> <td>(Only workspaces) A string representation of the layout of the workspace that can be used as an aid in submitting reproduction steps for bug reports</td> </tr> <tr> <td style="text-align: center;">fullscreen_mode</td> <td style="text-align: center;">integer</td> <td>(Only containers and windows) The fullscreen mode of the node. 0 means none, 1 means full workspace, and 2 means global fullscreen</td> </tr> <tr> <td style="text-align: center;">floating</td> <td style="text-align: center;">string</td> <td>Floating state of container. Can be either &quot;auto_off&quot; or &quot;user_on&quot;</td> </tr> <tr> <td style="text-align: center;">scratchpad_state</td> <td style="text-align: center;">string</td> <td>Whether the window is in the scratchpad. Can be either &quot;none&quot; or &quot;fresh&quot;</td> </tr> <tr> <td style="text-align: center;">app_id</td> <td style="text-align: center;">string</td> <td>(Only windows) For an xdg-shell window, the name of the application, if set. Otherwise, <i>null</i></td> </tr> <tr> <td style="text-align: center;">pid</td> <td style="text-align: center;">integer</td> <td>(Only windows) The PID of the application that owns the window</td> </tr> <tr> <td style="text-align: center;">foreign_toplevel_identifier</td> <td style="text-align: center;">string</td> <td>(Only windows) The ext-foreign-toplevel-list-v1 toplevel identifier of this node.</td> </tr> <tr> <td style="text-align: center;">visible</td> <td style="text-align: center;">boolean</td> <td>(Only windows) Whether the node is visible</td> </tr> <tr> <td style="text-align: center;">shell</td> <td style="text-align: center;">string</td> <td>(Only windows) The shell of the window, such as <i>xdg_shell</i> or <i>xwayland</i></td> </tr> <tr> <td style="text-align: center;">inhibit_idle</td> <td style="text-align: center;">boolean</td> <td>(Only windows) Whether the window is inhibiting the idle state</td> </tr> <tr> <td style="text-align: center;">idle_inhibitors</td> <td style="text-align: center;">object</td> <td>(Only windows) An object containing the state of the <i>application</i> and <i>user</i> idle inhibitors. <i>application</i> can be <i>enabled</i> or <i>none</i>. <i>user</i> can be <i>focus</i>, <i>fullscreen</i>, <i>open</i>, <i>visible</i> or <i>none</i>.</td> </tr> <tr> <td style="text-align: center;">sandbox_engine</td> <td style="text-align: center;">string</td> <td>(Only windows) The associated sandbox engine (or <i>null</i>)</td> </tr> <tr> <td style="text-align: center;">sandbox_app_id</td> <td style="text-align: center;">string</td> <td>(Only windows) The app ID provided by the associated sandbox engine (or <i>null</i>)</td> </tr> <tr> <td style="text-align: center;">sandbox_instance_id</td> <td style="text-align: center;">string</td> <td>(Only windows) The instance ID provided by the associated sandbox engine (or <i>null</i>)</td> </tr> <tr> <td style="text-align: center;">tag</td> <td style="text-align: center;">string</td> <td>(Only windows) For an xdg-shell window, tag of the toplevel, if set. Otherwise, <i>null</i></td> </tr> <tr> <td style="text-align: center;">window</td> <td style="text-align: center;">integer</td> <td>(Only xwayland windows) The X11 window ID for the xwayland window</td> </tr> <tr> <td style="text-align: center;">window_properties</td> <td style="text-align: center;">object</td> <td>(Only xwayland windows) An object containing the <i>title</i>, <i>class</i>, <i>instance</i>, <i>window_role</i>, <i>window_type</i>, and <i>transient_for</i> for the window</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>{
	&quot;id&quot;: 1,
	&quot;name&quot;: &quot;root&quot;,
	&quot;rect&quot;: {
		&quot;x&quot;: 0,
		&quot;y&quot;: 0,
		&quot;width&quot;: 1920,
		&quot;height&quot;: 1080
	},
	&quot;focused&quot;: false,
	&quot;focus&quot;: [
		3
	],
	&quot;border&quot;: &quot;none&quot;,
	&quot;current_border_width&quot;: 0,
	&quot;layout&quot;: &quot;splith&quot;,
	&quot;orientation&quot;: &quot;horizontal&quot;,
	&quot;percent&quot;: null,
	&quot;window_rect&quot;: {
		&quot;x&quot;: 0,
		&quot;y&quot;: 0,
		&quot;width&quot;: 0,
		&quot;height&quot;: 0
	},
	&quot;deco_rect&quot;: {
		&quot;x&quot;: 0,
		&quot;y&quot;: 0,
		&quot;width&quot;: 0,
		&quot;height&quot;: 0
	},
	&quot;geometry&quot;: {
		&quot;x&quot;: 0,
		&quot;y&quot;: 0,
		&quot;width&quot;: 0,
		&quot;height&quot;: 0
	},
	&quot;window&quot;: null,
	&quot;urgent&quot;: false,
	&quot;floating_nodes&quot;: [
	],
	&quot;sticky&quot;: false,
	&quot;type&quot;: &quot;root&quot;,
	&quot;nodes&quot;: [
		{
			&quot;id&quot;: 2147483647,
			&quot;name&quot;: &quot;__i3&quot;,
			&quot;rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 1920,
				&quot;height&quot;: 1080
			},
			&quot;focused&quot;: false,
			&quot;focus&quot;: [
				2147483646
			],
			&quot;border&quot;: &quot;none&quot;,
			&quot;current_border_width&quot;: 0,
			&quot;layout&quot;: &quot;output&quot;,
			&quot;orientation&quot;: &quot;horizontal&quot;,
			&quot;percent&quot;: null,
			&quot;window_rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;deco_rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;geometry&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;window&quot;: null,
			&quot;urgent&quot;: false,
			&quot;floating_nodes&quot;: [
			],
			&quot;sticky&quot;: false,
			&quot;type&quot;: &quot;output&quot;,
			&quot;nodes&quot;: [
				{
					&quot;id&quot;: 2147483646,
					&quot;name&quot;: &quot;__i3_scratch&quot;,
					&quot;rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 1920,
						&quot;height&quot;: 1080
					},
					&quot;focused&quot;: false,
					&quot;focus&quot;: [
					],
					&quot;border&quot;: &quot;none&quot;,
					&quot;current_border_width&quot;: 0,
					&quot;layout&quot;: &quot;splith&quot;,
					&quot;orientation&quot;: &quot;horizontal&quot;,
					&quot;percent&quot;: null,
					&quot;window_rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;deco_rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;geometry&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;window&quot;: null,
					&quot;urgent&quot;: false,
					&quot;floating_nodes&quot;: [
					],
					&quot;sticky&quot;: false,
					&quot;type&quot;: &quot;workspace&quot;
				}
			]
		},
		{
			&quot;id&quot;: 3,
			&quot;name&quot;: &quot;eDP-1&quot;,
			&quot;rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 1920,
				&quot;height&quot;: 1080
			},
			&quot;focused&quot;: false,
			&quot;focus&quot;: [
				4
			],
			&quot;border&quot;: &quot;none&quot;,
			&quot;current_border_width&quot;: 0,
			&quot;layout&quot;: &quot;output&quot;,
			&quot;orientation&quot;: &quot;none&quot;,
			&quot;percent&quot;: 1.0,
			&quot;window_rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;deco_rect&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;geometry&quot;: {
				&quot;x&quot;: 0,
				&quot;y&quot;: 0,
				&quot;width&quot;: 0,
				&quot;height&quot;: 0
			},
			&quot;window&quot;: null,
			&quot;urgent&quot;: false,
			&quot;floating_nodes&quot;: [
			],
			&quot;sticky&quot;: false,
			&quot;type&quot;: &quot;output&quot;,
			&quot;active&quot;: true,
			&quot;primary&quot;: false,
			&quot;make&quot;: &quot;Unknown&quot;,
			&quot;model&quot;: &quot;0x38ED&quot;,
			&quot;serial&quot;: &quot;0x00000000&quot;,
			&quot;scale&quot;: 1.0,
			&quot;transform&quot;: &quot;normal&quot;,
			&quot;current_workspace&quot;: &quot;1&quot;,
			&quot;modes&quot;: [
				{
					&quot;width&quot;: 1920,
					&quot;height&quot;: 1080,
					&quot;refresh&quot;: 60052
				}
			],
			&quot;current_mode&quot;: {
				&quot;width&quot;: 1920,
				&quot;height&quot;: 1080,
				&quot;refresh&quot;: 60052
			},
			&quot;nodes&quot;: [
				{
					&quot;id&quot;: 4,
					&quot;name&quot;: &quot;1&quot;,
					&quot;rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 23,
						&quot;width&quot;: 1920,
						&quot;height&quot;: 1057
					},
					&quot;focused&quot;: false,
					&quot;focus&quot;: [
						6,
						5
					],
					&quot;border&quot;: &quot;none&quot;,
					&quot;current_border_width&quot;: 0,
					&quot;layout&quot;: &quot;splith&quot;,
					&quot;orientation&quot;: &quot;horizontal&quot;,
					&quot;percent&quot;: null,
					&quot;window_rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;deco_rect&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;geometry&quot;: {
						&quot;x&quot;: 0,
						&quot;y&quot;: 0,
						&quot;width&quot;: 0,
						&quot;height&quot;: 0
					},
					&quot;window&quot;: null,
					&quot;urgent&quot;: false,
					&quot;floating_nodes&quot;: [
					],
					&quot;sticky&quot;: false,
					&quot;num&quot;: 1,
					&quot;output&quot;: &quot;eDP-1&quot;,
					&quot;type&quot;: &quot;workspace&quot;,
					&quot;representation&quot;: &quot;H[URxvt termite]&quot;,
					&quot;nodes&quot;: [
						{
							&quot;id&quot;: 5,
							&quot;name&quot;: &quot;urxvt&quot;,
							&quot;rect&quot;: {
								&quot;x&quot;: 0,
								&quot;y&quot;: 23,
								&quot;width&quot;: 960,
								&quot;height&quot;: 1057
							},
							&quot;focused&quot;: false,
							&quot;focus&quot;: [
							],
							&quot;border&quot;: &quot;normal&quot;,
							&quot;current_border_width&quot;: 2,
							&quot;layout&quot;: &quot;none&quot;,
							&quot;orientation&quot;: &quot;none&quot;,
							&quot;percent&quot;: 0.5,
							&quot;window_rect&quot;: {
								&quot;x&quot;: 2,
								&quot;y&quot;: 0,
								&quot;width&quot;: 956,
								&quot;height&quot;: 1030
							},
							&quot;deco_rect&quot;: {
								&quot;x&quot;: 0,
								&quot;y&quot;: 0,
								&quot;width&quot;: 960,
								&quot;height&quot;: 25
							},
							&quot;geometry&quot;: {
								&quot;x&quot;: 0,
								&quot;y&quot;: 0,
								&quot;width&quot;: 1124,
								&quot;height&quot;: 422
							},
							&quot;window&quot;: 4194313,
							&quot;urgent&quot;: false,
							&quot;floating_nodes&quot;: [
							],
							&quot;sticky&quot;: false,
							&quot;type&quot;: &quot;con&quot;,
							&quot;fullscreen_mode&quot;: 0,
							&quot;pid&quot;: 23959,
							&quot;app_id&quot;: null,
							&quot;visible&quot;: true,
							&quot;shell&quot;: &quot;xwayland&quot;,
							&quot;inhibit_idle&quot;: true,
							&quot;idle_inhibitors&quot;: {
								&quot;application&quot;: &quot;none&quot;,
								&quot;user&quot;: &quot;visible&quot;,
							},
							&quot;window_properties&quot;: {
								&quot;class&quot;: &quot;URxvt&quot;,
								&quot;instance&quot;: &quot;urxvt&quot;,
								&quot;title&quot;: &quot;urxvt&quot;,
								&quot;transient_for&quot;: null
							},
							&quot;nodes&quot;: [
							]
						},
						{
							&quot;id&quot;: 6,
							&quot;name&quot;: &quot;&quot;,
							&quot;rect&quot;: {
								&quot;x&quot;: 960,
								&quot;y&quot;: 23,
								&quot;width&quot;: 960,
								&quot;height&quot;: 1057
							},
							&quot;focused&quot;: true,
							&quot;focus&quot;: [
							],
							&quot;border&quot;: &quot;normal&quot;,
							&quot;current_border_width&quot;: 2,
							&quot;layout&quot;: &quot;none&quot;,
							&quot;orientation&quot;: &quot;none&quot;,
							&quot;percent&quot;: 0.5,
							&quot;window_rect&quot;: {
								&quot;x&quot;: 2,
								&quot;y&quot;: 0,
								&quot;width&quot;: 956,
								&quot;height&quot;: 1030
							},
							&quot;deco_rect&quot;: {
								&quot;x&quot;: 0,
								&quot;y&quot;: 0,
								&quot;width&quot;: 960,
								&quot;height&quot;: 25
							},
							&quot;geometry&quot;: {
								&quot;x&quot;: 0,
								&quot;y&quot;: 0,
								&quot;width&quot;: 817,
								&quot;height&quot;: 458
							},
							&quot;window&quot;: null,
							&quot;urgent&quot;: false,
							&quot;floating_nodes&quot;: [
							],
							&quot;sticky&quot;: false,
							&quot;type&quot;: &quot;con&quot;,
							&quot;fullscreen_mode&quot;: 0,
							&quot;pid&quot;: 25370,
							&quot;app_id&quot;: &quot;termite&quot;,
							&quot;visible&quot;: true,
							&quot;shell&quot;: &quot;xdg_shell&quot;,
							&quot;inhibit_idle&quot;: false,
							&quot;idle_inhibitors&quot;: {
								&quot;application&quot;: &quot;none&quot;,
								&quot;user&quot;: &quot;fullscreen&quot;,
							},
							&quot;nodes&quot;: [
							]
						}
					]
				}
			]
		}
	]
}</pre> <h3>5. GET_MARKS</h3>
<p><b>MESSAGE</b> <br/> Retrieve the currently set marks</p>
<p><b>REPLY</b> <br/> An array of marks currently set. Since each mark can only be set for one container, this is a set so each value is unique and the order is undefined.</p>
<p><b>Example Reply:</b></p> <pre>[
	&quot;one&quot;,
	&quot;test&quot;
]</pre> <h3>6. GET_BAR_CONFIG (WITHOUT A PAYLOAD)</h3>
<p><b>MESSAGE</b> <br/> When sending without a payload, this retrieves the list of configured bar IDs</p>
<p><b>REPLY</b> <br/> An array of bar IDs, which are strings</p>
<p><b>Example Reply:</b></p> <pre>[
	&quot;bar-0&quot;,
	&quot;bar-1&quot;
]</pre> <h3>6. GET_BAR_CONFIG (WITH A PAYLOAD)</h3>
<p><b>MESSAGE</b> <br/> When sent with a bar ID as the payload, this retrieves the config associated with the bar ID specified in the payload. This is used by swaybar, but could also be used for third-party bars</p>
<p><b>REPLY</b> <br/> An object that represents the configuration for the bar with the bar ID sent as the payload. The following properties exist, with more information about their values in <b>sway-bar</b>(5):</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">id</td> <td style="text-align: center;">string</td> <td>The bar ID</td> </tr> <tr> <td style="text-align: center;">mode</td> <td style="text-align: center;">string</td> <td>The mode for the bar. It can be <i>dock</i>, <i>hide</i>, or <i>invisible</i></td> </tr> <tr> <td style="text-align: center;">position</td> <td style="text-align: center;">string</td> <td>The bar's position. It can currently either be <i>bottom</i> or <i>top</i></td> </tr> <tr> <td style="text-align: center;">status_command</td> <td style="text-align: center;">string</td> <td>The command which should be run to generate the status line</td> </tr> <tr> <td style="text-align: center;">font</td> <td style="text-align: center;">string</td> <td>The font to use for the text on the bar</td> </tr> <tr> <td style="text-align: center;">workspace_buttons</td> <td style="text-align: center;">boolean</td> <td>Whether to display the workspace buttons on the bar</td> </tr> <tr> <td style="text-align: center;">workspace_min_width</td> <td style="text-align: center;">integer</td> <td>Minimum width in px for the workspace buttons on the bar</td> </tr> <tr> <td style="text-align: center;">binding_mode_indicator</td> <td style="text-align: center;">boolean</td> <td>Whether to display the current binding mode on the bar</td> </tr> <tr> <td style="text-align: center;">verbose</td> <td style="text-align: center;">boolean</td> <td>For i3 compatibility, this will be the boolean value <i>false</i>.</td> </tr> <tr> <td style="text-align: center;">colors</td> <td style="text-align: center;">object</td> <td>An object containing the <i>#RRGGBBAA</i> colors to use for the bar. See below for more information</td> </tr> <tr> <td style="text-align: center;">gaps</td> <td style="text-align: center;">object</td> <td>An object representing the gaps for the bar consisting of <i>top</i>, <i>right</i>, <i>bottom</i>, and <i>left</i>.</td> </tr> <tr> <td style="text-align: center;">bar_height</td> <td style="text-align: center;">integer</td> <td>The absolute height to use for the bar or <i>0</i> to automatically size based on the font</td> </tr> <tr> <td style="text-align: center;">status_padding</td> <td style="text-align: center;">integer</td> <td>The vertical padding to use for the status line</td> </tr> <tr> <td style="text-align: center;">status_edge_padding</td> <td style="text-align: center;">integer</td> <td>The horizontal padding to use for the status line when at the end of an output</td> </tr>
</table>

<p>The colors object contains the following properties, which are all strings containing the <i>#RRGGBBAA</i> representation of the color:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">background</td> <td>The color to use for the bar background on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">statusline</td> <td>The color to use for the status line text on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">separator</td> <td>The color to use for the separator text on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">focused_background</td> <td>The color to use for the background of the bar on the focused output</td> </tr> <tr> <td style="text-align: center;">focused_statusline</td> <td>The color to use for the status line text on the focused output</td> </tr> <tr> <td style="text-align: center;">focused_separator</td> <td>The color to use for the separator text on the focused output</td> </tr> <tr> <td style="text-align: center;">focused_workspace_text</td> <td>The color to use for the text of the focused workspace button</td> </tr> <tr> <td style="text-align: center;">focused_workspace_bg</td> <td>The color to use for the background of the focused workspace button</td> </tr> <tr> <td style="text-align: center;">focused_workspace_border</td> <td>The color to use for the border of the focused workspace button</td> </tr> <tr> <td style="text-align: center;">active_workspace_text</td> <td>The color to use for the text of the workspace buttons for the visible workspaces on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">active_workspace_bg</td> <td>The color to use for the background of the workspace buttons for the visible workspaces on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">active_workspace_border</td> <td>The color to use for the border of the workspace buttons for the visible workspaces on unfocused outputs</td> </tr> <tr> <td style="text-align: center;">inactive_workspace_text</td> <td>The color to use for the text of the workspace buttons for workspaces that are not visible</td> </tr> <tr> <td style="text-align: center;">inactive_workspace_bg</td> <td>The color to use for the background of the workspace buttons for workspaces that are not visible</td> </tr> <tr> <td style="text-align: center;">inactive_workspace_border</td> <td>The color to use for the border of the workspace buttons for workspaces that are not visible</td> </tr> <tr> <td style="text-align: center;">urgent_workspace_text</td> <td>The color to use for the text of the workspace buttons for workspaces that contain an urgent window</td> </tr> <tr> <td style="text-align: center;">urgent_workspace_bg</td> <td>The color to use for the background of the workspace buttons for workspaces that contain an urgent window</td> </tr> <tr> <td style="text-align: center;">urgent_workspace_border</td> <td>The color to use for the border of the workspace buttons for workspaces that contain an urgent window</td> </tr> <tr> <td style="text-align: center;">binding_mode_text</td> <td>The color to use for the text of the binding mode indicator</td> </tr> <tr> <td style="text-align: center;">binding_mode_bg</td> <td>The color to use for the background of the binding mode indicator</td> </tr> <tr> <td style="text-align: center;">binding_mode_border</td> <td>The color to use for the border of the binding mode indicator</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>{
	&quot;id&quot;: &quot;bar-0&quot;,
	&quot;mode&quot;: &quot;dock&quot;,
	&quot;position&quot;: &quot;top&quot;,
	&quot;status_command&quot;: &quot;while date +'%Y-%m-%d %l:%M:%S %p'; do sleep 1; done&quot;,
	&quot;font&quot;: &quot;monospace 10&quot;,
	&quot;gaps&quot;: {
		&quot;top&quot;: 0,
		&quot;right&quot;: 0,
		&quot;bottom&quot;: 0,
		&quot;left&quot;: 0
	},
	&quot;bar_height&quot;: 0,
	&quot;status_padding&quot;: 1,
	&quot;status_edge_padding&quot;: 3,
	&quot;workspace_buttons&quot;: true,
	&quot;workspace_min_width&quot;: 0,
	&quot;binding_mode_indicator&quot;: true,
	&quot;verbose&quot;: false,
	&quot;pango_markup&quot;: false,
	&quot;colors&quot;: {
		&quot;background&quot;: &quot;#323232ff&quot;,
		&quot;statusline&quot;: &quot;#ffffffff&quot;,
		&quot;separator&quot;: &quot;#666666ff&quot;,
		&quot;focused_background&quot;: &quot;#323232ff&quot;,
		&quot;focused_statusline&quot;: &quot;#ffffffff&quot;,
		&quot;focused_separator&quot;: &quot;#666666ff&quot;,
		&quot;focused_workspace_border&quot;: &quot;#4c7899ff&quot;,
		&quot;focused_workspace_bg&quot;: &quot;#285577ff&quot;,
		&quot;focused_workspace_text&quot;: &quot;#ffffffff&quot;,
		&quot;inactive_workspace_border&quot;: &quot;#32323200&quot;,
		&quot;inactive_workspace_bg&quot;: &quot;#32323200&quot;,
		&quot;inactive_workspace_text&quot;: &quot;#5c5c5cff&quot;,
		&quot;active_workspace_border&quot;: &quot;#333333ff&quot;,
		&quot;active_workspace_bg&quot;: &quot;#5f676aff&quot;,
		&quot;active_workspace_text&quot;: &quot;#ffffffff&quot;,
		&quot;urgent_workspace_border&quot;: &quot;#2f343aff&quot;,
		&quot;urgent_workspace_bg&quot;: &quot;#900000ff&quot;,
		&quot;urgent_workspace_text&quot;: &quot;#ffffffff&quot;,
		&quot;binding_mode_border&quot;: &quot;#2f343aff&quot;,
		&quot;binding_mode_bg&quot;: &quot;#900000ff&quot;,
		&quot;binding_mode_text&quot;: &quot;#ffffffff&quot;
	},
}</pre> <h3>7. GET_VERSION</h3>
<p><b>MESSAGE</b> <br/> Retrieve version information about the sway process</p>
<p><b>REPLY</b> <br/> An object containing the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">major</td> <td style="text-align: center;">integer</td> <td>The major version of the sway process</td> </tr> <tr> <td style="text-align: center;">minor</td> <td style="text-align: center;">integer</td> <td>The minor version of the sway process</td> </tr> <tr> <td style="text-align: center;">patch</td> <td style="text-align: center;">integer</td> <td>The patch version of the sway process</td> </tr> <tr> <td style="text-align: center;">human_readable</td> <td style="text-align: center;">string</td> <td>A human readable version string that will likely contain more useful information such as the git commit short hash and git branch</td> </tr> <tr> <td style="text-align: center;">loaded_config_file_name</td> <td style="text-align: center;">string</td> <td>The path to the loaded config file</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>{
	&quot;human_readable&quot;: &quot;1.0-rc1-117-g2f7247e0 (Feb 24 2019, branch 'master')&quot;,
	&quot;major&quot;: 1,
	&quot;minor&quot;: 0,
	&quot;patch&quot;: 0,
	&quot;loaded_config_file_name&quot;: &quot;/home/redsoxfan/.config/sway/config&quot;
}</pre> <h3>8. GET_BINDING_MODES</h3>
<p><b>MESSAGE</b> <br/> Retrieve the list of binding modes that are currently configured</p>
<p><b>REPLY</b> <br/> An array of strings, with each string being the name of a binding mode. This will always contain at least one mode (currently <i>default</i>), which is the default binding mode</p>
<p><b>Example Reply:</b></p> <pre>[
	&quot;default&quot;,
	&quot;resize&quot;,
]</pre> <h3>9. GET_CONFIG</h3>
<p><b>MESSAGE</b> <br/> Retrieve the contents of the config that was last loaded</p>
<p><b>REPLY</b> <br/> An object with a single string property containing the contents of the config</p>
<p><b>Example Reply:</b></p> <pre>{
	&quot;config&quot;: &quot;set $mod Mod4\nbindsym $mod+q exit\n&quot;
}</pre> <h3>10. SEND_TICK</h3>
<p><b>MESSAGE</b> <br/> Issues a <i>TICK</i> event to all clients subscribing to the event to ensure that all events prior to the tick were received. If a payload is given, it will be included in the <i>TICK</i> event</p>
<p><b>REPLY</b> <br/> A single object contains the property <i>success</i>, which is a boolean value indicating whether the <i>TICK</i> event was sent.</p>
<p><b>Example Reply:</b></p> <pre>{
	&quot;success&quot;: true
}</pre> <h3>11. SYNC</h3>
<p><b>MESSAGE</b> <br/> For i3 compatibility, this command will just return a failure object since it does not make sense to implement in sway due to the X11 nature of the command. If you are curious about what this IPC command does in i3, refer to the i3 documentation.</p>
<p><b>REPLY</b> <br/> A single object that contains the property <i>success</i>, which is set to the boolean value <i>false</i>.</p>
<p><b>Exact Reply:</b></p> <pre>{
	&quot;success&quot;: false
}</pre> <h3>12. GET_BINDING_STATE</h3>
<p><b>MESSAGE</b> <br/> Returns the currently active binding mode.</p>
<p><b>REPLY</b> <br/> A single object that contains the property <i>name</i>, which is set to the currently active binding mode as a string.</p>
<p><b>Example Reply:</b></p> <pre>{
	&quot;name&quot;: &quot;default&quot;
}</pre> <h3>100. GET_INPUTS</h3>
<p><b>MESSAGE</b> <br/> Retrieve a list of the input devices currently available</p>
<p><b>REPLY</b> <br/> An array of objects corresponding to each input device. Each object has the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">identifier</td> <td style="text-align: center;">string</td> <td>The identifier for the input device</td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>The human readable name for the device</td> </tr> <tr> <td style="text-align: center;">vendor</td> <td style="text-align: center;">integer</td> <td>The vendor code for the input device</td> </tr> <tr> <td style="text-align: center;">product</td> <td style="text-align: center;">integer</td> <td>The product code for the input device</td> </tr> <tr> <td style="text-align: center;">type</td> <td style="text-align: center;">string</td> <td>The device type. Currently this can be <i>keyboard</i>, <i>pointer</i>, <i>touch</i>, <i>tablet_tool</i>, <i>tablet_pad</i>, or <i>switch</i></td> </tr> <tr> <td style="text-align: center;">xkb_active_layout_name</td> <td style="text-align: center;">string</td> <td>(Only keyboards) The name of the active keyboard layout</td> </tr> <tr> <td style="text-align: center;">xkb_layout_names</td> <td style="text-align: center;">array</td> <td>(Only keyboards) A list a layout names configured for the keyboard</td> </tr> <tr> <td style="text-align: center;">xkb_active_layout_index</td> <td style="text-align: center;">integer</td> <td>(Only keyboards) The index of the active keyboard layout</td> </tr> <tr> <td style="text-align: center;">scroll_factor</td> <td style="text-align: center;">floating</td> <td>(Only pointers) Multiplier applied on scroll event values.</td> </tr> <tr> <td style="text-align: center;">libinput</td> <td style="text-align: center;">object</td> <td>(Only libinput devices) An object describing the current device settings. See below for more information</td> </tr>
</table>
<p>The <i>libinput</i> object describes the device configuration for libinput devices. Only properties that are supported for the device will be added to the object. In addition to the possible options listed, all string properties may also be <i>unknown</i>, in the case that a new option is added to libinput. See <b>sway-input</b>(5) for information on the meaning of the possible values. The following properties will be included for devices that support them:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">send_events</td> <td style="text-align: center;">string</td> <td>Whether events are being sent by the device. It can be <i>enabled</i>, <i>disabled</i>, or <i>disabled_on_external_mouse</i></td> </tr> <tr> <td style="text-align: center;">tap</td> <td style="text-align: center;">string</td> <td>Whether tap to click is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">tap_button_map</td> <td style="text-align: center;">string</td> <td>The finger to button mapping in use for tapping. It can be <i>lmr</i> or <i>lrm</i></td> </tr> <tr> <td style="text-align: center;">tap_drag</td> <td style="text-align: center;">string</td> <td>Whether tap-and-drag is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">tap_drag_lock</td> <td style="text-align: center;">string</td> <td>Whether drag-lock is enabled. It can be <i>enabled</i>, <i>disabled</i> or <i>enabled_sticky</i></td> </tr> <tr> <td style="text-align: center;">accel_speed</td> <td style="text-align: center;">double</td> <td>The pointer-acceleration in use</td> </tr> <tr> <td style="text-align: center;">accel_profile</td> <td style="text-align: center;">string</td> <td>The acceleration profile in use. It can be <i>none</i>, <i>flat</i>, or <i>adaptive</i></td> </tr> <tr> <td style="text-align: center;">natural_scroll</td> <td style="text-align: center;">string</td> <td>Whether natural scrolling is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">left_handed</td> <td style="text-align: center;">string</td> <td>Whether left-handed mode is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">click_method</td> <td style="text-align: center;">string</td> <td>The click method in use. It can be <i>none</i>, <i>button_areas</i>, or <i>clickfinger</i></td> </tr> <tr> <td style="text-align: center;">click_button_map</td> <td style="text-align: center;">string</td> <td>The finger to button mapping in use for clickfinger. It can be <i>lmr</i> or <i>lrm</i></td> </tr> <tr> <td style="text-align: center;">middle_emulation</td> <td style="text-align: center;">string</td> <td>Whether middle emulation is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">scroll_method</td> <td style="text-align: center;">string</td> <td>The scroll method in use. It can be <i>none</i>, <i>two_finger</i>, <i>edge</i>, or <i>on_button_down</i></td> </tr> <tr> <td style="text-align: center;">scroll_button</td> <td style="text-align: center;">int</td> <td>The scroll button to use when <i>scroll_method</i> is <i>on_button_down</i>. This will be given as an input event code</td> </tr> <tr> <td style="text-align: center;">scroll_button_lock</td> <td style="text-align: center;">string</td> <td>Whether scroll button lock is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">dwt</td> <td style="text-align: center;">string</td> <td>Whether disable-while-typing is enabled. It can be <i>enabled</i> or <i>disabled</i></td> </tr> <tr> <td style="text-align: center;">dwtp</td> <td style="text-align: center;">string</td> <td>Whether disable-while-trackpointing is enabled. It can be <i>enabled</i> or_disabled_</td> </tr> <tr> <td style="text-align: center;">calibration_matrix</td> <td style="text-align: center;">array</td> <td>An array of 6 floats representing the calibration matrix for absolute devices such as touchscreens</td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>[
	{
		&quot;identifier&quot;: &quot;1:1:AT_Translated_Set_2_keyboard&quot;,
		&quot;name&quot;: &quot;AT Translated Set 2 keyboard&quot;,
		&quot;vendor&quot;: 1,
		&quot;product&quot;: 1,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;1267:5:Elan_Touchpad&quot;,
		&quot;name&quot;: &quot;Elan Touchpad&quot;,
		&quot;vendor&quot;: 1267,
		&quot;product&quot;: 5,
		&quot;type&quot;: &quot;pointer&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;,
			&quot;tap&quot;: &quot;enabled&quot;,
			&quot;tap_button_map&quot;: &quot;lmr&quot;,
			&quot;tap_drag&quot;: &quot;enabled&quot;,
			&quot;tap_drag_lock&quot;: &quot;disabled&quot;,
			&quot;accel_speed&quot;: 0.0,
			&quot;accel_profile&quot;: &quot;none&quot;,
			&quot;natural_scroll&quot;, &quot;disabled&quot;,
			&quot;left_handed&quot;: &quot;disabled&quot;,
			&quot;click_method&quot;: &quot;button_areas&quot;,
			&quot;middle_emulation&quot;: &quot;disabled&quot;,
			&quot;scroll_method&quot;: &quot;edge&quot;,
			&quot;dwt&quot;: &quot;enabled&quot;,
			&quot;dwtp&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;3034:22494:USB2.0_VGA_UVC_WebCam:_USB2.0_V&quot;,
		&quot;name&quot;: &quot;USB2.0 VGA UVC WebCam: USB2.0 V&quot;,
		&quot;vendor&quot;: 3034,
		&quot;product&quot;: 22494,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;0:3:Sleep_Button&quot;,
		&quot;name&quot;: &quot;Sleep Button&quot;,
		&quot;vendor&quot;: 0,
		&quot;product&quot;: 3,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;0:5:Lid_Switch&quot;,
		&quot;name&quot;: &quot;Lid Switch&quot;,
		&quot;vendor&quot;: 0,
		&quot;product&quot;: 5,
		&quot;type&quot;: &quot;switch&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;0:6:Video_Bus&quot;,
		&quot;name&quot;: &quot;Video Bus&quot;,
		&quot;vendor&quot;: 0,
		&quot;product&quot;: 6,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	},
	{
		&quot;identifier&quot;: &quot;0:1:Power_Button&quot;,
		&quot;name&quot;: &quot;Power Button&quot;,
		&quot;vendor&quot;: 0,
		&quot;product&quot;: 1,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	}
]</pre> <h3>101. GET_SEATS</h3>
<p><b>MESSAGE</b> <br/> Retrieve a list of the seats currently configured</p>
<p><b>REPLY</b> <br/> An array of objects corresponding to each seat. There will always be at least one seat. Each object has the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td style="text-align: right;">The unique name for the seat</td> </tr> <tr> <td style="text-align: center;">capabilities</td> <td style="text-align: center;">integer</td> <td style="text-align: right;">The number of capabilities that the seat has</td> </tr> <tr> <td style="text-align: center;">focus</td> <td style="text-align: center;">integer</td> <td style="text-align: right;">The id of the node currently focused by the seat or <i>0</i> when the seat is not currently focused by a node (i.e. a surface layer or xwayland unmanaged has focus)</td> </tr> <tr> <td style="text-align: center;">devices</td> <td style="text-align: center;">array</td> <td style="text-align: right;">An array of input devices that are attached to the seat. Currently, this is an array of objects that are identical to those returned by <i>GET_INPUTS</i></td> </tr>
</table>

<p><b>Example Reply:</b></p> <pre>[
	{
		&quot;name&quot;: &quot;seat0&quot;,
		&quot;capabilities&quot;: 3,
		&quot;focus&quot;: 7,
		&quot;devices&quot;: [
			{
				&quot;identifier&quot;: &quot;1:1:AT_Translated_Set_2_keyboard&quot;,
				&quot;name&quot;: &quot;AT Translated Set 2 keyboard&quot;,
				&quot;vendor&quot;: 1,
				&quot;product&quot;: 1,
				&quot;type&quot;: &quot;keyboard&quot;,
				&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;1267:5:Elan_Touchpad&quot;,
				&quot;name&quot;: &quot;Elan Touchpad&quot;,
				&quot;vendor&quot;: 1267,
				&quot;product&quot;: 5,
				&quot;type&quot;: &quot;pointer&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;,
					&quot;tap&quot;: &quot;enabled&quot;,
					&quot;tap_button_map&quot;: &quot;lmr&quot;,
					&quot;tap_drag&quot;: &quot;enabled&quot;,
					&quot;tap_drag_lock&quot;: &quot;disabled&quot;,
					&quot;accel_speed&quot;: 0.0,
					&quot;accel_profile&quot;: &quot;none&quot;,
					&quot;natural_scroll&quot;, &quot;disabled&quot;,
					&quot;left_handed&quot;: &quot;disabled&quot;,
					&quot;click_method&quot;: &quot;button_areas&quot;,
					&quot;middle_emulation&quot;: &quot;disabled&quot;,
					&quot;scroll_method&quot;: &quot;edge&quot;,
					&quot;dwt&quot;: &quot;enabled&quot;,
					&quot;dwtp&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;3034:22494:USB2.0_VGA_UVC_WebCam:_USB2.0_V&quot;,
				&quot;name&quot;: &quot;USB2.0 VGA UVC WebCam: USB2.0 V&quot;,
				&quot;vendor&quot;: 3034,
				&quot;product&quot;: 22494,
				&quot;type&quot;: &quot;keyboard&quot;,
				&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;0:3:Sleep_Button&quot;,
				&quot;name&quot;: &quot;Sleep Button&quot;,
				&quot;vendor&quot;: 0,
				&quot;product&quot;: 3,
				&quot;type&quot;: &quot;keyboard&quot;,
				&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;0:5:Lid_Switch&quot;,
				&quot;name&quot;: &quot;Lid Switch&quot;,
				&quot;vendor&quot;: 0,
				&quot;product&quot;: 5,
				&quot;type&quot;: &quot;switch&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;0:6:Video_Bus&quot;,
				&quot;name&quot;: &quot;Video Bus&quot;,
				&quot;vendor&quot;: 0,
				&quot;product&quot;: 6,
				&quot;type&quot;: &quot;keyboard&quot;,
				&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			},
			{
				&quot;identifier&quot;: &quot;0:1:Power_Button&quot;,
				&quot;name&quot;: &quot;Power Button&quot;,
				&quot;vendor&quot;: 0,
				&quot;product&quot;: 1,
				&quot;type&quot;: &quot;keyboard&quot;,
				&quot;xkb_active_layout_name&quot;: &quot;English (US)&quot;,
				&quot;libinput&quot;: {
					&quot;send_events&quot;: &quot;enabled&quot;
				}
			}
		]
	}
]</pre> <h2>EVENTS</h2>
<p>Events are a way for clients to get notified of changes to sway. A client can subscribe to any events it wants to be notified of changes for. The event is sent in the same format as a reply. The following events are currently available:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>EVENT TYPE</b></td> <td style="text-align: center;"><b>NAME</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">0x80000000</td> <td style="text-align: center;">workspace</td> <td>Sent whenever an event involving a workspace occurs such as initialization of a new workspace or another workspace gaining focus</td> </tr> <tr> <td style="text-align: center;">0x80000001</td> <td style="text-align: center;">output</td> <td>Sent when outputs are updated</td> </tr> <tr> <td style="text-align: center;">0x80000002</td> <td style="text-align: center;">mode</td> <td>Sent whenever the binding mode changes</td> </tr> <tr> <td style="text-align: center;">0x80000003</td> <td style="text-align: center;">window</td> <td>Sent whenever an event involving a window occurs such as it being reparented, focused, or closed</td> </tr> <tr> <td style="text-align: center;">0x80000004</td> <td style="text-align: center;">barconfig_update</td> <td>Sent whenever a bar config changes</td> </tr> <tr> <td style="text-align: center;">0x80000005</td> <td style="text-align: center;">binding</td> <td>Sent when a configured binding is executed</td> </tr> <tr> <td style="text-align: center;">0x80000006</td> <td style="text-align: center;">shutdown</td> <td>Sent when the ipc shuts down because sway is exiting</td> </tr> <tr> <td style="text-align: center;">0x80000007</td> <td style="text-align: center;">tick</td> <td>Sent when an ipc client sends a <i>SEND_TICK</i> message</td> </tr> <tr> <td style="text-align: center;">0x80000014</td> <td style="text-align: center;">bar_state_update</td> <td>Sent when the visibility of a bar should change due to a modifier</td> </tr> <tr> <td style="text-align: center;">0x80000015</td> <td style="text-align: center;">input</td> <td>Sent when something related to input devices changes</td> </tr>
</table>
 <h3>0x80000000. WORKSPACE</h3>
<p>Sent whenever a change involving a workspace occurs. The event consists of a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">change</td> <td style="text-align: center;">string</td> <td>The type of change that occurred. See below for more information</td> </tr> <tr> <td style="text-align: center;">current</td> <td style="text-align: center;">object</td> <td>An object representing the affected workspace or <i>null</i> for <i>reload</i> changes</td> </tr> <tr> <td style="text-align: center;">old</td> <td style="text-align: center;">object</td> <td>For a <i>focus</i> change, this will be an object representing the workspace being switched from. Otherwise, it is <i>null</i></td> </tr>
</table>

<p>The following change types are currently available:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">init</td> <td>The workspace was created</td> </tr> <tr> <td style="text-align: center;">empty</td> <td>The workspace is empty and is being destroyed since it is not visible</td> </tr> <tr> <td style="text-align: center;">focus</td> <td>The workspace was focused. See the <i>old</i> property for the previous focus</td> </tr> <tr> <td style="text-align: center;">move</td> <td>The workspace was moved to a different output</td> </tr> <tr> <td style="text-align: center;">rename</td> <td>The workspace was renamed</td> </tr> <tr> <td style="text-align: center;">urgent</td> <td>A window on the workspace has had its urgency hint set or all urgency hints for windows on the workspace have been cleared</td> </tr> <tr> <td style="text-align: center;">reload</td> <td>The configuration file has been reloaded</td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;init&quot;,
	&quot;old&quot;: null,
	&quot;current&quot;: {
		&quot;id&quot;: 10,
		&quot;name&quot;: &quot;2&quot;,
		&quot;rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;focused&quot;: false,
		&quot;focus&quot;: [
		],
		&quot;border&quot;: &quot;none&quot;,
		&quot;current_border_width&quot;: 0,
		&quot;layout&quot;: &quot;splith&quot;,
		&quot;percent&quot;: null,
		&quot;window_rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;deco_rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;geometry&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;window&quot;: null,
		&quot;urgent&quot;: false,
		&quot;floating_nodes&quot;: [
		],
		&quot;num&quot;: 2,
		&quot;output&quot;: &quot;eDP-1&quot;,
		&quot;type&quot;: &quot;workspace&quot;,
		&quot;representation&quot;: null,
		&quot;nodes&quot;: [
		]
	}
}</pre> <h3>0x80000001. OUTPUT</h3>
<p>Sent whenever an output is added, removed, or its configuration is changed. The event is a single object with the property <i>change</i>, which is a string containing the reason for the change. Currently, the only value for <i>change</i> is <i>unspecified</i>.</p>
<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;unspecified&quot;
}</pre> <h3>0x80000002. MODE</h3>
<p>Sent whenever the binding mode changes. The event consists of a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">change</td> <td style="text-align: center;">string</td> <td>The binding mode that became active</td> </tr> <tr> <td style="text-align: center;">pango_markup</td> <td style="text-align: center;">boolean</td> <td>Whether the mode should be parsed as pango markup</td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;default&quot;,
	&quot;pango_markup&quot;: false
}</pre> <h3>0x80000003. WINDOW</h3>
<p>Sent whenever a change involving a window occurs. The event consists of a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">change</td> <td style="text-align: center;">string</td> <td>The type of change that occurred. See below for more information</td> </tr> <tr> <td style="text-align: center;">container</td> <td style="text-align: center;">object</td> <td>An object representing the affected window</td> </tr>
</table>

<p>The following change types are currently available:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">new</td> <td>The window was created</td> </tr> <tr> <td style="text-align: center;">close</td> <td>The window was closed</td> </tr> <tr> <td style="text-align: center;">focus</td> <td>The window was focused</td> </tr> <tr> <td style="text-align: center;">title</td> <td>The window's title has changed</td> </tr> <tr> <td style="text-align: center;">fullscreen_mode</td> <td>The window's fullscreen mode has changed</td> </tr> <tr> <td style="text-align: center;">move</td> <td>The window has been reparented in the tree</td> </tr> <tr> <td style="text-align: center;">floating</td> <td>The window has become floating or is no longer floating</td> </tr> <tr> <td style="text-align: center;">urgent</td> <td>The window's urgency hint has changed status</td> </tr> <tr> <td style="text-align: center;">mark</td> <td>A mark has been added or removed from the window</td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;new&quot;,
	&quot;container&quot;: {
		&quot;id&quot;: 12,
		&quot;name&quot;: null,
		&quot;rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;focused&quot;: false,
		&quot;focus&quot;: [
		],
		&quot;border&quot;: &quot;none&quot;,
		&quot;current_border_width&quot;: 0,
		&quot;layout&quot;: &quot;none&quot;,
		&quot;percent&quot;: 0.0,
		&quot;window_rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;deco_rect&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 0,
			&quot;height&quot;: 0
		},
		&quot;geometry&quot;: {
			&quot;x&quot;: 0,
			&quot;y&quot;: 0,
			&quot;width&quot;: 1124,
			&quot;height&quot;: 422
		},
		&quot;window&quot;: 4194313,
		&quot;urgent&quot;: false,
		&quot;floating_nodes&quot;: [
		],
		&quot;type&quot;: &quot;con&quot;,
		&quot;pid&quot;: 19787,
		&quot;app_id&quot;: null,
		&quot;window_properties&quot;: {
			&quot;class&quot;: &quot;URxvt&quot;,
			&quot;instance&quot;: &quot;urxvt&quot;,
			&quot;transient_for&quot;: null
		},
		&quot;nodes&quot;: [
		]
	}
}</pre> <h3>0x80000004. BARCONFIG_UPDATE</h3>
<p>Sent whenever a config for a bar changes. The event is identical to that of <i>GET_BAR_CONFIG</i> when a bar ID is given as a payload. See <i>6. GET_BAR_CONFIG</i> <i>(WITH A PAYLOAD)</i> above for more information.</p> <h3>0x80000005. BINDING</h3>
<p>Sent whenever a binding is executed. The event is a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">change</td> <td style="text-align: center;">string</td> <td>The change that occurred for the binding. Currently this will only be <i>run</i></td> </tr> <tr> <td style="text-align: center;">command</td> <td style="text-align: center;">string</td> <td>The command associated with the binding</td> </tr> <tr> <td style="text-align: center;">event_state_mask</td> <td style="text-align: center;">array</td> <td>An array of strings that correspond to each modifier key for the binding</td> </tr> <tr> <td style="text-align: center;">input_code</td> <td style="text-align: center;">integer</td> <td>For keyboard bindcodes, this is the key code for the binding. For mouse bindings, this is the X11 button number, if there is an equivalent. In all other cases, this will be <i>0</i>.</td> </tr> <tr> <td style="text-align: center;">symbol</td> <td style="text-align: center;">string</td> <td>For keyboard bindsyms, this is the bindsym for the binding. Otherwise, this will be <i>null</i></td> </tr> <tr> <td style="text-align: center;">input_type</td> <td style="text-align: center;">string</td> <td>The input type that triggered the binding. This is either <i>keyboard</i> or <i>mouse</i></td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;run&quot;,
	&quot;binding&quot;: {
		&quot;command&quot;: &quot;workspace 2&quot;,
		&quot;event_state_mask&quot;: [
			&quot;Mod4&quot;
		],
		&quot;input_code&quot;: 0,
		&quot;symbol&quot;: &quot;2&quot;,
		&quot;input_type&quot;: &quot;keyboard&quot;
	}
}</pre> <h3>0x80000006. SHUTDOWN</h3>
<p>Sent whenever the IPC is shutting down. The event is a single object with the property <i>change</i>, which is a string containing the reason for the shutdown. Currently, the only value for <i>change</i> is <i>exit</i>, which is issued when sway is exiting.</p>
<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;exit&quot;
}</pre> <h3>0x80000007. TICK</h3>
<p>Sent when first subscribing to tick events or by a <i>SEND_TICK</i> message. The event is a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">first</td> <td style="text-align: center;">boolean</td> <td style="text-align: center;">Whether this event was triggered by subscribing to the tick events</td> </tr> <tr> <td style="text-align: center;">payload</td> <td style="text-align: center;">string</td> <td style="text-align: center;">The payload provided in a <i>SEND_TICK</i> message, if any. Otherwise, an empty string</td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;first&quot;: true
	&quot;payload&quot;: &quot;&quot;
}</pre> <h3>0x80000014. BAR_STATE_UPDATE</h3>
<p>Sent when the visibility of a bar changes due to a modifier being pressed. The event is a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">id</td> <td style="text-align: center;">string</td> <td>The bar ID affected</td> </tr> <tr> <td style="text-align: center;">visible_by_modifier</td> <td style="text-align: center;">boolean</td> <td>Whether the bar should be made visible due to a modifier being pressed</td> </tr>
</table>

<p><b>Example Event:</b></p> <pre>{
	&quot;id&quot;: &quot;bar-0&quot;,
	&quot;visible_by_modifier&quot;: true
}</pre> <h3>0x80000015. INPUT</h3>
<p>Sent when something related to input devices changes. The event is a single object with the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">change</td> <td style="text-align: center;">string</td> <td>What has changed</td> </tr> <tr> <td style="text-align: center;">input</td> <td style="text-align: center;">object</td> <td>An object representing the input that is identical to the ones GET_INPUTS gives</td> </tr>
</table>
<p>The following change types are currently available:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">added</td> <td>The input device became available</td> </tr> <tr> <td style="text-align: center;">removed</td> <td>The input device is no longer available</td> </tr> <tr> <td style="text-align: center;">xkb_keymap</td> <td>(Keyboards only) The keymap for the keyboard has changed</td> </tr> <tr> <td style="text-align: center;">xkb_layout</td> <td>(Keyboards only) The effective layout in the keymap has changed</td> </tr> <tr> <td style="text-align: center;">libinput_config</td> <td>(libinput device only) A libinput config option for the device changed</td> </tr>
</table>
<p><b>Example Event:</b></p> <pre>{
	&quot;change&quot;: &quot;xkb_layout&quot;,
	&quot;input&quot;: {
		&quot;identifier&quot;: &quot;1:1:AT_Translated_Set_2_keyboard&quot;,
		&quot;name&quot;: &quot;AT Translated Set 2 keyboard&quot;,
		&quot;vendor&quot;: 1,
		&quot;product&quot;: 1,
		&quot;type&quot;: &quot;keyboard&quot;,
		&quot;xkb_layout_names&quot;: [
			&quot;English (US)&quot;,
			&quot;English (Dvorak)&quot;
		],
		&quot;xkb_active_layout_index&quot;: 1,
		&quot;xkb_active_layout_name&quot;: &quot;English (Dvorak)&quot;,
		&quot;libinput&quot;: {
			&quot;send_events&quot;: &quot;enabled&quot;
		}
	}
}</pre> <h2>SEE ALSO</h2>
<p><b>sway</b>(1) <b>sway</b>(5) <b>sway-bar</b>(5) <b>swaymsg</b>(1) <b>sway-input</b>(5) <b>sway-output</b>(5)</p>

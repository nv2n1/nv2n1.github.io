---
title: "swaybar-protocol(7)"
name: "swaybar-protocol"
section: "7"
letter: "s"
url: "/docs/linux/man/7-swaybar-protocol/"
description: "swaybar-protocol – JSON status line protocol for swaybar"
---

<p>swaybar-protocol – JSON status line protocol for swaybar</p> <h2>SUMMARY</h2>
<p>swaybar defines the following JSON protocol to specify what information is displayed in the status line on the right side of swaybar. The protocol comprises a header, that is a JSON object, followed by a newline (<b>0x0A</b>), followed by an infinite JSON array that represents the information to display. All communication is done by writing the status line to standard output and reading events from standard input.</p> <h2>HEADER</h2>
<p>The header is a JSON object with support for the following properties (only <i>version</i> is required):</p>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DEFAULT</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">version</td> <td style="text-align: center;">integer</td> <td style="text-align: center;">-</td> <td>The protocol version to use. Currently, this must be <b>1</b></td> </tr> <tr> <td style="text-align: center;">click_events</td> <td style="text-align: center;">boolean</td> <td style="text-align: center;">false</td> <td>Whether to receive click event information to standard input</td> </tr> <tr> <td style="text-align: center;">cont_signal</td> <td style="text-align: center;">integer</td> <td style="text-align: center;">SIGCONT</td> <td>The signal that swaybar should send to continue processing</td> </tr> <tr> <td style="text-align: center;">stop_signal</td> <td style="text-align: center;">integer</td> <td style="text-align: center;">SIGSTOP</td> <td>The signal that swaybar should send to stop processing</td> </tr>
</table>
 <h3>MINIMAL HEADER</h3> <pre>{
	&quot;version&quot;: 1
}</pre> <h3>FULL HEADER</h3> <pre>{
	&quot;version&quot;: 1,
	&quot;click_events&quot;: true,
	&quot;cont_signal&quot;: 18,
	&quot;stop_signal&quot;: 19
}</pre> <h2>BODY</h2>
<p>The body is an infinite array, where each element of the array is a representation of the status line at the time that the element was written. Each element of the array is itself an array of JSON objects, where each object represents a block in the status line. Each block can have the following properties (only <i>full_text</i> is required):</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">full_text</td> <td style="text-align: center;">string</td> <td>The text that will be displayed. <b>If missing, the block will be skipped.</b></td> </tr> <tr> <td style="text-align: center;">short_text</td> <td style="text-align: center;">string</td> <td>If given and the text needs to be shortened due to space, this will be displayed instead of <i>full_text</i></td> </tr> <tr> <td style="text-align: center;">color</td> <td style="text-align: center;">string</td> <td>The text color to use in #RRGGBBAA or #RRGGBB notation</td> </tr> <tr> <td style="text-align: center;">background</td> <td style="text-align: center;">string</td> <td>The background color for the block in #RRGGBBAA or #RRGGBB notation</td> </tr> <tr> <td style="text-align: center;">border</td> <td style="text-align: center;">string</td> <td>The border color for the block in #RRGGBBAA or #RRGGBB notation</td> </tr> <tr> <td style="text-align: center;">border_top</td> <td style="text-align: center;">integer</td> <td>The height in pixels of the top border. The default is 1</td> </tr> <tr> <td style="text-align: center;">border_bottom</td> <td style="text-align: center;">integer</td> <td>The height in pixels of the bottom border. The default is 1</td> </tr> <tr> <td style="text-align: center;">border_left</td> <td style="text-align: center;">integer</td> <td>The width in pixels of the left border. The default is 1</td> </tr> <tr> <td style="text-align: center;">border_right</td> <td style="text-align: center;">integer</td> <td>The width in pixels of the right border. The default is 1</td> </tr> <tr> <td style="text-align: center;">min_width</td> <td style="text-align: center;">integer or string</td> <td>The minimum width to use for the block. This can either be given in pixels or a string can be given to allow for it to be calculated based on the width of the string.</td> </tr> <tr> <td style="text-align: center;">align</td> <td style="text-align: center;">string</td> <td>If the text does not span the full width of the block, this specifies how the text should be aligned inside of the block. This can be <i>left</i> (default), <i>right</i>, or <i>center</i>.</td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>A name for the block. This is only used to identify the block for click events. If set, each block should have a unique <i>name</i> and <i>instance</i> pair.</td> </tr> <tr> <td style="text-align: center;">instance</td> <td style="text-align: center;">string</td> <td>The instance of the <i>name</i> for the block. This is only used to identify the block for click events. If set, each block should have a unique <i>name</i> and <i>instance</i> pair.</td> </tr> <tr> <td style="text-align: center;">urgent</td> <td style="text-align: center;">boolean</td> <td>Whether the block should be displayed as urgent. Currently swaybar utilizes the colors set in the sway config for urgent workspace buttons. See <b>sway-bar</b>(5) for more information on bar color configuration.</td> </tr> <tr> <td style="text-align: center;">separator</td> <td style="text-align: center;">boolean</td> <td>Whether the bar separator should be drawn after the block. See <b>sway-bar</b>(5) for more information on how to set the separator text.</td> </tr> <tr> <td style="text-align: center;">separator_block_width</td> <td style="text-align: center;">integer</td> <td>The amount of pixels to leave blank after the block. The separator text will be displayed centered in this gap. The default is 9 pixels.</td> </tr> <tr> <td style="text-align: center;">markup</td> <td style="text-align: center;">string</td> <td>The type of markup to use when parsing the text for the block. This can either be <i>pango</i> or <i>none</i> (default).</td> </tr>
</table>
<p>Other properties may be given and swaybar will ignore any property that it does not know. It is recommended to prefix any custom properties with an underscore to make it easier to distinguish them from protocol properties.</p> <h3>BODY EXAMPLE</h3> <pre>[
	[
		{
			&quot;full_text&quot;: &quot;25%&quot;,
			&quot;min_width&quot;: &quot;100%&quot;,
			&quot;urgent&quot;: false
		},
		{
			&quot;full_text&quot;: &quot;Thu 30 May 2019 02:15:15&quot;
		}
	],
	[
		{
			&quot;full_text&quot;: &quot;20%&quot;,
			&quot;min_width&quot;: &quot;100%&quot;,
			&quot;urgent&quot;: false
		},
		{
			&quot;full_text&quot;: &quot;Thu 30 May 2019 02:20:52&quot;
		}
	],
	[
		{
			&quot;full_text&quot;: &quot;15%&quot;,
			&quot;min_width&quot;: &quot;100%&quot;,
			&quot;urgent&quot;: true
		},
		{
			&quot;full_text&quot;: &quot;Thu 30 May 2019 02:25:41&quot;
		}
	],
	...</pre> <h3>FULL BLOCK EXAMPLE</h3> <pre>{
	&quot;full_text&quot;: &quot;Thu 30 May 2019 02:09:15&quot;,
	&quot;short_text&quot;: &quot;02:09&quot;,
	&quot;color&quot;: &quot;#ccccccff&quot;,
	&quot;background&quot;: &quot;#111111ff&quot;,
	&quot;border&quot;: &quot;#222222ff&quot;,
	&quot;border_top&quot;: 1,
	&quot;border_bottom&quot;: 1,
	&quot;border_left&quot;: 1,
	&quot;border_right&quot;: 1,
	&quot;min_width&quot;: 100,
	&quot;align&quot;: &quot;center&quot;,
	&quot;name&quot;: &quot;clock&quot;,
	&quot;instance&quot;: &quot;edt&quot;,
	&quot;urgent&quot;: false,
	&quot;separator&quot;: true,
	&quot;separator_block_width&quot;: 5,
	&quot;markup&quot;: &quot;none&quot;
}</pre> <h2>CLICK EVENTS</h2>
<p>If requested in the header, swaybar will write a JSON object, that can be read from standard in, when the user clicks on a block. The event object will have the following properties:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>PROPERTY</b></td> <td style="text-align: center;"><b>DATA TYPE</b></td> <td style="text-align: center;"><b>DESCRIPTION</b></td> </tr> <tr> <td style="text-align: center;">name</td> <td style="text-align: center;">string</td> <td>The name of the block, if set</td> </tr> <tr> <td style="text-align: center;">instance</td> <td style="text-align: center;">string</td> <td>The instance of the block, if set</td> </tr> <tr> <td style="text-align: center;">x</td> <td style="text-align: center;">integer</td> <td>The x location that the click occurred at</td> </tr> <tr> <td style="text-align: center;">y</td> <td style="text-align: center;">integer</td> <td>The y location that the click occurred at</td> </tr> <tr> <td style="text-align: center;">button</td> <td style="text-align: center;">integer</td> <td>The x11 button number for the click. If the button does not have an x11 button mapping, this will be <i>0</i>.</td> </tr> <tr> <td style="text-align: center;">event</td> <td style="text-align: center;">integer</td> <td>The event code that corresponds to the button for the click</td> </tr> <tr> <td style="text-align: center;">relative_x</td> <td style="text-align: center;">integer</td> <td>The x location of the click relative to the top-left of the block</td> </tr> <tr> <td style="text-align: center;">relative_y</td> <td style="text-align: center;">integer</td> <td>The y location of the click relative to the top-left of the block</td> </tr> <tr> <td style="text-align: center;">width</td> <td style="text-align: center;">integer</td> <td>The width of the block in pixels</td> </tr> <tr> <td style="text-align: center;">height</td> <td style="text-align: center;">integer</td> <td>The height of the block in pixels</td> </tr>
</table>
<p><b>Differences from i3bar's protocol:</b></p>
<ul> <li><i>button</i> may be <i>0</i> for buttons that do not have x11 button mappings</li> <li><i>event</i> has been introduced to allow for non-x11 buttons to be represented</li> <li>The <i>modifiers</i> property is not currently added by swaybar</li>
</ul> <h3>EXAMPLE</h3> <pre>{
	&quot;name&quot;: &quot;clock&quot;,
	&quot;instance&quot;: &quot;edt&quot;,
	&quot;x&quot;: 1900,
	&quot;y&quot;: 10,
	&quot;button&quot;: 1,
	&quot;event&quot;: 274,
	&quot;relative_x&quot;: 100,
	&quot;relative_y&quot;: 8,
	&quot;width&quot;: 120,
	&quot;height&quot;: 18
}</pre> <h2>SEE ALSO</h2>
<p><b>sway-bar</b>(5)</p>

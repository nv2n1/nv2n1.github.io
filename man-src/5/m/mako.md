---
title: "mako(5)"
name: "mako"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mako/"
description: "mako – configuration file"
---

<p>mako – configuration file</p> <h2>DESCRIPTION</h2>
<p>The config file is located at <b>~/.config/mako/config</b> or at <b>$XDG_CONFIG_HOME/mako/config</b>. Option lines can be specified to configure mako like so:</p>

<p>key=value</p>
<p>Empty lines and lines that begin with # are ignored.</p> <h2>GLOBAL CONFIGURATION OPTIONS</h2>
<p><b>max-history</b>=<i>n</i></p>
<p>Set maximum number of expired notifications to keep in the history buffer to <i>n</i>. If the buffer is full, newly expired notifications replace the oldest ones. If 0, history is disabled.</p><p>Default: 5</p> <p><b>sort</b>=<i>+/-time</i> | <i>+/-priority</i></p>
<p>Sorts incoming notifications by time and/or priority in ascending(+) or descending(-) order.</p><p>Default: -time</p> <p><b>include</b>=<i>config path</i></p>
<p>Includes a config at the specified path. The path must be absolute or otherwise start with ~/.</p><p>Default: none</p> <h2>BINDING OPTIONS</h2>
<p>Bindings allow one to perform an action when an event is triggered.</p>
<p>Supported options:</p>
<p><b>on-button-left</b>=<i>action</i></p>
<p>Performs the action when the left pointer button is pressed.</p><p>Default: invoke-default-action</p> <p><b>on-button-middle</b>=<i>action</i></p>
<p>Performs the action when the middle pointer button is pressed.</p><p>Default: none</p> <p><b>on-button-right</b>=<i>action</i></p>
<p>Performs the action when the right pointer button is pressed.</p><p>Default: dismiss</p> <p><b>on-touch</b>=<i>action</i></p>
<p>Performs the action when tapped via a touch device.</p><p>Default: dismiss</p> <p><b>on-notify</b>=<i>action</i></p>
<p>Performs the action when the notification is opened.</p><p>Default: none</p> <p>Supported actions:</p>
<p><b>none</b></p>
<p>Do nothing.</p>
<p><b>dismiss [--no-history]</b></p>
<p>Dismiss the current notification. If <b>--no-history</b> is passed, the notification won't be added to history.</p>
<p><b>dismiss-all</b></p>
<p>Dismiss all notifications.</p>
<p><b>dismiss-group</b></p>
<p>Dismiss notifications in the current group.</p>
<p><b>invoke-action</b> &lt;action&gt;</p>
<p>Invoke the named action on the notification.</p><p>An xdg-activation token will be sent to the client, allowing the client to request focus from the compositor. The compositor must support the xdg_activation_v1 protocol and allow the focus request for the following example to work correctly:</p>
 <pre>[app-name=&quot;some-app-id&quot; actionable]
on-button-left=invoke-action mail-reply-sender</pre> <p><b>invoke-default-action</b></p>
<p>Invoke the default action on the notification.</p>
<p><b>exec</b> &lt;command&gt;</p>
<p>Execute a shell command.</p><p>The command will be executed in a POSIX shell. The shell variable <i>id</i> will be set to the notification ID. For example, the following option will display an interactive action menu on middle click:</p>
 <pre>on-button-middle=exec makoctl menu -n &quot;$id&quot; -- wmenu -p 'Select action: '</pre> <p>The following option will play a sound when a new notification is opened:</p>
 <pre>on-notify=exec mpv /usr/share/sounds/freedesktop/stereo/message.oga</pre> <h2>STYLE OPTIONS</h2>
<p><b>font</b>=<i>font</i></p>
<p>Set font to <i>font</i>, as a Pango font description. For more information on Pango font descriptions, see: https://docs.gtk.org/Pango/type_func.FontDescription.from_string.html#description</p><p>Default: monospace 10</p> <p><b>background-color</b>=<i>color</i></p>
<p>Set background color to <i>color</i>. See <b>COLORS</b> for more information.</p><p>Default: #285577FF</p> <p><b>text-color</b>=<i>color</i></p>
<p>Set text color to <i>color</i>. See <b>COLORS</b> for more information.</p><p>Default: #FFFFFFFF</p> <p><b>width</b>=<i>px</i></p>
<p>Set width of notification popups.</p><p>Default: 300</p> <p><b>height</b>=<i>px</i></p>
<p>Set maximum height of notification popups. Notifications whose text takes up less space are shrunk to fit.</p><p>Default: 100</p> <p><b>outer-margin</b>=<i>directional</i></p>
<p>Set outer-margin of each edge to the size specified by <i>directional</i>. See <b>DIRECTIONAL VALUES</b> for more information. This margin applies to the outside of the whole notification list.</p><p>Default: 0</p> <p><b>margin</b>=<i>directional</i></p>
<p>Set margin of each edge to the size specified by <i>directional</i>. See <b>DIRECTIONAL VALUES</b> for more information. This margin applies to each individual notification. Note that it applies in addition to outer-margin, meaning first and last notifications will use the sum of both margins.</p><p>Default: 10</p> <p><b>padding</b>=<i>directional</i></p>
<p>Set padding on each side to the size specified by <i>directional</i>. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 5</p> <p><b>border-size</b>=<i>px</i></p>
<p>Set popup border size to <i>px</i> pixels.</p><p>Default: 2</p> <p><b>border-color</b>=<i>color</i></p>
<p>Set popup border color to <i>color</i>. See <b>COLORS</b> for more information.</p><p>Default: #4C7899FF</p> <p><b>border-radius</b>=<i>directional</i></p>
<p>Set popup corner radius on each side to the size specified by <i>directional</i>. See <b>DIRECTIONAL VALUES</b> for more information.</p><p>Default: 0</p> <p><b>progress-color</b>=[over|source] <i>color</i></p>
<p>Set popup progress indicator color to <i>color</i>. See <b>COLOR</b> for more information. To draw the progress indicator on top of the background color, use the <b>over</b> attribute. To replace the background color, use the <b>source</b> attribute (this can be useful when the notification is semi-transparent).</p><p>Progress can be indicated in a notification by setting a hint, &quot;value&quot; to an integer between 0 and 100 inclusive.</p>
<p>Default: over #5588AAFF</p> <p><b>icons</b>=0|1</p>
<p>Show icons in notifications.</p><p>Default: 1</p> <p><b>max-icon-size</b>=<i>px</i></p>
<p>Set maximum icon size to <i>px</i> pixels.</p><p>Default: 64</p> <p><b>icon-path</b>=<i>path</i>[:<i>path</i>...]</p>
<p>Paths to search for icons when a notification specifies a name instead of a full path. Colon-delimited. This approximates the search algorithm used by the XDG Icon Theme Specification, but does not support any of the theme metadata. Therefore, if you want to search parent themes, you'll need to add them to the path manually.</p><p>The path should be the root of the icon theme, the categories and resolutions will be searched for the most appropriate match.</p>
<p>/usr/share/icons/hicolor and /usr/share/pixmaps are always searched.</p>
<p>Default: &quot;&quot;</p> <p><b>icon-location</b>=<i>position</i></p>
<p>Position of the icon relative to the displayed text. Valid options are <i>left</i>, <i>right</i>, <i>top</i> and <i>bottom</i>.</p><p>Default: left</p> <p><b>icon-border-radius</b>=<i>px</i></p>
<p>Sets icon corner radius to <i>px</i> pixels.</p><p>Default: 0</p> <p><b>markup</b>=0|1</p>
<p>If 1, enable Pango markup. If 0, disable Pango markup. If enabled, Pango markup will be interpreted in your format specifier and in the body of notifications.</p><p>Default: 1</p> <p><b>actions</b>=0|1</p>
<p>Applications may request an action to be associated with activating a notification. Disabling this will cause mako to ignore these requests.</p><p>Default: 1</p> <p><b>history</b>=0|1</p>
<p>If set, mako will save notifications that have reached their timeout into the history buffer instead of immediately deleting them. <i>max-history</i> determines the size of the history buffer.</p><p>Default: 1</p> <p><b>format</b>=<i>format</i></p>
<p>Set notification format string to <i>format</i>. See <b>FORMAT SPECIFIERS</b> for more information. To change this for grouped notifications, set it within a <i>grouped</i> criteria.</p><p>Default: &lt;b&gt;%s&lt;/b&gt;\n%b <br/> Default when grouped: (%g) &lt;b&gt;%s&lt;/b&gt;\n%b</p> <p><b>text-alignment</b>=left|center|right</p>
<p>Set notification text alignment.</p><p>Default: left</p> <p><b>default-timeout</b>=<i>timeout</i></p>
<p>Set the default timeout to <i>timeout</i> in milliseconds. To disable the timeout, set it to zero.</p><p>Default: 0</p> <p><b>ignore-timeout</b>=0|1</p>
<p>If set, mako will ignore the expire timeout sent by notifications and use the one provided by <i>default-timeout</i> instead.</p><p>Default: 0</p> <p><b>group-by</b>=<i>field[,field,...]</i></p>
<p>A comma-separated list of criteria fields that will be compared to other visible notifications to determine if this one should form a group with them. All listed criteria must be exactly equal for two notifications to group.</p><p>Default: none</p> <p><b>max-visible</b>=<i>n</i></p>
<p>Set maximum number of visible notifications to <i>n</i>. Older notifications will be hidden. If -1, all notifications are visible.</p><p>Default: 5</p> <p><b>output</b>=<i>name</i></p>
<p>Show notifications on the specified output. If empty, notifications will appear on the focused output.</p><p>Requires the compositor to support the Wayland protocol xdg-output-unstable-v1 version 2.</p>
<p>Default: &quot;&quot;</p> <p><b>layer</b>=<i>layer</i></p>
<p>Arrange mako at the specified layer, relative to normal windows. Supported values are <i>background</i>, <i>bottom</i>, <i>top</i>, and <i>overlay</i>. Using <i>overlay</i> will cause notifications to be displayed above fullscreen windows, though this may also occur at <i>top</i> depending on your compositor.</p><p>Default: top</p> <p><b>anchor</b>=<i>position</i></p>
<p>Show notifications at the specified position on the output. Supported values are <i>top-right</i>, <i>top-center</i>, <i>top-left</i>, <i>bottom-right</i>, <i>bottom-center</i>, <i>bottom-left</i>, <i>center-right</i>, <i>center-left</i> and <i>center</i>.</p><p>Default: top-right</p> <h2>CRITERIA</h2>
<p>In addition to the set of options at the top of the file, the config file may contain zero or more sections, each containing any combination of the <b>BINDING OPTIONS</b> and <b>STYLE OPTIONS</b>. The sections, called criteria, are defined with an INI-like square bracket syntax. The brackets may contain any number of fields, like so:</p>

<p>[field=value field2=value2 ...]</p>
<p>When a notification is received, it will be compared to the fields defined in each criteria. If all of the fields match, the style options within will be applied to the notification. Fields not included in the criteria are not considered during the match. A notification may match any number of criteria. This matching occurs in the order the criteria are defined in the config file, meaning that if multiple criteria match a notification, the last occurrence of any given style option will &quot;win&quot;.</p>
<p>The following fields are available in criteria:</p>

<ul> <li><i>app-name</i> (string)</li> <li><i>app-icon</i> (string)</li> <li><i>summary</i> (string): exact match on the summary of the notification. This field conflicts with <i>summary~</i>.</li> <li><i>summary~</i> (string): a POSIX extended regular expression match on the summary of the notification. This field conflicts with <i>summary</i>.</li> <li><i>body</i> (string): an exact match on the body of the notification. This field conflicts with <i>body~</i>.</li> <li><i>body~</i> (string): a POSIX extended regular expression match on the body of the notification. This field conflicts with <i>body</i>.</li> <li><i>urgency</i> (one of &quot;low&quot;, &quot;normal&quot;, &quot;critical&quot;)</li> <li><i>category</i> (string)</li> <li><i>desktop-entry</i> (string)</li> <li><i>actionable</i> (boolean)</li> <li><i>expiring</i> (boolean)</li> <li><i>mode</i> (string): only apply style options in this section if the provided mode is currently enabled. For more information about modes, see the <i>MODES</i> section.</li>
</ul>
<p>The following fields are also available to match on a second pass based on where previous style options decided to place each notification:</p>

<ul> <li><i>grouped</i> (boolean): whether the notification is grouped with any others.</li> <li><i>group-index</i> (int): the notification's index within its group, or -1 if it is not grouped.</li> <li><i>hidden</i> (boolean): special field which defines the style for the placeholder shown when the number of notifications or groups exceeds <i>max-visible</i>.</li> <li><i>output</i> (string): which output the notification was sorted onto. See the <i>output</i> style option for possible values.</li> <li><i>anchor</i> (string): which position on the output the notification was assigned to. See the <i>anchor</i> style option for possible values.</li>
</ul>
<p>There are only two passes performed on each notification, so the second-pass criteria are not allowed to reposition the notification.</p>
<p>If a field's value contains special characters, they may be escaped with a backslash, or quoted:</p>

<p>[app-name=&quot;Google Chrome&quot;]</p><p>[app-name=Google\ Chrome]</p> <p>Quotes within quotes may also be escaped, and a literal backslash may be specified as \\. No spaces are allowed around the equal sign. Escaping equal signs within values is unnecessary.</p>
<p>Additionally, boolean values may be specified using any of true/false, 0/1, or as bare words:</p>

<p>[actionable=true] [actionable=1] [actionable]</p><p>[actionable=false] [actionable=0] [!actionable]</p> <p>There are three criteria always present at the front of the list:</p>
<ul> <li>An empty criteria which matches all notifications and contains the defaults for all style options, overwritten with any configured in the global section.</li> <li>[grouped], which sets the default <b>format</b> for grouped notifications and sets them <b>invisible</b>.</li> <li>[group-index=0], which makes the first member of each group visible again.</li>
</ul>
<p>These options can be overridden by simply defining the criteria yourself and overriding them.</p>
<p>There are some rules restricting what can be configured depending on what is being matched by a given criteria. Criteria matching <i>grouped</i> or <i>group-index</i> are not allowed to change the <i>anchor</i>, <i>output</i>, or <i>group-by</i>, as this would invalidate the grouping. Grouping is only performed once rather than recursively, to avoid the potential for infinite loops.</p> <h2>CRITERIA-ONLY STYLE OPTIONS</h2>
<p>Some style options are not useful in the global context and therefore have no associated command-line option.</p>
<p><b>invisible</b>=0|1</p>
<p>Whether this notification should be invisible even if it is above the <i>max-visible</i> cutoff. This is used primarily for hiding members of groups. If you want to make more than the first group member visible, turn this option off within a <i>group-index</i> criteria.</p><p>Default: 0</p> <h2>COLORS</h2>
<p>Colors can be specified as <i>#RRGGBB</i> or <i>#RRGGBBAA</i>.</p> <h2>DIRECTIONAL VALUES</h2>
<p>Some options set values that affect all four edges of a notification. These options can be specified in several different ways, depending on how much control over each edge is desired:</p>

<ul> <li>A single value will apply to all four edges.</li> <li>Two values will set vertical and horizontal edges separately.</li> <li>Three will set top, horizontal, and bottom edges separately.</li> <li>Four will set top, right, bottom, and left edges separately.</li>
</ul>
<p>When specifying multiple values, they should be comma-separated. For example, this would set the top margin to 10, left and right to 20, and bottom to five:</p>
 <pre>margin = 10,20,5</pre> <h2>FORMAT SPECIFIERS</h2>
<p>Format specification works similarly to <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), but with a different set of specifiers.</p>
<p><b>%%</b>	Literal &quot;%&quot;</p>
<p><b>\\</b>	Literal &quot;\&quot;</p>
<p><b>\n</b>	New Line</p> <h3>For notifications</h3>
<p><b>%a</b>	Application name</p>
<p><b>%s</b>	Notification summary</p>
<p><b>%b</b>	Notification body</p>
<p><b>%g</b>	Number of notifications in the current group</p>
<p><b>%i</b>	Notification id</p> <h3>For the hidden notifications placeholder</h3>
<p><b>%h</b>	Number of hidden notifications</p>
<p><b>%t</b>	Total number of notifications</p> <h2>MODES</h2>
<p>mako supports applying style options conditionally via modes. A configuration section with a <i>mode</i> criteria will only be applied if the current mode matches. <b></b>makoctl<b></b>(1) can be used to change the current mode.</p>
<p>The initial list of modes contains a single mode called &quot;default&quot;. This is deprecated, in a future version the initial list of modes will be empty.</p>
<p>For example, to hide all notifications if the mode &quot;do-not-disturb&quot; is enabled:</p>
 <pre>[mode=do-not-disturb]
invisible=1</pre> <p><i>makoctl mode -a do-not-disturb</i> will hide all notifications, <i>makoctl mode -r do-not-disturb</i> will show them again.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about mako development, see https://github.com/emersion/mako.</p> <h2>SEE ALSO</h2>
<p><b>mako</b>(1) <b>makoctl</b>(1)</p>

---
title: "swaync(5)"
name: "swaync"
section: "5"
letter: "s"
url: "/docs/linux/man/5-swaync/"
description: "swaync – Configuration file"
---

<p>swaync – Configuration file</p> <h2>CONFIGURATION</h2>
<p>Using a text editor with a JSON language server is recommended when editing the config file to be able to detect config errors</p>
<p><b>ignore-gtk-theme</b> <br/> type: bool <br/> default: true <br/> description: Unsets the GTK_THEME environment variable, fixing a lot of <br/> issues with GTK themes ruining the users custom CSS themes.</p>
<p><b>positionX</b> <br/> type: string <br/> default: right <br/> values: left, right, center <br/> description: Horizontal position of control center and notification window</p>
<p><b>positionY</b> <br/> type: string <br/> default: top <br/> values: top, center, bottom <br/> description: Vertical position of control center and notification window</p>
<p><b>layer</b> <br/> type: string <br/> default: overlay <br/> values: background, bottom, top, overlay <br/> description: Layer of notification window relative to normal windows. <br/> background is below all windows, overlay is above all windows.</p>
<p><b>layer-shell</b> <br/> type: bool <br/> default: true <br/> description: Wether or not the windows should be opened as layer-shell <br/> surfaces. Note: Requires swaync restart to apply</p>
<p><b>cssPriority</b> <br/> type: string <br/> default: application <br/> values: application, user <br/> description: Which GTK priority to use when loading the default and user <br/> CSS files. Pick &quot;user&quot; to override <b>XDG_CONFIG_HOME/gtk-3.0/gtk.css</b></p>
<p><b>control-center-positionX</b> <br/> type: string <br/> default: right <br/> values: left, right, center <br/> description: Optional: Horizontal position of the control center. <br/> Supersedes positionX if not set to `none`.</p>
<p><b>control-center-positionY</b> <br/> type: string <br/> default: top <br/> values: top, center, bottom <br/> description: Optional: Vertical position of the control center. <br/> Supersedes positionY if not set to `none`.</p>
<p><b>control-center-margin-top</b> <br/> type: integer <br/> default: 0 <br/> description: The margin (in pixels) at the top of the notification center. 0 to disable</p>
<p><b>control-center-margin-bottom</b> <br/> type: integer <br/> default: 0 <br/> description: The margin (in pixels) at the bottom of the notification center. 0 to disable</p>
<p><b>control-center-margin-right</b> <br/> type: integer <br/> default: 0 <br/> description: The margin (in pixels) at the right of the notification center. 0 to disable</p>
<p><b>control-center-margin-left</b> <br/> type: integer <br/> default: 0 <br/> description: The margin (in pixels) at the left of the notification center. 0 to disable</p>
<p><b>control-center-layer</b> <br/> type: string <br/> default: top <br/> values: background, bottom, top, overlay <br/> description: Layer of control center window relative to normal windows. <br/> background is below all windows, overlay is above all windows.</p>
<p><b>control-center-exclusive-zone</b> <br/> type: bool <br/> default: true <br/> description: Whether or not the control center should follow the <br/> compositors exclusive zones. An example would be setting it to <br/> <b>false</b> to cover your panel/dock.</p>
<p><b>notification-2fa-action</b> <br/> type: bool <br/> default: true <br/> description: If each notification should display a 'COPY &quot;1234&quot;' action</p>
<p><b>timeout</b> <br/> type: integer <br/> default: 10 <br/> description: The notification timeout for notifications with normal priority</p>
<p><b>timeout-low</b> <br/> type: integer <br/> default: 5 <br/> description: The notification timeout for notifications with low priority</p>
<p><b>timeout-critical</b> <br/> type: integer <br/> default: 0 <br/> description: The notification timeout for notifications with critical priority. 0 to disable</p>
<p><b>notification-window-width</b> <br/> type: integer <br/> default: 500 <br/> description: Width of the notification in pixels</p>
<p><b>notification-window-height</b> <br/> type: integer <br/> default: -1 <br/> description: Max height of the notification in pixels. -1 to use <br/> the full amount of space given by the compositor.</p>
<p><b>notification-window-preferred-output</b> <br/> type: string <br/> default: &quot;&quot; <br/> description: The preferred output to open the notification window <br/> (popup notifications). Can either be the monitor connector <br/> name (ex: &quot;DP-1&quot;), or the full name, manufacturer model serial <br/> (ex: &quot;Acer Technologies XV272U V 503023B314202&quot;). <br/> If the output is not found, the currently focused one is picked.</p>
<p><b>keyboard-shortcuts</b> <br/> type: bool <br/> default: true <br/> description: If control center should use keyboard shortcuts</p>
<p><b>notification-grouping</b> <br/> type: bool <br/> default: true <br/> description: If notifications should be grouped by app name</p>
<p><b>image-visibility</b> <br/> type: string <br/> default: always <br/> values: always, when-available, never <br/> description: An explanation about the purpose of this instance.</p>
<p><b>transition-time</b> <br/> type: integer <br/> default: 200 <br/> description: The notification animation duration. 0 to disable</p>
<p><b>hide-on-clear</b> <br/> type: bool <br/> default: false <br/> description: Hides the control center after pressing &quot;Clear All&quot;</p>
<p><b>hide-on-action</b> <br/> type: bool <br/> default: true <br/> description: Hides the control center when clicking on notification action</p>
<p><b>text-empty</b> <br/> type: string <br/> default: &quot;No Notifications&quot; <br/> description: Text that appears when there are no notifications to show</p>
<p><b>fit-to-screen</b> <br/> type: bool <br/> default: true <br/> description: Whether the control center should expand vertically to fill the screen</p>
<p><b>relative-timestamps</b> <br/> type: bool <br/> default: true <br/> description: Display notification timestamps relative to now e.g. &quot;26 minutes ago&quot;. <br/> If false, a local iso8601-formatted absolute timestamp is displayed.</p>
<p><b>control-center-height</b> <br/> type: integer <br/> default: 500 <br/> description: Height of the control center in pixels. <br/> A value of -1 means that it will fit to the content. <br/> Ignored when 'fit-to-screen' is set to 'true'. <br/> Also limited to the height of the monitor, unless <br/>
</p>
<p><b>control-center-width</b> <br/> type: integer <br/> default: 500 <br/> description: The control center width in pixels</p>
<p><b>control-center-preferred-output</b> <br/> type: string <br/> default: &quot;&quot; <br/> description: The preferred output to open the control center. Can either <br/> be the monitor connector name (ex: &quot;DP-1&quot;), or <br/> the full name, manufacturer model serial <br/> (ex: &quot;Acer Technologies XV272U V 503023B314202&quot;). If the <br/> output is not found, the currently focused one is picked.</p>
<p><b>notification-action-filter</b> <br/> type: object <br/> visibility object properties: <br/> <b>use-regex</b> <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Indicates if all the below fields should use <br/> regex or not. <br/> <b>app-name</b> <br/> type: string <br/> optional: true <br/> description: The app-name. <br/> <b>desktop-entry</b> <br/> type: string <br/> optional: true <br/> description: The desktop-entry. <br/> <b>id-matcher</b> <br/> type: string <br/> optional: true (needs at least one <b>matcher</b>) <br/> description: Matches the actions identifier. Can be found by <br/> reading the output of swaync when run with the <br/> <b>G_MESSAGES_DEBUG=all</b> environment variable. <br/> <b>text-matcher</b> <br/> type: string <br/> optional: true (needs at least one <b>matcher</b>) <br/> description: Matches the actions text visible in the notification. <br/> description: Hides matching action(s) of matching notifications. <br/> If the notification doesn't include one of the properties, that <br/> property will be ignored. If all properties match the given <br/> notification, the matching actions will be hidden. <br/> example:</p> <pre>{
	&quot;notification-action-filter&quot;: {
		&quot;hide-chromium-settings&quot;: {
			&quot;desktop-entry&quot;: &quot;chromium-browser&quot;,
			&quot;use-regex&quot;: false,
			&quot;id-matcher&quot;: &quot;settings&quot;,
			&quot;text-matcher&quot;: &quot;Settings&quot;
		}
	},
}</pre> <p><b>notification-visibility</b> <br/> type: object <br/> visibility object properties: <br/> <b>state</b> <br/> type: string <br/> optional: false <br/> default: enabled <br/> values: ignored, muted, transient, enabled <br/> description: The notification visibility state. <br/> <b>override-urgency</b> <br/> type: string <br/> optional: true <br/> default: unset <br/> values: unset, low, normal, critical <br/> description: The new urgency for the notification if set. <br/> <b>app-name</b> <br/> type: string <br/> optional: true <br/> description: The app-name. Uses Regex. <br/> <b>desktop-entry</b> <br/> type: string <br/> optional: true <br/> description: The desktop-entry. Uses Regex. <br/> <b>summary</b> <br/> type: string <br/> optional: true <br/> description: The summary of the notification. Uses Regex. <br/> <b>body</b> <br/> type: string <br/> optional: true <br/> description: The body of the notification. Uses Regex. <br/> <b>urgency</b> <br/> type: string <br/> optional: true <br/> default: Normal <br/> values: Low, Normal, Critical <br/> description: The urgency of the notification. <br/> <b>category</b> <br/> type: string <br/> optional: true <br/> description: Which category the notification belongs to. Uses Regex. <br/> description: Set the visibility or override urgency of each incoming <br/> notification. <br/> If the notification doesn't include one of the properties, that <br/> property will be ignored. All properties (except for state) use <br/> regex. If all properties match the given notification, the <br/> notification will be follow the provided state. <br/> Only the first matching object will be used. <br/> example:</p> <pre>{
	&quot;notification-visibility&quot;: {
		&quot;example-name&quot;: {
			&quot;state&quot;: &quot;The notification state&quot;,
			&quot;app-name&quot;: &quot;Notification app-name Regex&quot;,
			&quot;summary&quot;: &quot;Notification summary Regex&quot;,
			&quot;body&quot;: &quot;Notification body Regex&quot;,
			&quot;urgency&quot;: &quot;Low or Normal or Critical&quot;,
			&quot;category&quot;: &quot;Notification category Regex&quot;
		}
	}
}</pre> <p><b>widgets</b> <br/> type: array <br/> Default values: [&quot;title&quot;, &quot;dnd&quot;, &quot;notifications&quot;] <br/> Valid array values (see <b>widget-config</b> for more information): <br/> <b>notifications</b> <br/> required: true <br/> optional: false <br/> <b>title</b> <br/> optional: true <br/> <b>dnd</b> <br/> optional: true <br/> <b>label</b> <br/> optional: true <br/> <b>mpris</b> <br/> optional: true <br/> <b>menubar</b> <br/> optional: true <br/> <b>buttons-grid</b> <br/> optional: true <br/> <b>slider</b> <br/> optional: true <br/> <b>volume</b> <br/> optional: true <br/> <b>backlight</b> <br/> optional: true <br/> <b>inhibitors</b> <br/> optional: true <br/> description: <br/> Which order and which widgets to display. <br/> If the &quot;notifications&quot; widget isn't specified, it <br/> will be placed at the bottom. <br/> multiple of same widget: <br/> Append a # with any value to the end of the widget name. <br/> Example: &quot;title#TheMainTitle&quot; <br/> To address this widget specifically in the css file use the css class .TheMainTitle <br/> example:</p> <pre>{
	&quot;widgets&quot;: [
		&quot;inhibitors&quot;,
		&quot;title&quot;,
		&quot;dnd&quot;,
		&quot;notifications&quot;
	]
}</pre> <p><b>widget-config</b> <br/> type: object <br/> description: Configure specific widget properties. <br/> multiple of same widget: <br/> Append a # with any value to the end of the widget name. <br/> Example: &quot;title#TheMainTitle&quot; <br/> To address this widget specifically in the css file use the css class .TheMainTitle <br/> Widgets to customize: <br/> <b>notifications</b> <br/> type: object <br/> css class: widget-notifications <br/> properties: <br/> vexpand: <br/> type: bool <br/> optional: true <br/> default: true <br/> description: Whether or not the notifications widget <br/> should vertically expand or not <br/> description: The Notifications Widget. <br/> <b>title</b> <br/> type: object <br/> css class: widget-title <br/> properties: <br/> text: <br/> type: string <br/> optional: true <br/> default: &quot;Notifications&quot; <br/> description: The title of the widget <br/> clear-all-button: <br/> type: bool <br/> optional: true <br/> default: true <br/> description: Whether to display a &quot;Clear All&quot; button <br/> button-text: <br/> type: string <br/> optional: true <br/> default: &quot;Clear All&quot; <br/> description: &quot;Clear All&quot; button text <br/> description: The notification visibility state. <br/> <b>dnd</b> <br/> type: object <br/> css class: widget-dnd <br/> properties: <br/> text: <br/> type: string <br/> optional: true <br/> default: &quot;Do Not Disturb&quot; <br/> description: The title of the widget <br/> description: Control Center Do Not Disturb Widget. <br/> <b>label</b> <br/> type: object <br/> css class: widget-label <br/> properties: <br/> text: <br/> type: string <br/> optional: true <br/> default: &quot;Label Text&quot; <br/> description: The text content of the widget <br/> clear-all-button: <br/> type: integer <br/> optional: true <br/> default: 5 <br/> description: The maximum lines <br/> description: A generic widget that allows the user to add custom text. <br/> <b>mpris</b> <br/> type: object <br/> css classes: <br/> widget-mpris <br/> widget-mpris-player <br/> widget-mpris-title <br/> widget-mpris-subtitle <br/> properties: <br/> blacklist: <br/> type: array <br/> optional: true <br/> default: [] <br/> description: Audio sources for the mpris widget to ignore. <br/> Valid array values: <br/> type: string <br/> description: Audio source/app name. Regex allowed. Hint <br/> `$ qdbus | grep mpris` to find source names. <br/> autohide: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Whether to hide the widget when the <br/> player has no metadata. <br/> show-album-art: <br/> type: string <br/> optional: true <br/> default: &quot;always&quot; <br/> description: Whether or not the album art should be <br/> hidden, always visible, or only visible <br/> when a valid album art is provided. <br/> enum: [&quot;right&quot;, &quot;left&quot;] <br/> loop-carousel: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Whether to loop through the mpris carousel. <br/> description: A widget that displays multiple music players. <br/> <b>menubar</b> <br/> type: object <br/> css classes: <br/> widget-menubar <br/> name of element given after menu or buttons with # <br/> patternProperties: <br/> menu#&lt;name&gt;: <br/> type: object <br/> properties: <br/> label: <br/> type: string <br/> optional: true <br/> default: &quot;Menu&quot; <br/> description: Label of button to show/hide menu dropdown <br/> position: <br/> type: string <br/> optional: true <br/> default: &quot;right&quot; <br/> description: Horizontal position of the button in the bar <br/> enum: [&quot;right&quot;, &quot;left&quot;] <br/> animation-type: <br/> type: string <br/> optional: true <br/> default: &quot;slide_down&quot; <br/> description: Animation type for menu <br/> enum: [&quot;slide_down&quot;, &quot;slide_up&quot;, &quot;none&quot;] <br/> animation-duration: <br/> type: integer <br/> optional: true <br/> default: 250 <br/> description: Duration of animation in milliseconds <br/> actions: <br/> type: array <br/> Default values: [] <br/> Valid array values: <br/> type: object <br/> properties: <br/> label: <br/> type: string <br/> default: &quot;label&quot; <br/> description: Text to be displayed in button <br/> command: <br/> type: string <br/> default: &quot;&quot; <br/> description: &quot;Command to be executed on click&quot; <br/> type: <br/> type: string <br/> default: &quot;normal&quot; <br/> description: Type of the button. <br/> Toggle buttons receive the '.active' css class <br/> enum: [&quot;normal&quot;, &quot;toggle&quot;] <br/> update-command: <br/> type: string <br/> default: &quot;&quot; <br/> description: &quot;Command to be executed on visibility change of <br/> cc to update the active state of the toggle button (should <br/> echo true or false)&quot; <br/> active: <br/> type: bool <br/> default: false <br/> description: Wether the toggle button is active as default or not <br/> description: A list of actions containing a label and a command <br/> description: A button to reveal a dropdown with action-buttons <br/> buttons#&lt;name&gt;: <br/> type: object <br/> properties: <br/> position: <br/> type: string <br/> optional: true <br/> default: &quot;right&quot; <br/> description: Horizontal position of the buttons in the bar <br/> enum: [&quot;right&quot;, &quot;left&quot;] <br/> actions: <br/> type: array <br/> Default values: [] <br/> Valid array values: <br/> type: object <br/> properties: <br/> label: <br/> type: string <br/> default: &quot;label&quot; <br/> description: Text to be displayed in button <br/> command: <br/> type: string <br/> default: &quot;&quot; <br/> description: &quot;Command to be executed on click&quot; <br/> type: <br/> type: string <br/> default: &quot;normal&quot; <br/> description: Type of the button <br/> Toggle buttons receive the '.active' css class and an env <br/> variable &quot;SWAYNC_TOGGLE_STATE&quot; is set. See example usage in the <br/> default config.json <br/> enum: [&quot;normal&quot;, &quot;toggle&quot;] <br/> update-command: <br/> type: string <br/> default: &quot;&quot; <br/> description: &quot;Command to be executed on visibility change of <br/> cc to update the active state of the toggle button (should <br/> echo true or false)&quot; <br/> active: <br/> type: bool <br/> default: false <br/> description: Wether the toggle button is active as default or not <br/> description: A list of actions containing a label and a command <br/> description: A list of buttons to be displayed in the menu-button-bar <br/> <b>buttons-grid</b> <br/> type: object <br/> css class: widget-buttons (access buttons with &gt;flowbox&gt;flowboxchild&gt;button) <br/> properties: <br/> buttons-per-row: <br/> type: number <br/> actions: <br/> type: array <br/> Default values: [] <br/> Valid array values: <br/> type: object <br/> properties: <br/> label: <br/> type: string <br/> default: &quot;label&quot; <br/> description: Text to be displayed in button <br/> command: <br/> type: string <br/> default: &quot;&quot; <br/> description: &quot;Command to be executed on click&quot; <br/> type: <br/> type: string <br/> default: &quot;normal&quot; <br/> description: Type of the button <br/> Toggle buttons receive the '.active' css class and an env <br/> variable &quot;SWAYNC_TOGGLE_STATE&quot; is set. See example usage in the <br/> default config.json <br/> enum: [&quot;normal&quot;, &quot;toggle&quot;] <br/> active: <br/> type: bool <br/> default: false <br/> description: Wether the toggle button is active as default or not <br/> description: A list of actions containing a label and a command <br/> description: A grid of buttons that execute shell commands <br/> <b>slider</b> <br/> type: object <br/> css class: widget-slider <br/> properties: <br/> label: <br/> type: string <br/> optional: true <br/> default: &quot;slider&quot; <br/> description: Text displayed in front of the slider <br/> cmd_setter: <br/> type: string <br/> optional: true <br/> default: &quot;&quot; <br/> description: command to set the value. Use $value to get <br/> the current value. <br/> cmd_getter: <br/> type: string <br/> optional: true <br/> default: &quot;&quot; <br/> description: command to get the actual value. <br/> Use $value to get the current value. <br/> min: <br/> type: integer <br/> optional: true <br/> default: 0 <br/> description: minimum value of the slider range <br/> max: <br/> type: integer <br/> optional: true <br/> default: 100 <br/> description: maximum value of the slider range <br/> min_limit: <br/> type: integer <br/> optional: true <br/> default: 0 <br/> description: limit minimum value of the slider <br/> max_limit: <br/> type: integer <br/> optional: true <br/> default: 100 <br/> description: limit maximum value of the slider <br/> value_scale: <br/> type: integer <br/> optional: true <br/> default: 0 <br/> description: scale small value, slider round digits <br/> description: general slider control <br/> <b>volume</b> <br/> type: object <br/> css class: <br/> widget-volume <br/> per-app-volume <br/> properties: <br/> label: <br/> type: string <br/> optional: true <br/> default: &quot;Volume&quot; <br/> description: Text displayed in front of the volume slider <br/> show-per-app: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Show per app volume control <br/> show-per-app-icon: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Show application icon in per app control <br/> show-per-app-label: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: Show application name in per app control <br/> expand-per-app: <br/> type: bool <br/> optional: true <br/> default: false <br/> description: If the per app section should start expanded <br/> empty-list-label: <br/> type: string <br/> optional: true <br/> default: &quot;No active sink input&quot; <br/> description: Text displayed when there are not active sink inputs <br/> expand-button-label: <br/> type: string <br/> optional: true <br/> default: &quot;⇧&quot; <br/> description: Label displayed on button to show per app volume control <br/> collapse-button-label: <br/> type: string <br/> optional: true <br/> default: &quot;⇩&quot; <br/> description: Label displayed on button to hide per app volume control <br/> animation-type: <br/> type: string <br/> optional: true <br/> default: &quot;slide_down&quot; <br/> description: Animation type for the per app volume control <br/> enum: [&quot;slide_down&quot;, &quot;slide_up&quot;, &quot;none&quot;] <br/> animation-duration: <br/> type: integer <br/> optional: true <br/> default: 250 <br/> description: Duration of animation in milliseconds <br/> description: Slider to control pulse volume <br/> <b>backlight</b> <br/> type: object <br/> css class: widget-backlight <br/> properties: <br/> label: <br/> type: string <br/> optional: true <br/> default: &quot;Brightness&quot; <br/> description: Text displayed in front of the backlight slider <br/> device: <br/> type: string <br/> optional: true <br/> default: &quot;intel_backlight&quot; <br/> description: Device in `/sys/class/backlight` or `/sys/class/leds` <br/> subsystem: <br/> type: string <br/> optional: true <br/> default: &quot;backlight&quot; <br/> description: Kernel subsystem for brightness control <br/> enum: [&quot;backlight&quot;, &quot;leds&quot;] <br/> min: <br/> type: integer <br/> optional: true <br/> default: 0 <br/> description: Lowest possible value for brightness <br/> description: Slider to control screen brightness <br/> <b>inhibitors</b> <br/> type: object <br/> css class: widget-inhibitors <br/> properties: <br/> text: <br/> type: string <br/> optional: true <br/> default: &quot;Inhibitors&quot; <br/> description: The title of the widget <br/> clear-all-button: <br/> type: bool <br/> optional: true <br/> default: true <br/> description: Whether to display a &quot;Clear All&quot; button <br/> button-text: <br/> type: string <br/> optional: true <br/> default: &quot;Clear All&quot; <br/> description: &quot;Clear All&quot; button text <br/> description: Displayed if notifications are inhibited.</p>

<p>example:</p> <pre>{
	&quot;widget-config&quot;: {
		&quot;title&quot;: {
			&quot;text&quot;: &quot;Notifications&quot;,
			&quot;clear-all-button&quot;: true,
			&quot;button-text&quot;: &quot;Clear All&quot;
		},
		&quot;dnd&quot;: {
			&quot;text&quot;: &quot;Do Not Disturb&quot;
		},
		&quot;label&quot;: {
			&quot;max-lines&quot;: 5,
			&quot;text&quot;: &quot;Label Text&quot;
		},
		&quot;mpris&quot;: {
			&quot;blacklist&quot;: [&quot;playerctld&quot;],
			&quot;autohide&quot;: true,
			&quot;show-album-art&quot;: &quot;always&quot;,
			&quot;loop-carousel&quot;: false
		},
		&quot;menubar&quot;: {
			&quot;menu#power&quot;: {
				&quot;label&quot;: &quot;Power&quot;,
				&quot;position&quot;: &quot;right&quot;,
				&quot;actions&quot;: [
					{
						&quot;label&quot;: &quot;Shut down&quot;,
						&quot;command&quot;: &quot;systemctl poweroff&quot;
					},
					...
				]
			},
			&quot;buttons#screenshot&quot;: {
				&quot;position&quot;: &quot;left&quot;,
				&quot;actions&quot;: [
					{
						&quot;label&quot;: &quot;Screenshot&quot;,
						&quot;command&quot;: &quot;grim&quot;
					},
					...
				]
			}
		},
		&quot;buttons&quot;: {
			&quot;actions&quot;: [
				{
					&quot;label&quot;: &quot;wifi&quot;,
					&quot;command&quot;: &quot;rofi-wifi-menu&quot;
				},
				...
			]
		}
	}
}</pre> <h2>Scripts</h2>
<p><b>script-fail-notify</b> <br/> type: bool <br/> default: true <br/> description: Sends a notification if a script fails to run</p>
<p><b>scripts</b> <br/> type: object <br/> script object properties: <br/> <b>exec</b> <br/> type: string <br/> optional: false <br/> description: The script to run. Can also run regular shell commands. <br/> <b>app-name</b> <br/> type: string <br/> optional: true <br/> description: The app-name. Uses Regex. <br/> <b>desktop-entry</b> <br/> type: string <br/> optional: true <br/> description: The desktop-entry. Uses Regex. <br/> <b>summary</b> <br/> type: string <br/> optional: true <br/> description: The summary of the notification. Uses Regex. <br/> <b>body</b> <br/> type: string <br/> optional: true <br/> description: The body of the notification. Uses Regex. <br/> <b>urgency</b> <br/> type: string <br/> optional: true <br/> default: Normal <br/> values: Low, Normal, Critical <br/> description: The urgency of the notification. <br/> <b>category</b> <br/> type: string <br/> optional: true <br/> description: Which category the notification belongs to. Uses Regex. <br/> <b>sound-file</b> <br/> type: string <br/> optional: true <br/> description: Which sound file the notification requested. Uses Regex. <br/> <b>sound-name</b> <br/> type: string <br/> optional: true <br/> description: Which sound name the notification requested. Uses Regex. <br/> <b>run-on</b> <br/> type: string <br/> optional: true <br/> values: action, receive <br/> default: receive <br/> description: Whether to run this action when the notification is <br/> received, or when an action is taken on it. <br/> description: Which scripts to check and potentially run for every <br/> notification. If the notification doesn't include one of the properties, <br/> that property will be ignored. All properties (except for exec) use regex. <br/> If all properties match the given notification, the script will be run. <br/> Only the first matching script will be run. <br/> example:</p> <pre>{
	&quot;scripts&quot;: {
		&quot;example-script&quot;: {
			&quot;exec&quot;: &quot;Your shell command or script here...&quot;,
			&quot;app-name&quot;: &quot;Notification app-name Regex&quot;,
			&quot;summary&quot;: &quot;Notification summary Regex&quot;,
			&quot;body&quot;: &quot;Notification body Regex&quot;,
			&quot;urgency&quot;: &quot;Low or Normal or Critical&quot;,
			&quot;category&quot;: &quot;Notification category Regex&quot;
		}
	}
}</pre> 
<p>You can also use these environment variables in your script:</p> <pre>$SWAYNC_BODY=&quot;Notification body content&quot;
$SWAYNC_DESKTOP_ENTRY=&quot;Desktop entry&quot;
$SWAYNC_URGENCY=&quot;Notification urgency&quot;
$SWAYNC_TIME=&quot;Notification time&quot;
$SWAYNC_APP_NAME=&quot;Notification app name&quot;
$SWAYNC_CATEGORY=&quot;SwayNC notification category&quot;
$SWAYNC_REPLACES_ID=&quot;ID of notification to replace&quot;
$SWAYNC_ID=&quot;SwayNC notification ID&quot;
$SWAYNC_SUMMARY=&quot;Notification summary&quot;
$SWAYNC_HINT_[NAME]=&quot;Value of the hint [NAME]&quot;
$SWAYNC_SOUND_NAME=&quot;The name of the requested sound&quot;
$SWAYNC_SOUND_FILE=&quot;The file path of the requested sound&quot;</pre>

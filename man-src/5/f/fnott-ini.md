---
title: "fnott.ini(5)"
name: "fnott-ini"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fnott-ini/"
description: "fnott – configuration file"
---

<p>fnott – configuration file</p> <h2>DESCRIPTION</h2>
<p><b>fnott</b> uses the standard <i>unix configuration format</i>, with section based key/value pairs. The default (global) section is unnamed (i.e. not prefixed with a <i>[section]</i>). However it can also be explicitly named <i>[main]</i>, say if it needs to be reopened after any of the other sections.</p>
<p>fnott will search for a configuration file in the following locations, in this order:</p>

<ul> <li><b>XDG_CONFIG_HOME/fnott/fnott.ini</b> (defaulting to <br/> <b>~/.config/fnott/fnott.ini</b> if unset)</li> <li><b>XDG_CONFIG_DIRS/fnott/fnott.ini</b> (defaulting to <br/> <b>/etc/xdg/fnott/fnott.ini</b> if unset)</li>
</ul> <h2>SECTION: default</h2> <h3>Global options</h3>
<p><b>output</b></p>
<p>The output to display notifications on. If left unspecified, the compositor will choose one for us.</p><p>Note that if you <b>do not</b> specify an output, and the output chosen by the compositor is scaled, then each new notification will flash a low-res frame before re-rendering with the correct scale factor. This is because fnott has no way of knowing what the scale factor is until <b>after</b> the notification has been mapped (i.e. shown).</p>
<p>Default: <i>unspecified</i>.</p>
<p>In Sway, you can use <b>swaymsg -t get_outputs</b> to get a list of available outputs.</p> <p><b>min-width</b></p>
<p>Minimum notification width, in pixels. Default: <i>0</i>.</p>
<p><b>max-width</b></p>
<p>Maximum notification width, in pixels. 0 means unlimited. Note that fnott will automatically word-wrap the notification text if set to a non-zero value. Default: <i>0</i>.</p>
<p><b>max-height</b></p>
<p>Maximum notification height, in pixels. 0 means unlimited. Default: <i>0</i>.</p>
<p><b>icon-theme</b></p>
<p>Icon theme to use when a notification has requested an non-embedded icon. Default: <i>default</i>.</p>
<p><b>max-icon-size</b></p>
<p>Maximum icon size, in pixels. Icons larger than this will be scaled down. A value of 0 disables icons. Default: <i>32</i>.</p>
<p><b>stacking-order</b></p>
<p>How to stack multiple notifications.</p> <ul> <li><b>bottom-up</b> : oldest, highest priority furthest away from the anchor point.</li> <li><b>top-down</b>: oldest, highest priority at the anchor point.</li>
</ul> <p>Thus, if the notifications are anchored at the top, <b>bottom-up</b> will have the most recent notification in the upper corner, while the oldest notification is in the bottom of the stack.</p>
<p>Default: <i>bottom-up</i>.</p> <p><b>anchor</b></p>
<p>Where notifications are positioned: <b>top-left</b>, <b>top-right</b>, <b>bottom-left</b>, <b>bottom-right</b> or <b>center</b>. Default: <i>top-right</i>.</p>
<p><b>edge-margin-vertical</b></p>
<p>Vertical margin, in pixels, between the screen edge (top or bottom, depending on anchor pointer) and notifications. Default: <i>10</i>.</p>
<p><b>edge-margin-horizontal</b></p>
<p>Horizontal margin, in pixels, between the screen edge (left or right, depending on anchor pointer) and notifications. Default: <i>10</i>.</p>
<p><b>notification-margin</b></p>
<p>Margin between notifications. Default: <i>10</i>.</p>
<p><b>selection-helper</b></p>
<p>Command (and optionally arguments) to execute to display actions and let the user select an action to run.</p><p>The utility should accept (action) entries to display on stdin (newline separated), and write the selected entry on stdout.</p>
<p>It is strongly recommended that you enable <b>selection-helper-uses-null-separator</b> (see below), if your helper of choice supports it.</p>
<p>Default: <i>dmenu</i>.</p> <p><b>selection-helper-uses-null-separator</b></p>
<p>Boolean. When enabled, the action strings passed to the selection helper will be NULL separated, instead of newline separated.</p><p>Note that you may also have to adjust <b>selection-helper</b>, to ensure the selection helper parses the action strings correctly. For example, instead of <b>fuzzel --dmenu</b>, you would have to use <b>fuzzel --dmenu0</b>.</p>
<p>Default: <i>no</i>.</p> <p><b>play-sound</b></p>
<p>Command to execute to play notification sounds. <i>${filename}</i> will be expanded to the path to the audio file to play. Default: <i>aplay</i> <i>${filename}</i>.</p>
<p><b>scaling-filter</b></p>

<p>Which scaling filter to use when scaling non-SVG notification images.</p><p>Possible values are:</p>
<ul> <li>none</li> <li>nearest</li> <li>bilinear</li> <li>cubic</li> <li>lanczos3</li>
</ul>
<p><b>none</b> is the fastest, but also looks the worst. <b>lanczos3</b> produces the best result, but is also, by far, the slowest option.</p>
<p>Default: <i>lanczos3</i></p> <h3>Per-urgency default options</h3>
<p>These options can also be specified in an <i>urgency</i> section, in which case they override the values specified in the default section.</p>
<p><b>layer</b></p>
<p>Layer on which notifications will appear: <b>background</b>, <b>bottom</b>, <b>top</b> or <b>overlay</b>. Default: <i>top</i>.</p>
<p><b>background</b></p>
<p>Background color of the notification, in RGBA format. Default: <i>3f5f3fff</i>.</p>
<p><b>border-color</b></p>
<p>Border color of the notification, in RGBA format. Default: <i>909090ff</i>.</p>
<p><b>border-radius</b></p>
<p>Corner radius on the border in pixels. Default: <i>0</i>.</p>
<p><b>border-size</b></p>
<p>Border size, in pixels. Default: <i>1</i>.</p>
<p><b>padding-vertical</b></p>
<p>Vertical padding, in pixels, between the notification edge (top or bottom) and notification text. Default: <i>20</i>.</p>
<p><b>padding-horizontal</b></p>
<p>Horizontal padding, in pixels, between the notification edge (left or right) and notification text. Default: <i>20</i>.</p>
<p><b>dpi-aware</b></p>
<p>Boolean.</p><p>When set to <b>yes</b>, fonts are sized using the monitor's DPI, making a font of a given size have the same physical size, regardless of monitor.</p>
<p>In this mode, the monitor's scaling factor is ignored; doubling the scaling factor will <b>not</b> double the font size.</p>
<p>When set to <b>no</b>, the monitor's DPI is ignored. The font is instead sized using the monitor's scaling factor; doubling the scaling factor <b>does</b> double the font size.</p>
<p>Note that this option typically does not work with bitmap fonts, which only contains a pre-defined set of sizes, and cannot be dynamically scaled. Whichever size (of the available ones) that best matches the DPI or scaling factor, will be used.</p>
<p>Also note that if the font size has been specified in pixels (<b>:pixelsize=</b><i>N</i>, instead of <b>:size=</b><i>N</i>), DPI scaling (<b>dpi-aware=yes</b>) will have no effect (the specified pixel size will be used as is). But, if the monitor's scaling factor is used to size the font (<b>dpi-aware=no</b>), the font's pixel size will be multiplied with the scaling factor.</p>
<p>Default: <i>no</i></p> <p><b>title-font</b></p>
<p>Font to use for the application title, in fontconfig format (see <b>FONT FORMAT</b>). Default: <i>sans serif</i>.</p>
<p><b>title-color</b></p>
<p>Text color to use for the application title, in RGBA format. Default: <i>ffffffff</i>.</p>
<p><b>title-format</b></p>
<p>Template string for the title portion of the notification (see <b>FORMAT STRINGS</b>). Default: <i>&lt;i&gt;%a%A&lt;/i&gt;</i>.</p>
<p><b>summary-font</b></p>
<p>Font to use for the summary, in fontconfig format (see <b>FONT</b> <b>FORMAT</b>). Default: <i>sans serif</i>.</p>
<p><b>summary-color</b></p>
<p>Text color to use for the summary, in RGBA format. Default: <i>ffffffff</i>.</p>
<p><b>summary-format</b></p>
<p>Template string for the summary portion of the notification (see <b>FORMAT STRINGS</b>). Default: <i>&lt;b&gt;%s\n&lt;/b&gt;</i>.</p>
<p><b>body-font</b></p>
<p>Font to use for the text body, in fontconfig format (see <b>FONT</b> <b>FORMAT</b>). Default: <i>sans serif</i>.</p>
<p><b>body-color</b></p>
<p>Text color to use for the text body, in RGBA format. Default: <i>ffffffff</i>.</p>
<p><b>body-format</b></p>
<p>Template string for the body portion of the notification (see <b>FORMAT STRINGS</b>). Default: <i>%b</i>.</p>
<p><b>progress-bar-height</b></p>
<p>Height, in pixels, of progress bars (rendered when a notification has an <i>int:value</i> hint). Default: <i>20</i>.</p>
<p><b>progress-color</b></p>
<p>Color, in RGBA format, of progress indicator. Default: <i>ffffffff</i>.</p>
<p><b>progress-style</b></p>
<p>Defines the style of the progress indicator in notifications.</p><p>Possible values:</p>
<ul> <li><b>bar</b>: Displays a separate progress bar.</li> <li><b>background</b>: Fills the notification background with the progress color.</li>
</ul>
<p>Default: <i>bar</i>.</p> <p><b>max-timeout</b></p>
<p>Time limit, in seconds, before notifications are automatically dismissed. Applications can provide their own timeout when they create a notification. This option can be used to limit that timeout. A value of 0 disables the limit. Default: <i>0</i>.</p>
<p><b>default-timeout</b></p>
<p>Time, in seconds, before notifications are automatically dismissed if the notifying application does not specify a timeout. A value of 0 disables the timeout. I.e. if the application does not provide a timeout, the notification is never automatically dismissed (unless <b>max-timeout</b> has been set). Default: <i>0</i>.</p>
<p><b>idle-timeout</b></p>
<p>Time, in seconds, that you must be idle to prevent any notification from being dismissed. A value of 0 disables the timeout. Default: <i>0</i>.</p>
<p><b>sound-file</b></p>
<p>Absolute path to audio file to play when a notification is received. If unset, no sound is played. Default: <i>unset</i>.</p>
<p><b>icon</b></p>
<p>Icon to use when none is provided by the notifications themselves. Can be either an absolute path, or a name (without extension).</p><p>In the latter case, it will be searched for in the selected icon theme, using the fallback rules defined by the XDG icon theme specification.</p>
<p>Default: <i>unset</i>.</p> <h2>SECTION: low</h2>
<p>This section allows you to override the options listed under <b>per-urgency default options</b> for <i>low</i> priority notifications.</p>
<p>By default, the following options are already overridden:</p>

<ul> <li><b>background</b>: <i>2b2b2bff</i></li> <li><b>title-color</b> <i>888888ff</i></li> <li><b>summary-color</b>: <i>888888ff</i></li> <li><b>body-color</b>: <i>888888ff</i></li>
</ul> <h2>SECTION: normal</h2>
<p>This section allows you to override the options listed under <b>per-urgency default options</b> for <i>normal</i> priority notifications.</p>
<p>By default, the following options are already overridden: <i>none</i>.</p> <h2>SECTION: critical</h2>
<p>This section allows you to override the options listed under <b>per-urgency default options</b> for <i>critical</i> priority notifications.</p>
<p>By default, the following options are already overridden:</p>

<dl> 
<dt>•</dt> 
<dd><b>background</b>: <i>6c3333ff</i></dd>
</dl> <h2>FONT FORMAT</h2>
<p>The font is specified in FontConfig syntax. That is, a colon-separated list of font name and font options.</p>
<p><i>Examples</i>:</p>
<ul> <li>Dina:weight=bold:slant=italic</li> <li>Courier New:size=12</li>
</ul> <h2>FORMAT STRINGS</h2>
<p>The <b>title-format</b>, <b>summary-format</b> and <b>body-format</b> options allow you to configure what to display for the corresponding portion of the notification.</p>
<p>They are strings with placeholders that are expanded with attributes from the notification:</p>

<ul> <li><b>%a</b> application name</li> <li><b>%s</b> notification summary</li> <li><b>%b</b> notification body text</li> <li><b>%A</b> action indicator ('*' if actions are present, empty string otherwise)</li> <li><b>%%</b> a literal '%'</li> <li><b>\n</b> a literal newline</li>
</ul>
<p>Also supported are the following markup tags:</p>

<ul> <li><b>&lt;b&gt;</b> bold</li> <li><b>&lt;i&gt;</b> italic</li> <li><b>&lt;u&gt;</b> underline</li>
</ul> <h2>SEE ALSO</h2>
<p><b>fnott</b>(1)</p>

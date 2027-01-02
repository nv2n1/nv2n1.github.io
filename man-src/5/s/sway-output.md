---
title: "sway-output(5)"
name: "sway-output"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sway-output/"
description: "sway-output – output configuration commands for sway"
---

<p>sway-output – output configuration commands for sway</p> <h2>DESCRIPTION</h2>
<p>You may combine output commands into one, like so:</p>

<p>output HDMI-A-1 mode 1920x1080 pos 1920 0 bg ~/wallpaper.png stretch</p>
<p>You can get a list of output names with <b>swaymsg -t get_outputs</b>. You may also match any output by using the output name &quot;*&quot;. Additionally, &quot;-&quot; can be used to match the focused output by name and &quot;--&quot; can be used to match the focused output by its identifier.</p>
<p>Some outputs may have different names when disconnecting and reconnecting. To identify these, the name can be substituted for a string consisting of the make, model and serial which you can get from <b>swaymsg -t get_outputs</b>. Each value must be separated by one space. For example:</p>

<p>output &quot;Some Company ABC123 0x00000000&quot; pos 1920 0</p> <h2>COMMANDS</h2>
<p><b>output</b> &lt;name&gt; mode|resolution|res [--custom] &lt;width&gt;x&lt;height&gt;[@&lt;rate&gt;Hz]</p>
<p>Configures the specified output to use the given mode. Modes are a combination of width and height (in pixels) and a refresh rate that your display can be configured to use. For a list of available modes for each output, use <b>swaymsg -t get_outputs</b>.</p><p>To set a custom mode not listed in the list of available modes, use <b>--custom</b>. You should probably only use this if you know what you're doing.</p>
<p>Examples:</p>

<p>output HDMI-A-1 mode 1920x1080</p><p>output HDMI-A-1 mode 1920x1080@60Hz</p> <p><b>output</b> &lt;name&gt; modeline &lt;clock&gt; &lt;hdisplay&gt; &lt;hsync_start&gt; &lt;hsync_end&gt; &lt;htotal&gt; &lt;vdisplay&gt; &lt;vsync_start&gt; &lt;vsync_end&gt; &lt;vtotal&gt; &lt;hsync&gt; &lt;vsync&gt;</p>
<p>Configures the specified output to use the given modeline. It can be generated using <b><a href="/docs/linux/man/1-cvt/">cvt</a></b>(1) and <b><a href="/docs/linux/man/1-gtf/">gtf</a></b>(1) commands. See <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5). Only supported on DRM backend.</p><p>Example:</p>

<p>output HDMI-A-1 modeline 173.00 1920 2048 2248 2576 1080 1083 1088 1120 -hsync +vsync</p> <p><b>output</b> &lt;name&gt; position|pos &lt;X&gt; &lt;Y&gt;</p>
<p>Places the specified output at the specific position in the global coordinate space. The cursor may only be moved between immediately adjacent outputs. If scaling is active, it has to be considered when positioning. For example, if the scaling factor for the left output is 2, the relative position for the right output has to be divided by 2. The reference point is the top left corner so if you want the bottoms aligned this has to be considered as well.</p><p>Example:</p>

<p>output HDMI1 scale 2</p><p>output HDMI1 pos 0 1020 res 3200x1800</p>
<p>output eDP1 pos 1600 0 res 1920x1080</p> <p>Note that the left x-pos of eDP1 is 1600 = 3200/2 and the bottom y-pos is 1020 + (1800 / 2) = 1920 = 0 + 1920</p> <p><b>output</b> &lt;name&gt; scale &lt;factor&gt;</p>
<p>Scales the specified output by the specified scale <i>factor</i>. An integer is recommended, but fractional values are also supported. You may be better served by setting an integer scale factor and adjusting the font size of your applications to taste. HiDPI isn't supported with Xwayland clients (windows will blur). A fractional scale may be slightly adjusted to match requirements of the protocol.</p>
<p><b>output</b> &lt;name&gt; scale_filter linear|nearest|smart</p>
<p>Indicates how to scale application buffers that are rendered at a scale lower than the output's configured scale, such as lo-dpi applications on hi-dpi screens. Linear is smoother and blurrier, nearest (also known as nearest neighbor) is sharper and blockier. Setting &quot;smart&quot; will apply nearest scaling when the output has an integer scale factor, otherwise linear. The default is &quot;smart&quot;.</p>
<p><b>output</b> &lt;name&gt; subpixel rgb|bgr|vrgb|vbgr|none</p>
<p>Manually sets the subpixel hinting for the specified output. This value is usually auto-detected, but some displays may misreport their subpixel geometry. Using the correct subpixel hinting allows for sharper text. Incorrect values will result in blurrier text. When changing this via <b>swaymsg</b>, some applications may need to be restarted to use the new value.</p>
<p><b>output</b> &lt;name&gt; background|bg &lt;file&gt; &lt;mode&gt; [&lt;fallback_color&gt;]</p>
<p>Sets the wallpaper for the given output to the specified file, using the given scaling mode (one of &quot;stretch&quot;, &quot;fill&quot;, &quot;fit&quot;, &quot;center&quot;, &quot;tile&quot;). If the specified file cannot be accessed or if the image does not fill the entire output, a fallback color may be provided to cover the rest of the output. <i>fallback_color</i> should be specified as <i>#RRGGBB</i>. Alpha is not supported.</p>
<p><b>output</b> &lt;name&gt; background|bg &lt;color&gt; solid_color</p>
<p>Sets the background of the given output to the specified color. <i>color</i> should be specified as <i>#RRGGBB</i>. Alpha is not supported.</p>
<p><b>output</b> &lt;name&gt; transform &lt;transform&gt; [clockwise|anticlockwise]</p>
<p>Sets the background transform to the given value. Can be one of &quot;90&quot;, &quot;180&quot;, &quot;270&quot; for rotation; or &quot;flipped&quot;, &quot;flipped-90&quot;, &quot;flipped-180&quot;, &quot;flipped-270&quot; to apply a rotation and flip, or &quot;normal&quot; to apply no transform. The rotation is performed clockwise. If a single output is chosen and a rotation direction is specified (<i>clockwise</i> or <i>anticlockwise</i>) then the transform is added or subtracted from the current transform (this cannot be used directly in the configuration file).</p>
<p><b>output</b> &lt;name&gt; disable|enable</p>
<p>Enables or disables the specified output (all outputs are enabled by default).</p><p>As opposed to the <i>power</i> command, the output will lose its current workspace and windows.</p> <p><b>output</b> &lt;name&gt; toggle</p>
<p>Toggle the specified output.</p>
<p><b>output</b> &lt;name&gt; power on|off|toggle</p>
<p>Turns on or off the specified output.</p><p>As opposed to the <i>enable</i> and <i>disable</i> commands, the output keeps its current workspaces and windows.</p> <p><b>output</b> &lt;name&gt; dpms on|off|toggle</p>
<p>Deprecated. Alias for <i>power</i>.</p>
<p><b>output</b> &lt;name&gt; max_render_time off|&lt;msec&gt;</p>
<p>Controls when sway composites the output, as a positive number of milliseconds before the next display refresh. A smaller number leads to fresher composited frames and lower perceived input latency, but if set too low, sway may not finish compositing in time for display refresh, leading to delayed frames.</p><p>When set to off, sway composites immediately after display refresh, maximizing time available for compositing.</p>
<p>To adjust when applications are instructed to render, see <b>max_render_time</b> in <b>sway</b>(5).</p>
<p>To set this up for optimal latency:</p>
<dl> 
<dt>1.</dt> 
<dd>Launch some <i>full-screen</i> application that renders continuously, like <b>glxgears</b>.</dd> 
<dt>2.</dt> 
<dd>Start with <b>max_render_time 1</b>. Increment by <b>1</b> if you see frame drops.</dd>
</dl>
<p>This setting only has an effect on Wayland and DRM backends, as support for presentation timestamps and predicted output refresh rate is required.</p> <p><b>output</b> &lt;name&gt; adaptive_sync on|off|toggle</p>
<p>Enables or disables adaptive synchronization (often referred to as Variable Refresh Rate, or by the vendor-specific names FreeSync/G-Sync).</p><p>Adaptive sync allows clients to submit frames a little too late without having to wait a whole refresh period to display it on screen. Enabling adaptive sync can improve latency, but can cause flickering on some hardware.</p> <p><b>output</b> &lt;name&gt; render_bit_depth 6|8|10</p>
<p>Controls the maximum color channel bit depth at which frames are rendered; the default is currently 8 bits per channel.</p><p>Setting higher values will not have an effect if hardware and software lack support for such bit depths. Successfully increasing the render bit depth will not necessarily increase the bit depth of the frames sent to a display. An increased render bit depth may provide smoother rendering of gradients, and screenshots which can more precisely store the colors of programs which display high bit depth colors.</p>
<p>Warnings: this can break screenshot/screencast programs which have not been updated to work with different bit depths. This command is experimental, and may be removed or changed in the future.</p> <p><b>output</b> &lt;name&gt; color_profile [--device-primaries] gamma22|srgb</p>
<p>Sets the color profile for an output. The default is <i>gamma22</i>.</p><p><i>--device-primaries</i> will use the output's self-reported color primaries when available (e.g. from display EDID).</p>
<p>Not all renderers support this feature; currently it only works with the the Vulkan renderer. It is not compatible with HDR support features.</p> <p><b>output</b> &lt;name&gt; color_profile icc &lt;file&gt;</p>
<p>Sets the color profile for an output.</p><p>&lt;file&gt; should be a path to a display ICC profile.</p>
<p>Not all renderers support this feature; currently it only works with the the Vulkan renderer. Even where supported, the application of the color profile may be inaccurate.</p>
<p>This command is experimental, and may be removed or changed in the future. It may have no effect or produce unexpected output when used together with future HDR support features.</p> <p><b>output</b> &lt;name&gt; allow_tearing yes|no</p>
<p>Allows or disallows screen tearing as a result of immediate page flips, and an immediate presentation mode from a client. The default is that no screen tearing is allowed.</p><p>With immediate page flips, frames from the client are presented as soon as possible instead of synchronizing with the monitor's vblank interval (VSync).</p>
<p>It is recommended to set <b>max_render_time</b> to <b>off</b>. In that case a page flip happens as soon as a client updates. Otherwise, tearing will only happen if rendering takes longer than the configured milliseconds before the next display refresh.</p>
<p>To adjust whether tearing is allowed for specific applications, see <b>allow_tearing</b> in <b>sway</b>(5). Note that tearing will only be enabled when it's allowed for both the output and the application.</p>
<p>This setting only has effect when a window is fullscreen on the output.</p> <p><b>output</b> &lt;name&gt; hdr on|off|toggle</p>
<p>Enables or disables HDR (High Dynamic Range). HDR enables a larger color gamut and brightness range. HDR uses the BT2020 primaries and the PQ transfer function.</p><p>When HDR is enabled, <i>render_bit_depth</i> is implicitly set to 10 unless explicitly configured. Using a lower render bit depth may result in color banding artifacts.</p>
<p>HDR needs to be supported by the output and renderer to be enabled.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>sway-input</b>(5)</p>

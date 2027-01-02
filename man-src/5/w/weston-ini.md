---
title: "weston.ini(5)"
name: "weston-ini"
section: "5"
letter: "w"
url: "/docs/linux/man/5-weston-ini/"
description: "weston.ini – configuration file for Weston - a Wayland compositor"
---

<p>weston.ini – configuration file for <b>Weston</b> - a Wayland compositor</p> <h2>INTRODUCTION</h2>
<p><b>Weston</b> obtains configuration from its command line parameters and the configuration file described here.</p> <h2>DESCRIPTION</h2>
<p><b>Weston</b> uses a configuration file called <i>weston.ini</i> for its setup. The <i>weston.ini</i> configuration file is searched for in one of the following places when the server is started:</p>
 <pre><b>$XDG_CONFIG_HOME/weston.ini   </b>(if $XDG_CONFIG_HOME is set)
<b>$HOME/.config/weston.ini      </b>(if $HOME is set)
<b>weston/weston.ini in each</b>
<b>    $XDG_CONFIG_DIR           </b>(if $XDG_CONFIG_DIRS is set)
<b>/etc/xdg/weston/weston.ini    </b>(if $XDG_CONFIG_DIRS is not set)</pre> <p>where environment variable <b>$HOME</b> is the user's home directory, and <b>$XDG_CONFIG_HOME</b> is the user specific configuration directory, and <b>$XDG_CONFIG_DIRS</b> is a colon <b>':'</b> delimited listed of configuration base directories, such as <b>/etc/xdg-foo:/etc/xdg</b>.</p>
<p>The <i>weston.ini</i> file is composed of a number of sections which may be present in any order, or omitted to use default configuration values. Each section has the form:</p>
 <pre><b>[</b><i>SectionHeader</i><b>]</b>
Key1=Value1
Key2=Value2
    ...</pre> <p>The spaces are significant. Comment lines are ignored:</p>
 <pre><i>#comment</i></pre> <p>The section headers are:</p>
 <pre><b>core           </b>The core modules and options
<b>libinput       </b>Input device configuration
<b>shell          </b>Desktop customization
<b>launcher       </b>Add launcher to the panel
<b>output         </b>Output configuration
<b>input-method   </b>Onscreen keyboard input
<b>keyboard       </b>Keyboard layouts
<b>terminal       </b>Terminal application options
<b>xwayland       </b>XWayland options
<b>autolaunch     </b>Autolaunch options</pre> <p>Possible value types are string, signed and unsigned 32-bit integer, and boolean. Strings must not be quoted, do not support any escape sequences, and run till the end of the line. Integers can be given in decimal (e.g. 123), octal (e.g. 0173), and hexadecimal (e.g. 0x7b) form. Boolean values can be only 'true' or 'false'.</p> <h2>CORE SECTION</h2>
<p>The <b>core</b> section is used to select the startup compositor modules and general options.</p>
<dl> 
<dt><b>shell=</b><i>desktop</i></dt> 
<dd>specifies a shell to load (string). This can be used to load your own implemented shell or one with Weston as default. Available shells in the <i>/usr/lib/aarch64-linux-gnu/weston</i> directory are:</dd>
</dl>
 <pre><b>desktop</b>
<b>ivi</b>
<b>kiosk</b>
<b>lua</b></pre> <dl> 
<dt><b>xwayland=</b><i>true</i></dt> 
<dd>ask Weston to load the XWayland module (boolean).</dd> 
<dt><b>backend=</b><i>headless</i></dt> 
<dd>overrides defaults backend. Available backends are:</dd>
</dl>
 <pre><b>drm</b>
<b>headless</b>
<b>rdp</b>
<b>pipewire</b>
<b>vnc</b>
<b>wayland</b>
<b>x11</b></pre> <dl> 
<dt><b>repaint-window=</b><i>N</i></dt> 
<dd>Set the approximate length of the repaint window in milliseconds. The repaint window is used to control and reduce the output latency for clients. If the window is longer than the output refresh period, the repaint will be done immediately when the previous repaint finishes, not processing client requests in between. If the repaint window is too short, the compositor may miss the target vertical blank, increasing output latency. The default value is 7 milliseconds. The allowed range is from 1 to 1000 milliseconds, but the compositor will reduce large values to 1 millisecond less than the current refresh rate.</dd> 
<dt><b>idle-time=</b><i>seconds</i></dt> 
<dd>sets Weston's idle timeout in seconds. This idle timeout is the time after which Weston will enter an &quot;inactive&quot; mode and screen will fade to black. A value of 0 disables the timeout. <p><i>Important</i> : This option may also be set via Weston's '-i' command line option and will take precedence over the current .ini option. This means that if both weston.ini and command line define this idle-timeout time, the one specified in the command-line will be used. On the other hand, if none of these sets the value, default idle timeout will be set to 300 seconds.</p> </dd> 
<dt><b>require-input=</b><i>true</i></dt> 
<dd>require an input device for launch</dd> 
<dt><b>require-outputs=</b><i>any</i></dt> 
<dd>configures the behavior if Weston fails to configure and enable outputs. <p>Depending on the use-case, it may preferable to ensure that Weston only starts if it can enable all available outputs, or that it ignores failed outputs. The possible options are:</p> </dd>
</dl>
 <pre><b>all-found    </b>all available outputs must be enabled
<b>any          </b>start if any output could be enabled
<b>none         </b>start even if no output was enabled</pre> <dl> 
<dt><b>wait-for-debugger=</b><i>true</i></dt> 
<dd>Raises SIGSTOP before initializing the compositor. This allows the user to attach with a debugger and continue execution by sending SIGCONT. This is useful for debugging a crash on start-up when it would be inconvenient to launch weston directly from a debugger. Boolean, defaults to <b>false</b>. There is also a command line option to do the same.</dd> 
<dt><b>remoting=</b><i>remoting-plugin.so</i></dt> 
<dd>specifies a plugin for remote output to load (string). This can be used to load your own implemented remoting plugin or one with Weston as default. Available remoting plugins in the <i>__libweston_modules_dir__</i> directory are:</dd>
</dl>
 <pre><b>remoting-plugin.so</b></pre> <dl> 
<dt><b>renderer=</b><i>auto</i></dt> 
<dd>Selects a renderer to use for internal composition when required, or <b>auto</b> to select the most appropriate renderer. Available renderers are:</dd>
</dl>
 <pre><b>auto</b>
<b>gl</b>
<b>noop</b>
<b>pixman</b></pre><p>Not all backends support all renderers.</p><dl> 
<dt><b>use-pixman=</b><i>true</i></dt> 
<dd>Deprecated in favour of the <b>renderer=</b> option. Enables pixman-based rendering for all outputs on backends that support it. Boolean, defaults to <b>false</b>. There is also a command line option to do the same.</dd> 
<dt><b>color-management=</b><i>true</i></dt> 
<dd>Enables color management and requires using GL-renderer. Boolean, defaults to <b>false</b>. <p><i>TENTATIVE, EXPERIMENTAL, WORK IN PROGRESS:</i> Color management enables the use of ICC files to describe monitor color behavior, Wayland protocol extensions for clients to describe their color spaces and perform monitor profiling, and tone mapping required to enable HDR video modes. This extended functionality comes at the cost of heavier image processing and sometimes a loss of some hardware off-loading features like composite-bypass.</p> </dd> 
<dt><b>output-decorations=</b><i>true</i></dt> 
<dd>For headless-backend with GL-renderer only: draws output window decorations, similar to what wayland-backend does for floating output windows. Boolean, defaults to <b>false</b>. These decorations cannot normally be screenshot. This option is useful for the Weston test suite only.</dd> 
<dt><b>output-straight-alpha=</b><i>true</i></dt> 
<dd>Require straight alpha framebuffers from renderers for outputs. Only supported by the headless backend. Boolean, defaults to <b>false</b>.</dd> 
<dt><b>placeholder-color=</b><i>0xRRGGBB</i></dt> 
<dd>sets the color of the placeholder (unsigned integer). The hexadecimal digit pairs are in order red, green, and blue. This placeholder is used for content-protection or when we're not able to lift a surface/view in a HW plane, but we require direct scan-out of buffers. Defaults to 0x660000 (red grenadier).</dd>
</dl> <h2>LIBINPUT SECTION</h2>
<p>The <b>libinput</b> section is used to configure input devices when using the libinput input device backend. The defaults are determined by libinput and vary according to what is most sensible for any given device.</p>
<p>Available configuration are:</p>
<dl> 
<dt><b>enable-tap=</b><i>false</i></dt> 
<dd>Enables tap to click on touchpad devices.</dd> 
<dt><b>tap-and-drag=</b><i>false</i></dt> 
<dd>For touchpad devices with <b>enable-tap</b> enabled. If the user taps, then taps a second time, this time holding, the virtual mouse button stays down for as long as the user keeps their finger on the touchpad, allowing the user to click and drag with taps alone.</dd> 
<dt><b>tap-and-drag-lock=</b><i>false</i></dt> 
<dd>For touchpad devices with <b>enable-tap</b> and <b>tap-and-drag</b> enabled. In the middle of a tap-and-drag, if the user releases the touchpad for less than a certain number of milliseconds, then touches it again, the virtual mouse button will remain pressed and the drag can continue.</dd> 
<dt><b>disable-while-typing=</b><i>true</i></dt> 
<dd>For devices that may be accidentally triggered while typing on the keyboard, causing a disruption of the typing. Disables them while the keyboard is in use.</dd> 
<dt><b>middle-button-emulation=</b><i>false</i></dt> 
<dd>For pointer devices with left and right buttons, but no middle button. When enabled, a middle button event is emitted when the left and right buttons are pressed simultaneously.</dd> 
<dt><b>left-handed=</b><i>false</i></dt> 
<dd>Configures the device for use by left-handed people. Exactly what this option does depends on the device. For pointers with left and right buttons, the buttons are swapped. On tablets, the tablet is logically turned upside down, because it will be physically turned upside down.</dd> 
<dt><b>rotation=</b><i>n</i></dt> 
<dd>Changes the direction of the logical north, rotating it <i>n</i> degrees clockwise away from the default orientation, where <i>n</i> is a whole number between 0 and 359 inclusive. Needed for trackballs, mainly. Allows the user to orient the trackball sideways, for example.</dd> 
<dt><b>accel-profile=</b><i>{flat,adaptive}</i></dt> 
<dd>Set the pointer acceleration profile. The pointer's screen speed is proportional to the physical speed with a certain constant of proportionality. Call that constant alpha. <i>flat</i> keeps alpha fixed. See <b>accel-speed</b>. <i>adaptive</i> causes alpha to increase with physical speed, giving the user more control when the speed is slow, and more reach when the speed is high. <i>adaptive</i> is the default.</dd> 
<dt><b>accel-speed=</b><i>v</i></dt> 
<dd>If <b>accel-profile</b> is set to <i>flat</i>, it simply sets the value of alpha. If <b>accel-profile</b> is set to <i>adaptive</i>, the effect is more complicated, but generally speaking, it will change the pointer's speed. <i>v</i> is normalised and must lie in the range [-1, 1]. The exact mapping between <i>v</i> and alpha is hardware-dependent, but higher values cause higher cursor speeds.</dd> 
<dt><b>natural-scroll=</b><i>false</i></dt> 
<dd>Enables natural scrolling, mimicking the behaviour of touchscreen scrolling. That is, if the wheel, finger, or fingers are moved down, the surface is scrolled up instead of down, as if the finger, or fingers were in contact with the surface being scrolled.</dd> 
<dt><b>scroll-method=</b><i>{two-finger,edge,button,none}</i></dt> 
<dd>Sets the scroll method. <i>two-finger</i> scrolls with two fingers on a touchpad. <i>edge</i> scrolls with one finger on the right edge of a touchpad. <i>button</i> scrolls when the pointer is moved while a certain button is pressed. See <b>scroll-button</b>. <i>none</i> disables scrolling altogether.</dd> 
<dt><b>scroll-button=</b><i>{BTN_LEFT,BTN_RIGHT,BTN_MIDDLE,...}</i></dt> 
<dd>For devices with <b>scroll-method</b> set to <i>button</i>. Specifies the button that will trigger scrolling. See /usr/include/linux/input-event-codes.h for the complete list of possible values.</dd> 
<dt><b>disable-input=</b><i>false</i></dt> 
<dd>Ignore all libinput-based input devices.</dd> 
<dt><b>touchscreen_calibrator=</b><i>true</i></dt> 
<dd>Advertise the touchscreen calibrator interface to all clients. This is a potential denial-of-service attack vector, so it should only be enabled on trusted userspace. Boolean, defaults to <b>false</b>. <p>The interface is required for running touchscreen calibrator applications. It provides the application raw touch events, bypassing the normal touch handling. It also allows the application to upload a new calibration into the compositor.</p> <p>Even though this option is listed in the libinput section, it does affect all Weston configurations regardless of the used backend. If the backend does not use libinput, the interface can still be advertised, but it will not list any devices.</p> </dd> 
<dt><b>calibration_helper=</b><i>/bin/echo</i></dt> 
<dd>An optional calibration helper program to permanently save a new touchscreen calibration. String, defaults to unset. <p>The given program will be executed with seven arguments when a calibrator application requests the server to take a new calibration matrix into use. The program is executed synchronously and will therefore block Weston for its duration. If the program exit status is non-zero, Weston will not apply the new calibration. If the helper is unset or the program exit status is zero, Weston will use the new calibration immediately.</p> <p>The program is invoked as:</p> </dd>
</dl>
 <pre><i>calibration_helper syspath m1 m2 m3 m4 m5 m6</i></pre> <dl> 
 
<dd>where <i>syspath</i> is the udev sys path for the device and <i>m1</i> through <i>m6</i> are the calibration matrix elements in libinput's <b>LIBINPUT_CALIBRATION_MATRIX</b> udev property format. The sys path is an absolute path and starts with the sys mount point.</dd>
</dl> <h2>SHELL SECTION</h2>
<p>The <b>shell</b> section is used to customize the compositor. Some keys may not be handled by different shell plugins.</p>
<p>The entries that can appear in this section are:</p>
<dl> 
<dt><b>client=</b><i>/usr/libexec/weston-desktop-shell</i></dt> 
<dd>specifies the path for the shell client to run. It is possible to pass arguments and environment variables to the program, for example, 'ENVFOO=bar ENVBAR=baz /path/to/program --arg anotherarg', with entries that are space-separated but with no support for quoting. If no client was specified then <i>weston-desktop-shell</i> is launched (string).</dd> 
<dt><b>background-image=</b><i>file</i></dt> 
<dd>sets the path for the background image file (string).</dd> 
<dt><b>background-type=</b><i>tile</i></dt> 
<dd>determines how the background image is drawn (string). Can be <b>centered</b>, <b>scale</b>, <b>scale-crop</b>, <b>scale-fit</b> or <b>tile</b> (default). Centered shows the image once centered. If the image is smaller than the output, the rest of the surface will be in background color. If the image size does fit the output it will be cropped left and right, or top and bottom. Scale means scaled to fit the output precisely, not preserving aspect ratio. Scale-crop preserves aspect ratio, scales the background image just big enough to cover the output, and centers it. The image ends up cropped from left and right, or top and bottom, if the aspect ratio does not match the output. Scale-fit is similar to scale-crop but it fits to the output so the image does not get cropped. Tile repeats the background image to fill the output.</dd> 
<dt><b>background-color=</b><i>0xRRGGBB</i></dt> 
<dd>sets the color of the background (unsigned integer). The hexadecimal digit pairs are in order red, green, and blue. To maintain backward compatibility, 0xAARRGGBB format values are allowed, but AA is ignored and the background is always solid. Since a background color of 0 means no background color, a black background can be specified as <b>0xff000000</b>.</dd> 
<dt><b>clock-format=</b><i>format</i></dt> 
<dd>sets the panel clock format (string). Can be <b>none</b>, <b>minutes</b>, <b>seconds</b>, <b>minutes-24h</b>, <b>seconds-24h</b>. By default, minutes format is used.</dd> 
<dt><b>panel-color=</b><i>0xAARRGGBB</i></dt> 
<dd>sets the color of the panel (unsigned integer). The hexadecimal digit pairs are in order transparency, red, green, and blue. Examples:</dd>
</dl>
 <pre><b>0xffff0000    </b>Red
<b>0xff00ff00    </b>Green
<b>0xff0000ff    </b>Blue
<b>0x00ffffff    </b>Fully transparent</pre> <dl> 
<dt><b>panel-position=</b><i>top</i></dt> 
<dd>sets the position of the panel (string). Can be <b>top,</b> <b>bottom,</b> <b>left,</b> <b>right,</b> <b>none.</b></dd> 
<dt><b>locking=</b><i>true</i></dt> 
<dd>enables screen locking (boolean).</dd> 
<dt><b>animation=</b><i>zoom</i></dt> 
<dd>sets the effect used for opening new windows (string). Can be <b>zoom,</b> <b>fade,</b> <b>none.</b> By default, no animation is used.</dd> 
<dt><b>close-animation=</b><i>fade</i></dt> 
<dd>sets the effect used when closing windows (string). Can be <b>fade,</b> <b>none.</b> By default, the fade animation is used.</dd> 
<dt><b>startup-animation=</b><i>fade</i></dt> 
<dd>sets the effect used by desktop-shell when starting up (string). Can be <b>fade,</b> <b>none.</b> By default, the fade animation is used.</dd> 
<dt><b>focus-animation=</b><i>dim-layer</i></dt> 
<dd>sets the effect used with the focused and unfocused windows. Can be <b>dim-layer,</b> <b>none.</b> By default, no animation is used.</dd> 
<dt><b>allow-zap=</b><i>true</i></dt> 
<dd>whether the shell should quit when the Ctrl-Alt-Backspace key combination is pressed</dd> 
<dt><b>disallow-output-changed-move=</b><i>false</i></dt> 
<dd>whether the shell should move client's window to a different/another output than the one assigned initially and is no longer available/enabled/plugged in.</dd> 
<dt><b>binding-modifier=</b><i>ctrl</i></dt> 
<dd>sets the modifier key used for common bindings (string), such as moving surfaces, resizing, rotating, switching, closing and setting the transparency for windows, controlling the backlight and zooming the desktop. See <b>weston-bindings</b>(7). Possible values: none, ctrl, alt, super (default)</dd> 
<dt><b>cursor-theme=</b><i>theme</i></dt> 
<dd>sets the cursor theme (string).</dd> 
<dt><b>cursor-size=</b><i>24</i></dt> 
<dd>sets the cursor size (unsigned integer).</dd> 
<dt><b>lua-script=</b><i>script</i></dt> 
<dd>sets the Lua script which will be interpreted and executed when starting the lua-shell. Path can be either absolute or relative using the current working directory.</dd>
</dl> <h2>LAUNCHER SECTION</h2>
<p>There can be multiple launcher sections, one for each launcher.</p>
<dl> 
<dt><b>icon=</b><i>icon</i></dt> 
<dd>sets the path to icon image (string). Svg images are not currently supported.</dd> 
<dt><b>displayname=</b><i>displayname</i></dt> 
<dd>sets the display name of the launcher that appears in the tooltip.</dd> 
<dt><b>path=</b><i>program</i></dt> 
<dd>sets the path to the program that is run by clicking on this launcher (string). It is possible to pass arguments and environment variables to the program. For example: <pre>path=GDK_BACKEND=wayland gnome-terminal --full-screen
    </pre> </dd>
</dl> <h2>OUTPUT SECTION</h2>
<p>There can be multiple output sections, each corresponding to one output. It is currently only recognized by the drm and x11 backends.</p>
<dl> 
<dt><b>name=</b><i>name</i></dt> 
<dd>sets a name for the output (string). The backend uses the name to identify the output. All X11 output names start with a letter X. All Wayland output names start with the letters WL. Examples of usage:</dd>
</dl>
 <pre><b>LVDS1    </b>DRM backend, Laptop internal panel no.1
<b>VGA1     </b>DRM backend, VGA connector no.1
<b>X1       </b>X11 backend, X window no.1
<b>WL1      </b>Wayland backend, Wayland window no.1</pre> <dl> 
 
<dd>See <b>weston-drm(7)</b> for more details.</dd>
</dl>
<dl> 
<dt><b>mode=</b><i>mode</i></dt> 
<dd>sets the output mode (string). The mode parameter is handled differently depending on the backend. On the X11 backend, it just sets the WIDTHxHEIGHT of the weston window. The DRM backend accepts different modes, along with an option of a modeline string. <p>See <b>weston-drm(7)</b> for examples of modes-formats supported by DRM backend.</p> </dd> 
<dt><b>transform=</b><i>normal</i></dt> 
<dd>How you have rotated your monitor from its normal orientation (string). The transform key can be one of the following 8 strings:</dd>
</dl>
 <pre><b>normal               </b>Normal output.
<b>rotate-90            </b>90 degrees clockwise.
<b>rotate-180           </b>Upside down.
<b>rotate-270           </b>90 degrees counter clockwise.
<b>flipped              </b>Horizontally flipped
<b>flipped-rotate-90    </b>Flipped and 90 degrees clockwise
<b>flipped-rotate-180   </b>Flipped and upside down
<b>flipped-rotate-270   </b>Flipped and 90 degrees counter clockwise</pre> <dl> 
<dt><b>scale=</b><i>factor</i></dt> 
<dd>The scaling multiplier applied to the entire output, in support of high resolution (&quot;HiDPI&quot; or &quot;retina&quot;) displays, that roughly corresponds to the pixel ratio of the display's physical resolution to the logical resolution. Applications that do not support high resolution displays typically appear tiny and unreadable. Weston will scale the output of such applications by this multiplier, to make them readable. Applications that do support their own output scaling can draw their content in high resolution, in which case they avoid compositor scaling. Weston will not scale the output of such applications, and they are not affected by this multiplier.</dd>
<dd>An integer, 1 by default, typically configured as 2 or higher when needed, denoting the scaling multiplier for the output.</dd></dl>
<dl> 
<dt><b>icc_profile=</b><i>file</i></dt> 
<dd>If option <b>color-management</b> is true, load the given ICC file as the output color profile. This works only on DRM, headless, wayland, and x11 backends, and for remoting and pipewire outputs.</dd> 
<dt><b>color-profile=</b><i>name</i></dt> 
<dd>Color profiles describe how the display is assumed to behave. Knowing the display color behavior, Weston can adapt window contents to produce the presumed appearance. The option <b>color-management</b> must be set to true for this to work. This works only on DRM, headless, wayland, and x11 backends, and for remoting and pipewire outputs. If <b>icc_profile</b> is also set, that is used instead. <p>This key creates a parametric profile to be used as the output color profile. The profile can be created from parameters recorded in a <b>color-profile</b> section by referring to it by its <b>name</b> value. Alternatively this key can use one of the special profile names that contain a colon (:).</p> <p>The default is <b>color-profile=auto:</b>.</p> <p>The following special names are accepted:</p> </dd>
</dl> <dl> 
<dt><b>srgb:</b></dt> 
<dd>Creates a parametric sRGB color profile (gamma 2.2).</dd> 
<dt><b>auto:</b><i>[flags...]</i></dt> 
<dd>Creates an automatic parametric color profile.</dd>
<dd>Automatic parametric color profiles are created based on the <b>eotf-mode</b> and <b>colorimetry-mode</b> configuration keys of the respective <b>output</b> section, and optionally using the monitor reported EDID (DRM-backend only). Multiple flags must be separated by whitespace. The available flags are:</dd></dl> <dl> 
<dt><b>edid-primaries</b></dt> 
<dd>Get primaries and white point from EDID if <b>colorimetry-mode</b> is <b>default</b>. Ignored if EDID does not provide all of them.  </dd> 
<dt><b>edid-tf</b></dt> 
<dd>Get transfer function from EDID if <b>eoft-mode</b> is <b>sdr</b> or <b>hdr-gamma</b>. The transfer function is the power-law curve with the EDID indicated exponent.  </dd> 
<dt><b>edid-dr</b></dt> 
<dd>Get dynamic range information from EDID if <b>eotf-mode</b> is <b>st2084</b>.</dd>
<dd>Examples:</dd></dl> <pre><b>color-profile=srgb:</b>
<b>color-profile=auto:</b>
<b>color-profile=auto:edid-tf edid-dr</b>
<b>color-profile=auto: edid-primaries</b>
<b>color-profile=my-awesome-display</b>
</pre> 
<dl> 
 
<dd>The last example causes Weston to read the <b>color-profile</b> section that has <b>name=my-awesome-display</b>.  </dd> 
 
<dd>Notably, setting  </dd>
</dl> <pre><b>eotf-mode=sdr</b>
<b>colorimetry-mode=default</b>
<b>color-profile=auto:</b>
</pre> <dl> 
 
<dd>produces the same color profile as <b>color-profile=srgb:</b>.</dd>
</dl>
<dl> 
<dt><b>color-effect=</b><i>name</i></dt> 
<dd>Use the given color effect for the output. For now we only provide color effects for color vision deficiencies (CVD). Only works when option <b>color-management</b> is false. <p>The effect can be one of the following strings:</p> </dd>
</dl> <dl> 
<dt><b>inversion</b></dt> 
<dd>color inversion, i.e. the RGB complement</dd> 
<dt><b>grayscale</b></dt> 
<dd>convert colors to shades of gray</dd> 
<dt><b>deuteranopia</b></dt> 
<dd>color correction (not simulation) for deuteranopia</dd> 
<dt><b>protanopia</b></dt> 
<dd>color correction (not simulation) for protanopia</dd> 
<dt><b>tritanopia</b></dt> 
<dd>color correction (not simulation) for tritanopia</dd>
</dl> <dl> 
<dt><b>seat=</b><i>name</i></dt> 
<dd>The logical seat name that this output should be associated with. If this is set then the seat's input will be confined to the output that has the seat set on it. The expectation is that this functionality will be used in a multiheaded environment with a single compositor for multiple output and input configurations. The default seat is called &quot;default&quot; and will always be present. This seat can be constrained like any other.</dd> 
<dt><b>allow_hdcp=</b><i>true</i></dt> 
<dd>Allows HDCP support for this output. If set to true, HDCP can be tried for the content-protection, provided by the backends, on this output. By default, HDCP support is always allowed for an output. The content-protection can actually be realized, only if the hardware (source and sink) support HDCP, and the backend has the implementation of content-protection protocol. Currently, HDCP is supported by drm-backend.</dd> 
<dt><b>content-type=</b><i>content_type</i></dt> 
<dd>The type of the content being primarily displayed to this output. Can be &quot;no data&quot; (default), &quot;graphics&quot;, &quot;photo&quot;, &quot;cinema&quot; or &quot;game&quot;.</dd> 
<dt><b>app-ids=</b><i>app-id[,app_id]*</i></dt> 
<dd>A comma separated list of the IDs of applications to place on this output. These IDs should match the application IDs as set with the xdg_shell.set_app_id request. Currently, this option is supported by kiosk-shell.</dd> 
<dt><b>colorimetry-mode=</b><i>default</i></dt> 
<dd>Sets the colorimetry mode on the output. The colorimetry mode together with the EOTF mode below define the color encoding used in the video signal. The colorimetry mode is used for choosing between the default sink defined colorimetry (intended to be described by EDID), and standardised other encodings that support wide color gamut (WCG). <p>The display driver, the graphics card, and the video sink (monitor) need to support the chosen mode, otherwise the result is undefined or fails.</p> <p>The mode can be one of the following strings:</p> </dd>
</dl>
 <pre><b>default              </b>default (RGB) colorimetry, video sink dependant
<b>bt2020cycc           </b>Rec. ITU-R BT.2020 constant luminance YCbCr
<b>bt2020ycc            </b>Rec. ITU-R BT.2020 non-constant luminance YCbCr
<b>bt2020rgb            </b>Rec. ITU-R BT.2020 RGB
<b>p3d65                </b>SMPTE ST 2113 DCI-P3 RGB D65
<b>p3dci                </b>SMPTE ST 2113 DCI-P3 RGB Theater
<b>ictcp                </b>Rec. ITU-R BT.2100 ICtCp</pre> <dl> 
 
<dd>Defaults to <b>default</b>. Non-default modes require <b>color-management=true</b>. <p>Note: The operating system might not honor the choice between RGB and YCbCr, that may be picked by a Linux display driver automatically.</p> </dd>
</dl>
<dl> 
<dt><b>eotf-mode=</b><i>sdr</i></dt> 
<dd>Sets the EOTF mode on the output. This is used for choosing between standard dynamic range (SDR) mode and the various high dynamic range (HDR) modes. The display driver, the graphics card, and the video sink (monitor) need to support the chosen mode, otherwise the result is undefined. The mode can be one of the following strings:</dd>
</dl>
 <pre><b>sdr                  </b>traditional gamma, SDR
<b>hdr-gamma            </b>traditional gamma, HDR
<b>st2084               </b>SMPTE ST 2084, a.k.a Perceptual Quantizer
<b>hlg                  </b>Hybrid Log-Gamma (ITU-R BT.2100)</pre> <dl> 
 
<dd>Defaults to <b>sdr</b>. Non-SDR modes require <b>color-management=true</b>.</dd>
</dl>
<dl> 
<dt><b>mirror-of=</b><i>ouput_name</i></dt> 
<dd>Makes the remote output overlap (mirror) the native output identified by the mirror-of value. This is useful for sharing or mirroring a native DRM output. The output mirroring the DRM native one, will inherit the same video modeline as the DRM native one, including the refresh rate and scale of the native output. Note that depending on the remote backend, automatic output resize will be disabled when mirroring is in effect. Mirroring a DRM native output to another DRM native output is yet not supported, being intended only for remote outputs. <p>NOTE: The native outputs created by the DRM backend using the 'clone-of' are for cloning the outputs, and not sharing or mirroring. See also <b>weston-drm(7).</b></p> </dd> 
<dt><b>vrr-mode=</b><i>mode</i></dt> 
<dd>Sets the variable refresh rate mode of the display. The mode can be one of the following strings:</dd>
</dl>
 <pre><b>none                 </b>variable refresh rate is disabled
<b>game                 </b>game variable refresh rate</pre> <dl> 
 
<dd>Defaults to &quot;none&quot;.</dd>
</dl>
<dl> 
<dt><b>underscan=</b><i>type</i></dt> 
<dd>Some displays will scale up the signal they receive, spilling some framebuffer content off the edges of the display. This is a throw-back to the days of analog CRTs and broadcast video with auxiliary signals that could sometimes appear in the visible region of the screen. Receivers would apply an arbitrary scale factor to all content to hide the auxiliary signal outside the borders of the screen. Some modern displays still use overscan, with no way to defeat it, causing the edges of weston's content to be outside of the display's viewable area. <p>This option, if supported by the driver, will tell the driver to scale down the content to compensate for the display's overscan. The amount of overscan a display uses is not queryable, and must be manually compensated for using the border values in <b>underscan-hborder</b> and <b>underscan-vborder</b>.</p> <p>The type may be one of the following:</p> </dd>
</dl>
 <dl> 
<dt><b>off</b></dt> 
<dd>underscan is disabled</dd> 
<dt><b>on</b></dt> 
<dd>underscan is enabled</dd> 
<dt><b>auto</b></dt> 
<dd>the display driver may enable underscan</dd>
<dd>Defaults to <b>off</b></dd></dl>
<dl> 
<dt><b>underscan-hborder=</b><i>pixels</i></dt> 
<dd>Sets the width, in pixels, of the horizontal borders to be used on the left and right edges of the screen if underscan is enabled. Default is 0.</dd> 
<dt><b>underscan-vborder=</b><i>pixels</i></dt> 
<dd>Sets the height, in pixels, of the vertical borders to be used on top and bottom edges of the screen if underscan is enabled. Default is 0.</dd> 
<dt><b>color-format=</b><i>format</i></dt> 
<dd>Forces a specific color-format to be generated by the display driver.</dd>
</dl>
 <pre><b>auto              </b>auto - driver-dependant color format (usually fallback to RGB)
<b>rgb               </b>RGB color format
<b>yuv444            </b>YUV color format with no subsampling
<b>yuv422            </b>YUV color format with 4:2:2 subsampling
<b>yuv420            </b>YUV color format with 4:2:0 subsampling</pre> <dl> 
 
<dd>Defaults to &quot;auto&quot;. In case the color format specified is not found it fallbacks to &quot;auto&quot;. Note that this is dependant both on the supported color formats by display driver and on the color formats supported the sink/output. Weston will print out the supported color formats which could be used on a particular output.</dd>
</dl> <h2>INPUT-METHOD SECTION</h2>
<dl> 
<dt><b>path=</b><i>/usr/libexec/weston-keyboard</i></dt> 
<dd>sets the path of the on screen keyboard input method (string). It is possible to pass arguments and environment variables to the program, for example, 'ENVFOO=bar ENVBAR=baz /path/to/program --arg anotherarg', with entries that are space-separated but with no support for quoting.  </dd> 
<dt><b>overlay-keyboard=</b><i>false</i></dt> 
<dd>sets weston-keyboard as overlay panel.</dd>
</dl> <h2>KEYBOARD SECTION</h2>
<p>This section contains the following keys:</p>
<dl> 
<dt><b>keymap_rules=</b><i>evdev</i></dt> 
<dd>sets the keymap rules file (string). Used to map layout and model to input device.</dd> 
<dt><b>keymap_model=</b><i>pc105</i></dt> 
<dd>sets the keymap model (string). See the Models section in <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7).</b></dd> 
<dt><b>keymap_layout=</b><i>us,de,gb</i></dt> 
<dd>sets the comma separated list of keyboard layout codes (string). See the Layouts section in <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7).</b></dd> 
<dt><b>keymap_variant=</b><i>euro,,intl</i></dt> 
<dd>sets the comma separated list of keyboard layout variants (string). The number of variants must be the same as the number of layouts above. See the Layouts section in <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7).</b></dd> 
<dt><b>keymap_options=</b><i>grp:alt_shift_toggle,grp_led:scroll</i></dt> 
<dd>sets the keymap options (string). See the Options section in <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a>(7).</b></dd> 
<dt><b>repeat-rate=</b><i>40</i></dt> 
<dd>sets the rate of repeating keys in characters per second (unsigned integer)</dd> 
<dt><b>repeat-delay=</b><i>400</i></dt> 
<dd>sets the delay in milliseconds since key down until repeating starts (unsigned integer)</dd> 
<dt><b>numlock-on=</b><i>false</i></dt> 
<dd>sets the default state of the numlock on weston startup for the backends which support it.</dd> 
<dt><b>vt-switching=</b><i>true</i></dt> 
<dd>Whether to allow the use of Ctrl+Alt+Fn key combinations to switch away from the compositor's virtual console.</dd>
</dl> <h2>TERMINAL SECTION</h2>
<p>Contains settings for the weston terminal application (weston-terminal). It allows to customize the font and shell of the command line interface.</p>
<dl> 
<dt><b>font=</b><i>DejaVu Sans Mono</i></dt> 
<dd>sets the font of the terminal (string). For a good experience it is recommended to use monospace fonts. In case the font is not found, the default one is used.</dd> 
<dt><b>font-size=</b><i>14</i></dt> 
<dd>sets the size of the terminal font (unsigned integer).</dd> 
<dt><b>term=</b><i>xterm-256color</i></dt> 
<dd>The terminal shell (string). Sets the $TERM variable.</dd>
</dl> <h2>XWAYLAND SECTION</h2>
<dl> 
<dt><b>path=</b><i>/usr/bin/Xwayland</i></dt> 
<dd>sets the path to the xserver to run (string).</dd>
</dl> <h2>AUTOLAUNCH SECTION</h2>
<dl> 
<dt><b>path=</b><i>/usr/bin/echo</i></dt> 
<dd>Path to an executable file to run after startup. This file is executed in parallel to Weston, so it does not have to immediately exit. Defaults to empty.</dd> 
<dt><b>watch=</b><i>false</i></dt> 
<dd>If set to true, quit Weston after the auto-launched executable exits. Set to false by default.</dd>
</dl> <h2>COLOR-PROFILE SECTION</h2>
<p>Each <b>color-profile</b> section records one set of basic display color characterisation parameters. Some parameters are collected into groups. Each group must be given either fully or not at all. A usable section must contain at least the signaling primaries (<b>Signaling primaries group</b> or <b>prim_named</b>) and the transfer function (<b>tf_named</b> or <b>tf_power</b>).</p>
<p>Each section must be named with <b>name</b> key by which it can be referenced from other sections. A <b>color-profile</b> section is just a collection of parameter values and does nothing on its own. It has an effect only when referenced from elsewhere.</p>
<p>See <b>output</b> section key <b>color-profile</b>.</p>
<dl> 
<dt><b>name=</b><i>name</i></dt> 
<dd>An arbitrary name for this section. You can choose any name you want as long as it does not contain the colon (<b>:</b>) character. Names with at least one colon are reserved.</dd> 
<dt><b>prim_named=</b><i>name</i></dt> 
<dd>A standardised set of primaries and white point for signaling. The following names are recognized:</dd>
</dl> <dl> 
<dt><b>srgb</b></dt> 
<dd>sRGB (IEC 61966-2-1) and ITU-R BT.709</dd> 
<dt><b>pal_m</b></dt> 
<dd>PAL-M (ITU-R BT.470-6)</dd> 
<dt><b>pal</b></dt> 
<dd>PAL (ITU-R BT.470-6), ITU-R BT.601-7 625-line</dd> 
<dt><b>ntsc</b></dt> 
<dd>NTSC (SMPTE 170M-2004), ITU-R BT.601-7 525-line</dd> 
<dt><b>generic_film</b></dt> 
<dd>generic film with color filters using Illuminant C (ITU-T H.273)</dd> 
<dt><b>bt2020</b></dt> 
<dd>ITU-R BT.2020 and BT.2100</dd> 
<dt><b>cie1931_xyz</b></dt> 
<dd>CIE 1931 XYZ (ITU-T H.273)</dd> 
<dt><b>dci_p3</b></dt> 
<dd>DCI P3 (SMPTE RP 431-2)</dd> 
<dt><b>display_p3</b></dt> 
<dd>Apple Display P3, SMPTE EG 432-1</dd> 
<dt><b>adobe_rgb</b></dt> 
<dd>Adobe RGB (ISO 12640)</dd>
<dd>Mutually exclusive with the <b>Signaling primaries group</b> with which one can define custom primaries and white point.</dd></dl>
<dl> 
<dt><b>target_named=</b><i>name</i></dt> 
<dd>A standardised set of primaries and white point for the targeted color volume. The same set of names are recognized as for <b>prim_named</b>.</dd>
<dd>Mutually exclusive with the <b>Target primaries group</b> with which one can define custom primaries and white point.</dd></dl>
<dl> 
<dt><b>tf_named=</b><i>name</i></dt> 
<dd>A standard transfer function or characteristic. The following names are recognized:</dd>
</dl>
 <dl> 
<dt><b>bt1886</b></dt> 
<dd>Rec. ITU-R BT.1886 display transfer characteristic. Defaults to min_lum=0.01. ref_lum=100, max_lum=100.</dd> 
<dt><b>gamma22</b></dt> 
<dd>Assumed display gamma 2.2 transfer function. An sRGB display (IEC 61966-2-1) uses this transfer function.</dd> 
<dt><b>gamma28</b></dt> 
<dd>Assumed display gamma 2.8 transfer function.</dd> 
<dt><b>st240</b></dt> 
<dd>SMPTE ST 240 (1999)</dd> 
<dt><b>st428</b></dt> 
<dd>SMPTE ST 428-1 (2019)</dd> 
<dt><b>st2084</b></dt> 
<dd>SMPTE ST 2084 Perceptual Quantizer (PQ) transfer characteristic. Defaults to min_lum=0.005, ref_lum=203.</dd> 
<dt><b>linear</b></dt> 
<dd>Linear transfer function defined over all real numbers. Normalised electrical values are equal the normalised optical values.</dd> 
<dt><b>log100</b></dt> 
<dd>Logarithmic transfer characteristic (100:1 range).</dd> 
<dt><b>log316</b></dt> 
<dd>Logarithmic transfer characteristic (100 * Sqrt(10) : 1 range).</dd> 
<dt><b>xvycc</b></dt> 
<dd>IEC 61966-2-4</dd> 
<dt><b>hlg</b></dt> 
<dd>Rec. ITU-R BT.2100 HLG transfer characteristic. Defaults to min_lum=0.005, ref_lum=203, max_lum=1000.</dd>
<dd>Unless otherwise stated above, the default signaling luminance values are min_lum=0.2, ref_lum=80, max_lum=80. See <b>Signaling luminances group</b>.</dd> 
 
<dd>Mutually exclusive with <b>tf_power.</b></dd></dl>
<dl> 
<dt><b>tf_power=</b><i>E</i></dt> 
<dd>Mutually exclusive with <b>tf_named.</b> Set the transfer function as the power-law curve with the given exponent <i>E</i>, a real number in the range [1.0, 10.0]. Defaults to min_lum=0.2, ref_lum=80, max_lum=80.</dd> 
<dt><b>max_fall=</b><i>L</i></dt> 
<dd>Display's desired maximum frame-average light level <i>L</i> cd/m². Undefined when not set.</dd> 
<dt><b>max_cll=</b><i>L</i></dt> 
<dd>Display's maximum content light level <i>L</i> cd/m². Undefined when not set.</dd>
</dl> <h3>Signaling primaries group</h3>
<dl> 
<dt><b>prim_red=</b><i>x y</i></dt> 
 
<dt><b>prim_green=</b><i>x y</i></dt> 
 
<dt><b>prim_blue=</b><i>x y</i></dt> 
 
<dt><b>prim_white=</b><i>x y</i></dt> 
<dd>The signaling primaries group defines the primaries and the white point used for encoding tristimulus into RGB values, also known as the primary color volume. The <i>x</i> and <i>y</i> are the CIE 1931 2-degree observer chromaticity coordinates. The values must be in the range [-1.0, 2.0]. <p>For an easier way to define standard primaries, see <b>prim_named</b> which is mutually exclusive with the signaling primaries group.</p> </dd>
</dl> <h3>Signaling luminances group</h3>
<dl> 
<dt><b>min_lum=</b><i>Lmin</i></dt> 
 
<dt><b>ref_lum=</b><i>Lref</i></dt> 
 
<dt><b>max_lum=</b><i>Lmax</i></dt> 
<dd><i>Lmin</i>–<i>Lmax</i> is the dynamic range of the display corresponding to 0%–100% signal levels. For the <b>tf_named=st2084</b> setting the <i>Lmax</i> value is overwritten with 10'000 + <i>Lmin</i>. <i>Lref</i> is the reference luminance level to which all application contents are matched, also referred to as graphics white luminance or standard dynamic range peak luminance. All values are positive real numbers in cd/m². <i>Lmin</i> can also be zero. <i>Lmin</i> must be less than <i>Lref</i> and <i>Lmax</i>. <p>When not set, the default values depend on the chosen transfer function or characteristic.</p> </dd>
</dl> <h3>Target primaries group</h3>
<dl> 
<dt><b>target_red=</b><i>x y</i></dt> 
 
<dt><b>target_green=</b><i>x y</i></dt> 
 
<dt><b>target_blue=</b><i>x y</i></dt> 
 
<dt><b>target_white=</b><i>x y</i></dt> 
<dd>The target color volume is similar to the Mastering Display Color Volume (MDCV) in that any encoded stimulus outside of it has an undefined presentation. This is particularly useful with a display that uses a wide gamut signal encoding (e.g. BT.2020) but can only produce a subset of that color gamut. The <i>x</i> and <i>y</i> are the CIE 1931 2-degree observer chromaticity coordinates. The values must be in the range [-1.0, 2.0]. <p>When not set, defaults to the primary color volume.</p> <p>For an easier way to define standard targets, see <b>target_named</b> which is mutually exclusive with the target primaries group.</p> </dd>
</dl> <h3>Target luminances group</h3>
<dl> 
<dt><b>target_min_lum=</b><i>Lmin</i></dt> 
 
<dt><b>target_max_lum=</b><i>Lmax</i></dt> 
<dd>Luminance range of the target color volume. <i>Lmin</i> and <i>Lmax</i> are positive real numbers in cd/m². <i>Lmin</i> may also be zero, and it must be less than <i>Lmax</i>. <p>When not set, defaults to the signaling luminance range.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>weston</b>(1), <b>weston-bindings</b>(7), <b>weston-drm</b>(7), <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></b>(7)</p>

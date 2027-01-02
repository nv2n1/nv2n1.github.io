---
title: "kmscon(1)"
name: "kmscon"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmscon/"
description: "kmscon – KMS/DRM based System Console"
---

<p>kmscon – KMS/DRM based System Console</p> <h2>SYNOPSIS</h2>
<p>kmscon [OPTIONS...]</p><p>kmscon -l [OPTIONS...] -- /bin/login [/bin/login-OPTIONS...]</p><h2>DESCRIPTION</h2>
<p>KMSCON is a KMS/DRM-based system console with an integrated terminal emulator for Linux operating systems. It was designed as a replacement for the Linux kernel console and virtual terminals.</p>
<p>When run in default mode, KMSCON allocates a virtual terminal and provides a terminal emulator on it. It can thus be used as replacement for the Linux console and <b>agetty</b>(1) on virtual terminals. Compared to the Linux console, KMSCON provides a rich set of enhanced features including full internationalized keyboard support, full UTF-8 input/font support, hardware-accelerated rendering, seat support and more.</p> <h2>OPTIONS</h2>
<p>Boolean options take no arguments. If the default value is true, then you can disable the option by prefixing it with <i>no-</i>.</p>
<p>General Options:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version information and exit. When combined with <b>--verbose</b>, additional build information is shown including compilation date and time, and enabled build options (DRM 2D/3D support, FBDEV support, Freetype font support).</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be more verbose. (default: off)</p>
<p><b>--debug</b></p>
<p>Print debug messages. Works only if KMSCON was compiled with debug mode enabled. (default: off)</p>
<p><b>--silent</b></p>
<p>Suppress notices and warnings. (default: off)</p>
<p><b>--configdir {/path/to/config/dir/}</b></p>
<p>Specify path to config directory. (default: /etc/kmscon)</p>
<p>Seat Options:</p>
<p><b>--vt {/path/to/vt|ttyX|X}</b></p>
<p>Use this VT. The argument is either the full path `/dev/ttyX', the device name `ttyX' or just the tty number. If not specified, KMSCON tries to find a VT by itself. On seats without VTs, KMSCON simply activates itself automatically without using any VT. Please note that you cannot use this option if KMSCON runs on multiple seats (see <b>--seats</b>). To avoid this, specify this option in a seat configuration /etc/kmscon/{seat}.kmscon.conf.</p><p>You must not run multiple applications on a single VT, otherwise, you might get an unresponsive system. Also note, by default, KMSCON tries to use it's controlling terminal as VT and if that fails, it tries to allocate a new unused VT.</p> <p><b>--switchvt</b></p>
<p>If KMSCON is started on a VT that is currently not active, this option makes KMSCON activate this VT during startup. The same way, during shutdown KMSCON will reactivate the VT that was previously active. (default: on)</p>
<p><b>--libseat</b></p>
<p>Use libseat for seat management, input and video devices. This option is only available if KMSCON was compiled with libseat support. Use --no-libseat to disable it. (default: off)</p>
<p>Session Options:</p>
<p><b>--session-max {num}</b></p>
<p>Change the maximum number of sessions that are allowed on each seat. Use '0' for no limit. (default: 50)</p>
<p><b>--session-control</b></p>
<p>Allow keyboard-shortcuts to control the session manager. This allows the user to create new sessions, kill sessions and switch sessions via keyboard input. (default: off)</p>
<p>Terminal Options:</p>
<p><b>-l</b>, <b>--login</b></p>
<p>Specify the application that is started on new terminal sessions. This takes no argument but instead everything left after all options have been parsed is used as argument to this option. Note that nothing after two dashes <b>--</b> is parsed as regular option by kmscon. (default: /bin/login -p)</p><p>If this option is specified in the configuration file, the argument is split into words using the rules of the POSIX shell. It is possible to include whitespace in arguments by enclosing the argument in double or single quotes or by prepending it with a backslash.</p>
<p>This example starts '/bin/bash -i' on each new terminal session: ./kmscon --login --debug --no-switchvt -- /bin/bash -i</p> <p><b>--oneshot</b></p>
<p>When the login process exits, exit kmscon. This is useful for setup scripts, or asking for disk encryption. (default: off)</p>
<p><b>-t {term}</b>, <b>--term {term}</b></p>
<p>Specify the <i>$TERM</i> environment variable that is set on new terminal sessions. (default: kmscon)</p>
<p><b>--reset-env</b></p>
<p>Reset environment before spawning the child process. (default: on)</p>
<p><b>--backspace-delete</b></p>
<p>Send delete character when backspace is pressed. (default: on)</p>
<p><b>--sb-size {size}</b></p>
<p>Specify the size of the scrollback buffer (in lines). (default: 1000)</p>
<p><b>--bell</b></p>
<p>Enable bell forwarding to the VT. When enabled, the BEL character (0x07) from applications is forwarded to the underlying VT. (default: off)</p>
<p>Input Options:</p>
<p><b>--xkb-model {model}</b></p>
<p>Specify the keyboard (xkb) model. This should normally not be changed. (default: {xkb default})</p>
<p><b>--xkb-layout {layout}</b></p>
<p>Specify the keyboard (xkb) layout. (default: {xkb default})</p><p>German keyboard example: --xkb-layout=de</p> <p><b>--xkb-variant {variant}</b></p>
<p>Speicfy the keyboard (xkb) variant. (default: {xkb default})</p>
<p><b>--xkb-options {options}</b></p>
<p>Specify other keyboard (xkb) options. (default: {xkb default})</p>
<p><b>--xkb-keymap {file}</b></p>
<p>Path to a single predefined keymap file. This takes precedence over the above options. An empty path &quot;&quot; is interpreted as not using a keymap. (default: not used)</p>
<p><b>--xkb-compose-file {file}</b></p>
<p>Path to a single predefined compose file. An empty path &quot;&quot; is interpreted as using the default compose file. The default compose file search order is described in <b><a href="/docs/linux/man/5-compose/">Compose</a></b>(5). The locale is determined from the first of <b>LC_ALL</b>, <b>LC_CTYPE</b>, or <b>LANG</b> that's set to a non-empty value. If the locale cannot be determined, C is assumed. If no compose file is found, composing is disabled. (default: search the compose file corresponding to the current locale)</p>
<p><b>--xkb-repeat-delay {delay}</b></p>
<p>Delay after key was pressed until key-repeat starts (in milliseconds). (default: 250)</p>
<p><b>--xkb-repeat-rate {rate}</b></p>
<p>Time between two key repeats (in milliseconds). (default: 50)</p>
<p><b>--mouse</b></p>
<p>Enable mouse/touchpad/trackpoint in kmscon (default: on). It allows to select, and copy/paste text with a pointing device, and also to scroll with the mouse wheel. It's still experimental, and may not work with specific devices.</p>
<p><b>--soft-cursor</b></p>
<p>Force software cursor, if hardware cursor is not working properly. (default: off)</p>
<p><b>--dpms-timeout</b></p>
<p>Set screen timeout in seconds (default: 600 = 10 minutes). When enabled, the screen will automatically turn off (DPMS OFF) after the specified period of keyboard and mouse inactivity. Any keyboard or mouse input will turn the screen back on and reset the timer. This feature is useful for power saving on systems where the screen is not always needed. Set to 0 to disable.</p>
<p>Grabs / Keyboard Shortcuts:</p>
<p>All keyboard shortcuts (here: grabs) in KMSCON can be modified with these options. The argument to such an option is a list of comma-separated keyboard shortcuts that should trigger the specified action.</p>
<p>To disable a shortcut, pass an empty argument (empty list). A keyboard shortcut consists of a list of modifiers followed by a single key. All modifiers must be down when the key is pressed for the shortcut to be detected. A modifier is surrounded by '&lt;' and '&gt;' (like '&lt;shift&gt;'). A key is the name of a keysym (like 'a' or 'Return'). Keysyms are case-sensitive and KMSCON will suggest a keysym name if you entered a wrong case. However, KMSCON can not always guess the right case as lower-case-only keysyms are ambiguous.</p>
<p>If a key generates multiple keysyms in your keyboard layout, you can match these keys by concatenating the keysyms with a '+' (like 'H+E+L+L+O'). This does not mean that all the listed keys must be pressed! It's rather a way to match multi-keysym keys.</p>
<p>Valid modifiers: Shift, Control/Ctrl, Alt, Logo (Windows/Apple key).</p>
<p><b>--grab-scroll-up {grab}</b></p>
<p>Scroll up in scrollback buffer by one line. (default: &lt;Shift&gt;Up)</p>
<p><b>--grab-scroll-down {grab}</b></p>
<p>Scroll down in scrollback buffer by one line. (default: &lt;Shift&gt;Down)</p>
<p><b>--grab-page-up {grab}</b></p>
<p>Scroll up in scrollback buffer by one page. (default: &lt;Shift&gt;Prior/PageUp)</p>
<p><b>--grab-page-down {grab}</b></p>
<p>Scroll down in scrollback buffer by one page. (default: &lt;Shift&gt;Next/PageDown)</p>
<p><b>--grab-zoom-in {grab}</b></p>
<p>Increase font size of the current terminal. (default: &lt;Ctrl&gt;plus)</p>
<p><b>--grab-zoom-out {grab}</b></p>
<p>Decrease font size of the current terminal. (default: &lt;Ctrl&gt;minus)</p>
<p><b>--grab-session-next {grab}</b></p>
<p>Switch to the next session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Right)</p>
<p><b>--grab-session-prev {grab}</b></p>
<p>Switch to the previous session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Left)</p>
<p><b>--grab-session-close {grab}</b></p>
<p>Press twice to close the current session. (default: &lt;Ctrl&gt;&lt;Logo&gt;BackSpace)</p>
<p><b>--grab-terminal-new {grab}</b></p>
<p>Create new terminal session next to current session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Return)</p>
<p><b>--grab-rotate-cw {grab}</b></p>
<p>Rotate output clock-wise: Normal -&gt; Right -&gt; Inverted -&gt; Left and so on. (default: &lt;Logo&gt;Plus)</p>
<p><b>--grab-rotate-ccw {grab}</b></p>
<p>Rotate output counter-clock-wise: Normal -&gt; Left -&gt; Inverted -&gt; Right and so on. (default: &lt;Logo&gt;Minus)</p>
<p><b>--grab-reboot {grab}</b></p>
<p>Reboot the system when this keyboard shortcut is pressed. This option is disabled by default (no default key binding). Use with caution as the reboot is immediate without confirmation. Example: --grab-reboot=&lt;Ctrl&gt;&lt;Alt&gt;Delete (default: disabled)</p>
<p>Video Options:</p>
<p><b>--drm</b></p>
<p>Use DRM (direct rendering manager) devices (usually GPUs) as display devices. fbdev (framebuffer) devices are always used, but DRM devices are only used if this option is enabled. (default: on)</p>
<p><b>--hwaccel</b></p>
<p>Use 3D hardware acceleration. On newer hardware, this can speed up rendering by multiple orders of magnitude. However, on older hardware this might slow down rendering speed. (default: off)</p><p>Note: This option should be enabled in conjunction with <b>--drm</b></p> <p><b>--gpus {all,aux,primary}</b></p>
<p>Specify which GPU(s) could be used for terminal output. If `all' is specified, then all GPUs found are used. If `aux' is specified, then both primary and auxiliary GPUs are used. If `primary' is specified, then only primary GPUs are used. (default: all)</p><p>Note: Primary GPUs are the default GPU on a seat. There is always only one primary GPU on a seat. Auxiliary GPUs are hot- pluggable GPUs that provide additional independent displays.</p> <p><b>--use-original-mode</b></p>
<p>Use original KMS mode to prevent modesetting. (default: on)</p><p>This option is incompatible with --mode.</p> <p><b>--mode {width}x{height}</b></p>
<p>Set the desired output mode. The given width and height must match a supported mode exactly for this option to have any effect; if there is no supported mode that matches exactly, or if there is an error when using the desired mode, then the default mode (first valid mode found) will be used.</p><p>--use-original-mode must be disabled in order to use this option.</p>
<p>Modesetting is only supported in DRM mode, so this option does nothing with fbdev. However, fbset can still be used to externally set the mode when fbdev is in use.</p>
<p>Other system components may need configuration in order to use the desired mode effectively. For example, the `video={width}x{height}` kernel parameter may be required in order to ensure that there is enough memory to store the framebuffers for a large resolution.</p> <p><b>--multi-monitor {clone,largest}</b></p>
<p>When there are multiple monitors, this option controls how the monitors are used.</p><p>`clone': All monitors will have the same size. The smallest monitor will be used to determine the size.</p>
<p>`largest': The largest monitor will be used to determine the size. The other monitors will be disabled. If multiple monitors have the largest size, they will all be used.</p>
<p>default: clone</p> <p><b>--rotate {orientation}</b></p>
<p>Select the desired orientation of the output. Available orientations are 'normal' meaning output is not rotated, 'right' meaning output is rotated 90° clock-wise, 'upside-down' meaning output is rotated 180° clock-wise and 'left' meaning output is rotated 90° counter clock-wise. (default: 'normal')</p>
<p>Font Options:</p>
<p><b>--font-engine {engine}</b></p>
<p>Specify the font rendering engine. Available engines are `freetype', `pango', `unifont', and `8x16'. (default: freetype)</p>
<p><b>--font-size {pixels}</b></p>
<p>Font size in pixels. (default: 16)</p>
<p><b>--font-name {name}</b></p>
<p>Name of the font to be used, note that Fontconfig fallback may be used if the `freetype' or `pango' font rendering engine is specified. (default: monospace)</p>
<p>Palette Options:</p>
<p><b>--palette {name}</b></p>
<p>Specify the default color palette. Specify custom to make use of the color palette from the following options.</p>
<p>In the following options, <i>colors</i> are specified in RGB color value, written in three comma-separated integers between 0 and 255 inclusive.</p>
<p><b>--palette-black {color}</b></p>
<p>Specify the black color in the custom palette to <i>color</i>. (default: 0, 0, 0)</p>
<p><b>--palette-red {color}</b></p>
<p>Specify the red color in the custom palette to <i>color</i>. (default: 205, 0, 0)</p>
<p><b>--palette-green {color}</b></p>
<p>Specify the green color in the custom palette to <i>color</i>. (default: 0, 205, 0)</p>
<p><b>--palette-yellow {color}</b></p>
<p>Specify the yellow color in the custom palette to <i>color</i>. (default: 205, 205, 0)</p>
<p><b>--palette-blue {color}</b></p>
<p>Specify the blue color in the custom palette to <i>color</i>. (default: 0, 0, 238)</p>
<p><b>--palette-magenta {color}</b></p>
<p>Specify the magenta color in the custom palette to <i>color</i>. (default: 205, 0, 205)</p>
<p><b>--palette-cyan {color}</b></p>
<p>Specify the cyan color in the custom palette to <i>color</i>. (default: 0, 205, 205)</p>
<p><b>--palette-light-grey {color}</b></p>
<p>Specify the light grey color in the custom palette to <i>color</i>. (default: 229, 229, 229)</p>
<p><b>--palette-dark-grey {color}</b></p>
<p>Specify the dark grey color in the custom palette to <i>color</i>. (default: 127, 127, 127)</p>
<p><b>--palette-light-red {color}</b></p>
<p>Specify the light red color in the custom palette to <i>color</i>. (default: 255, 0, 0)</p>
<p><b>--palette-light-green {color}</b></p>
<p>Specify the light green color in the custom palette to <i>color</i>. (default: 0, 255, 0)</p>
<p><b>--palette-light-yellow {color}</b></p>
<p>Specify the light yellow color in the custom palette to <i>color</i>. (default: 255, 255, 0)</p>
<p><b>--palette-light-blue {color}</b></p>
<p>Specify the light blue color in the custom palette to <i>color</i>. (default: 92, 92, 255)</p>
<p><b>--palette-light-magenta {color}</b></p>
<p>Specify the light magenta color in the custom palette to <i>color</i>. (default: 255, 0, 255)</p>
<p><b>--palette-light-cyan {color}</b></p>
<p>Specify the light cyan color in the custom palette to <i>color</i>. (default: 0, 255, 255)</p>
<p><b>--palette-white {color}</b></p>
<p>Specify the white color in the custom palette to <i>color</i>. (default: 255, 255, 255)</p>
<p><b>--palette-foreground {color}</b></p>
<p>Specify the default foreground color in the custom palette to <i>color</i>. (default: 229, 229, 229)</p>
<p><b>--palette-background {color}</b></p>
<p>Specify the default background color in the custom palette to <i>color</i>. (default: 0, 0, 0)</p> <h2>CONFIGURATION</h2>
<p>The default configuration directory is /etc/kmscon and the main configuration file is named /etc/kmscon/kmscon.conf. You can provide an additional configuration file for each seat via /etc/kmscon/{seatname}.kmscon.conf. Any command-line option that can be passed to KMSCON can also be put into those configuration files. For example:</p>
 <pre>      font-name=Meslo LG M
      font-size=14
      login=/bin/bash -i
      palette-foreground=255, 0, 0
    </pre> <p>Command-line options override configuration file options. And per-seat configuration files override the global configuration file.</p> <h2>DEFAULT MODE</h2>
<p>In default mode, KMSCON acts as a replacement for <b>agetty</b>(1). KMSCON opens a virtual terminal and provides a system console on it. It replaces the linux-console on this VT. You can select the virtual terminal via the <b>--vt</b> option. KMSCON will seamlessly integrate into existing setups so you can use X, Wayland or any other Graphics Systems simultaneously. You can even use the linux-console on all the other virtual terminals.</p>
<p>By default, KMSCON runs on the current seat. (Often it is <i>seat0</i>). For seats without virtual terminals, KMSCON will automatically activate itself and run exclusively on that seat. If the virtual terminal or the seat that kmscon runs on is gone, KMSCON will automatically exit.</p>
<p>KMSCON spawns <b><a href="/docs/linux/man/1-login/">login</a></b>(1) on each new terminal. After a session exits, KMSCON automatically respawns the next session. You can change the program that is spawned with the <b>--login</b> option. To stop kmscon, send SIGTERM to the KMSCON process.</p>
<p>Keyboard input is done by <i>libxkbcommon</i>. This provides the same features as the X11 Keyboard System but without any dependencies on X11 libraries. See the <i>--xkb-{option}</i> options for ways to change the keyboard layout, model, repeat rates and more. For instance <b>--xkb-layout=de</b> changes the keyboard layout to German.</p>
<p>KMSCON uses KMS/DRM to access graphics devices (like the X-Server does). Compared to the Linux console this allows KMSCON to provide much better font-rendering and enhanced monitor control. However, for backwards compatibility, KMSCON can also use fbdev devices. Hotpluggable graphics devices are marked as auxiliary devices, primary GPUs on a seat are marked as primary. Other GPUs stay unmarked. By default KMSCON uses all graphics devices but you can make it use only primary or auxiliary devices with the <b>--gpus</b> option.</p> <h2>SESSIONS</h2>
<p>If KMSCON is active on a seat, the internal session-manager is woken up. At most times, only the terminal-session is active. You can switch between sessions with keyboard-shortcuts and you can create/destroy terminal sessions during runtime.</p>
<p>Terminal sessions provide a terminal emulator. They are the only session type and provide all the terminal-emulation functionality.</p> <h2>VIRTUAL TERMINALS</h2>
<p>Historically, Linux provides virtual terminals (VT) only on seat <i>seat0</i>. This is because only one VT can be active at a time but in multi-seat environments you want multiple active VTs, one per seat. It is easy to run KMSCON on seat0 on a VT, however, if you want to run KMSCON on another seat, there are no VTs. This means, you can only run one application that uses graphics devices on these seats. In most environments this is the X-Server. But if you want to run KMSCON together with the X-Server (or any other graphics server), you need a mechanism to notify these servers when they are active. This is done via VT APIs on seat0. But note that if the kernel is compiled without CONFIG_VT (which controls whether VTs are available), then even seat0 does not have VTs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-console/">console</a></b>(4), <b><a href="/docs/linux/man/5-compose/">Compose</a></b>(5)</p>

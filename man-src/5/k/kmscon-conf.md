---
title: "kmscon.conf(5)"
name: "kmscon-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-kmscon-conf/"
description: "kmscon.conf – Configuration file for KMS/DRM based System Console"
---

<p>kmscon.conf – Configuration file for KMS/DRM based System Console</p> <h2>DESCRIPTION</h2>
<p>kmscon.conf is the configuration file to control the behavior of kmscon and adjust it to your system-setup. It allows to remap the bindings of keyboard-shortcuts, define the desired keyboard-layout, select font attributes for text-rendering, hardware-accelerationn, orientation of output and much more.</p>
<p>Below is a complete list of all recognized <i>Options</i>, their meaning and possible values. In section <i>Example</i> is a typical real-world sample of a configuration to guide you in creating your own.</p> <h2>EXAMPLE</h2>
<p>Here is a real-world example of a typical kmscon.conf file:</p>
 <pre>### General Options ###
verbose
### Seat Options ###
vt=1
switchvt
### Session Options ###
session-max=6
session-control
### Terminal Options ###
term=kmscon
### Input Options ###
xkb-model=pc102
xkb-layout=de
xkb-repeat-delay=200
xkb-repeat-rate=65
mouse
dpms-timeout=600
### Video Options ###
drm
hwaccel
gpus=all
multi-monitor=clone
rotate=normal
### Font Options ###
font-engine=freetype
font-size=18
font-name=Ubuntu Mono
    </pre> <p>In any line, every character are ignored after a # and considered to be a comment. whitespace are ignored at begining and ending of a line, and around the '=' when assigning a parameter</p> <h2>OPTIONS</h2>
<p>Below is a complete list of all recognized options, their meaning and possible values.</p>
<p><b>verbose</b></p>
<p>Make kmscon be very chatty about what it is doing. It prints to stdout unless redirected. Off if not present in kmsconf.conf or commented out. (default: off)</p>
<p><b>debug</b></p>
<p>Let kmscon be even more chatty. The text-output goes to stdout or any file it was redirected to. Off if not present in kmsconf.conf or commented out. (default: off)</p>
<p><b>silent</b></p>
<p>Suppress notices and warnings. (default: off)</p>
<p><b>configdir</b></p>
<p>Path to config directory. (default: /etc/kmscon)</p>
<p><b>vt</b></p>
<p>Select which VT to run on. (default: auto)</p>
<p><b>switchvt</b></p>
<p>Automatically switch to VT. (default: on)</p>
<p><b>libseat</b></p>
<p>Use libseat for seat management. (default: off)</p>
<p><b>session-max</b></p>
<p>Maximum number of sessions. (default: 50)</p>
<p><b>session-control</b></p>
<p>Allow keyboard session-control. (default: off)</p>
<p><b>login</b></p>
<p>Start the given login process instead of the default process; all arguments following '--' will be be parsed as argv to this process. No more options after '--' will be parsed so use it at the end of the argument string. (default: /bin/login -p)</p>
<p><b>term</b></p>
<p>Value of the TERM environment variable for the child process. (default: kmscon)</p>
<p><b>reset-env</b></p>
<p>Reset environment before running child process. (default: on)</p>
<p><b>backspace-delete</b></p>
<p>Send delete character when backspace is pressed. (default: on)</p>
<p><b>palette</b></p>
<p>Select the used color palette. (default: default)</p>
<p><b>sb-size</b></p>
<p>Size of the scrollback-buffer in lines. (default: 1000)</p>
<p><b>bell</b></p>
<p>Enable bell forwarding to the VT. When enabled, the BEL character (0x07) from applications is forwarded to the underlying VT. (default: off)</p>
<p><b>xkb-model</b></p>
<p>Set XkbModel for input devices. (default: unset)</p>
<p><b>xkb-layout</b></p>
<p>Set XkbLayout for input devices. (default: unset)</p>
<p><b>xkb-variant</b></p>
<p>Set XkbVariant for input devices. (default: unset)</p>
<p><b>xkb-options</b></p>
<p>Set XkbOptions for input devices. (default: unset)</p>
<p><b>xkb-keymap</b></p>
<p>Use a predefined keymap for input devices. (default: unset)</p>
<p><b>xkb-repeat-delay</b></p>
<p>Initial delay for key-repeat in ms. (default: 250)</p>
<p><b>xkb-repeat-rate</b></p>
<p>Delay between two key-repeats in ms. (default: 50)</p>
<p><b>mouse</b></p>
<p>Enable mouse/touchpad/trackpoint in kmscon (default: on). It allows to select, and copy/paste text with a pointing device, and also to scroll with the mouse wheel. It's still experimental, and may not work with specific devices.</p>
<p><b>natural-scrolling</b></p>
<p>Invert the mouse wheel direction (natural scrolling). When enabled, scrolling up with the wheel scrolls down and vice versa. (default: off)</p>
<p><b>soft-cursor</b></p>
<p>Force software cursor, if hardware cursor is not working properly. (default: off)</p>
<p><b>dpms-timeout</b></p>
<p>Set screen timeout in seconds (default: 600 = 10 minutes). When enabled, the screen will automatically turn off (DPMS OFF) after the specified period of keyboard and mouse inactivity. Any keyboard or mouse input will turn the screen back on and reset the timer. This feature is useful for power saving on systems where the screen is not always needed. Set to 0 to disable.</p>
<p><b>grab-scroll-up</b></p>
<p>Shortcut to scroll up. (default: &lt;Shift&gt;Up)</p>
<p><b>grab-scroll-down</b></p>
<p>Shortcut to scroll down. (default: &lt;Shift&gt;Down)</p>
<p><b>grab-page-up</b></p>
<p>Shortcut to scroll page up. (default: &lt;Shift&gt;Prior)</p>
<p><b>grab-page-down</b></p>
<p>Shortcut to scroll page down. (default: &lt;Shift&gt;Next)</p>
<p><b>grab-zoom-in</b></p>
<p>Shortcut to increase font size. (default: &lt;Ctrl&gt;Plus)</p>
<p><b>grab-zoom-out</b></p>
<p>Shortcut to decrease font size. (default: &lt;Ctrl&gt;Minus)</p>
<p><b>grab-session-next</b></p>
<p>Switch to next session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Right)</p>
<p><b>grab-session-prev</b></p>
<p>Switch to previous session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Left)</p>
<p><b>grab-session-close</b></p>
<p>Close current session. (default: &lt;Ctrl&gt;&lt;Logo&gt;BackSpace)</p>
<p><b>grab-terminal-new</b></p>
<p>Create new terminal session. (default: &lt;Ctrl&gt;&lt;Logo&gt;Return)</p>
<p><b>grab-rotate-cw</b></p>
<p>Rotate output clock-wise. (default: &lt;Logo&gt;Plus)</p>
<p><b>grab-rotate-ccw</b></p>
<p>Rotate output counter-clock-wise. (default: &lt;Logo&gt;Minus)</p>
<p><b>grab-reboot</b></p>
<p>Reboot the system when this keyboard shortcut is pressed. This option is disabled by default. The reboot behavior follows the system-wide setting in /proc/sys/kernel/ctrl-alt-del: when set to 0 (default), a graceful reboot is performed by sending SIGINT to init (PID 1); when set to a value greater than 0, an immediate hard reboot is performed after syncing disk buffers. Example: grab-reboot=&lt;Ctrl&gt;&lt;Alt&gt;Delete (default: disabled)</p>
<p><b>drm</b></p>
<p>Use DRM if available. (default: on)</p>
<p><b>hwaccel</b></p>
<p>Use 3D hardware-acceleration if available. (default: off)</p>
<p><b>gpus</b></p>
<p>GPU selection mode. (default: all)</p>
<p><b>use-original-mode</b></p>
<p>Use the original KMS video mode. (default: on)</p>
<p><b>mode</b></p>
<p>Set the resolution to {width}x{height}</p>
<p><b>multi-monitor {clone,largest}</b></p>
<p>When there are multiple monitors, this option controls how the monitors are used.</p><p>`clone': All monitors will have the same size. The smallest monitor will be used to determine the size.</p>
<p>`largest': The largest monitor will be used to determine the size. The other monitors will be disabled. If multiple monitors have the largest size, they will all be used.</p>
<p>default: clone</p> <p><b>rotate</b></p>
<p>Orientation of output to use. (default: normal)</p>
<p><b>font-engine</b></p>
<p>Font engine to use. (default: freetype)</p>
<p><b>font-size</b></p>
<p>Font size in pixels. (default: 16)</p>
<p><b>font-name</b></p>
<p>Font name to use. (default: monospace)</p> <h2>FILES</h2>
<p><b>Main configuration file</b></p>
<p>/etc/kmscon/kmscon.conf</p>
<p><b>Seat specific configuration file</b></p>
<p>/etc/kmscon/{seat_name}.kmscon.conf</p> <h2>SEE ALSO</h2>
<p><b>kmscon</b>(1)</p>

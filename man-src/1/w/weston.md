---
title: "weston(1)"
name: "weston"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weston/"
description: "weston – a Wayland compositor"
---

<p>weston – a Wayland compositor</p> <h2>SYNOPSIS</h2>
<pre><code>weston</code></pre><h2>DESCRIPTION</h2>
<p><b>weston</b> is a Wayland compositor designed for correctness, reliability, predictability, and performance. A Wayland compositor is a display server, a window manager, and a compositor all in one. Weston has several backends as loadable modules: it can run on Linux KMS (kernel modesetting via DRM), as an X client, or inside another Wayland compositor instance.</p>
<p>Out of the box, Weston provides a very basic desktop, or a full-featured environment for non-desktop uses such as automotive, embedded, in-flight, industrial, kiosks, set-top boxes and TVs.</p>
<p>Weston supports fundamentally different graphical user interface paradigms via shell plugins. Multiple plugins are provided: the desktop shell, the kiosk shell, the lua shell, and the ivi shell.</p>
<p>It also provides a library called libweston which allows users to build their own custom full-featured environments on top of Weston's core.</p>
<p>Weston also supports X clients via <b>Xwayland</b>, see below.</p> <h2>BACKENDS</h2>
<dl> 
<dt><i>drm</i></dt> 
<dd>The DRM backend uses Linux KMS for output and evdev devices for input. It supports multiple monitors in a unified desktop with DPMS. See <b>weston-drm</b>(7), if installed.</dd> 
<dt><i>wayland</i></dt> 
<dd>The Wayland backend runs on another Wayland server, a different Weston instance, for example. Weston shows up as a single desktop window on the parent server.</dd> 
<dt><i>x11</i></dt> 
<dd>The X11 backend runs on an X server. Each Weston output becomes an X window. This is a cheap way to test multi-monitor support of a Wayland shell, desktop, or applications.</dd> 
<dt><i>rdp</i></dt> 
<dd>The RDP backend runs in memory without the need of graphical hardware. Access to the desktop is done by using the RDP protocol. Each connecting client has its own seat making it a cheap way to test multi-seat support. See <b>weston-rdp</b>(7), if installed.</dd> 
<dt><i>vnc</i></dt> 
<dd>The VNC backend runs in memory without the need of graphical hardware. Access to the desktop is done by using the RFB protocol. Currently only one connecting client is supported. See <b>weston-vnc</b>(7), if installed.</dd> 
<dt><i>pipewire</i></dt> 
<dd>The PipeWire backend runs in memory without the need of graphical hardware and creates a PipeWire node for each output. It can be used to capture Weston outputs for processing with another application.</dd> 
<dt><i>headless</i></dt> 
<dd>The headless backend runs in memory. It can be used to capture Weston outputs or to test client applications.</dd>
</dl> <h2>SHELLS</h2>
<p>Weston's user interface is implemented by individual 'shell' plugins. A number of shells are provided for different usecases.</p>
<dl> 
<dt><i>desktop</i></dt> 
<dd>The desktop shell is Weston's default mode. It provides an example of a desktop-like environment, featuring a panel with launchers and a clock, a background, and an interactive task switcher. Whilst not intended to be a full-fledged desktop environment in and of itself, it is an example of how such an environment can be built.</dd> 
<dt><i>kiosk</i></dt> 
<dd>The kiosk shell is intended for environments which want to run a single application at a time. Applications will be made full screen and activated as they are started.</dd> 
<dt><i>ivi</i></dt> 
<dd>The IVI shell is a special-purpose shell which exposes an API compatible with the GENIVI Layer Manager to user-provided HMI controller modules. It is intended for use in automotive environments.</dd> 
<dt><i>lua</i></dt> 
<dd>The lua shell is a meta-shell that is user-scriptable and configurable. A supplied Lua script will be interpreted and executed by Weston, allowing full control over window management in response to events.</dd>
</dl> <h2>XWAYLAND</h2>
<p>Weston can support X11 clients running within a Weston session via an X server called <b>Xwayland</b>. Xwayland is built as a separate executable, provided by X.Org. Once built and installed, it can be activated with the <b>--xwayland</b> option. Weston will listen on a new X11 display socket and export it through the <b>DISPLAY</b> environment variable.</p>
<p>It has also its own X window manager where cursor themes and sizes can be chosen using <b>XCURSOR_PATH</b> and <b>XCURSOR_SIZE</b> environment variables. See <b>ENVIRONMENT</b>.</p> <h2>OPTIONS</h2> <h3>Weston core options:</h3>
<dl> 
<dt><b>-B</b><i>backend1,backend2</i>, <b>--backend</b>=<i>backend1,backend2</i></dt> 
<dd>Load the comma-separated list of backends instead of the default backend, see <i>BACKENDS</i>. The backend modules are searched for in <i>/usr/lib/aarch64-linux-gnu/weston</i>. The default backend is <i>drm</i> unless the environment suggests otherwise, see <i>DISPLAY</i> and <i>WAYLAND_DISPLAY</i>. The first backend is the primary backend, and it provides the renderer. Not all backends support being loaded as secondary backends, which reuse the primary backend's renderer.</dd> 
<dt><b>-c</b><i>config.ini</i>, <b>--config</b>=<i>config.ini</i></dt> 
<dd>Load <i>config.ini</i> instead of <i>weston.ini</i>. The argument can also be an absolute path starting with a <i>/</i>. If the path is not absolute, it will be searched in the normal config paths, see <b>weston.ini</b>(5). This option is ignored if the <b>--no-config</b> option is passed.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug protocol extension <i>weston_debug_v1</i> which any client can use to receive debugging messages from the compositor. <p><b>WARNING:</b> This is risky for two reasons. First, a client may cause a denial-of-service blocking the compositor by providing an unsuitable file descriptor, and second, the debug messages may expose sensitive information. Additionally this will expose weston-output-capture interface allowing the user to take screenshots of the outputs using weston-screenshooter application, which can lead to silently leaking the output contents. This option should not be used in production.</p> </dd> 
<dt><b>-d</b><i>scope1,scope2</i>, <b>--debug-scopes</b>=<i>scope1,scope2</i></dt> 
<dd>Specify which debug scopes should be advertised over the weston-debug protocol. Not specifying this would allow advertising all possible debug scopes. Option would not implicitly turn --debug on, requiring that to be set in order for this option to take effect.</dd> 
<dt><b>-f</b><i>scope1,scope2</i>, <b>--flight-rec-scopes</b>=<i>scope1,scope2</i></dt> 
<dd>Specify to which scopes should subscribe to. Useful to control which streams to write data into the flight recorder. Flight recorder has limited space, once the flight recorder is full new data will overwrite the old data. Without any scopes specified, it subscribes to 'log' and 'drm-backend' scopes. Passing an empty value would disable the flight recorder entirely.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a summary of command line options, and quit.</dd> 
<dt><b>-i</b><i>N</i>, <b>--idle-time</b>=<i>N</i></dt> 
<dd>Set the idle timeout to <i>N</i> seconds. The default timeout is 300 seconds. When there has not been any user input for the idle timeout, Weston enters an inactive mode. The screen fades to black, monitors may switch off, and the shell may lock the session. A value of 0 effectively disables the timeout.</dd> 
<dt><b>--log</b>=<i>file.log</i></dt> 
<dd>Append log messages to the file <i>file.log</i> instead of writing them to stderr.</dd> 
<dt><b>-l</b><i>scope1,scope2</i>, <b>--logger-scopes</b>=<i>scope1,scope2</i></dt> 
<dd>Specify to which log scopes should subscribe to. When no scopes are supplied, the log &quot;log&quot; scope will be subscribed by default. Useful to control which streams to write data into the logger and can be helpful in diagnosing early start-up code.</dd> 
<dt><b>--modules</b>=<i>module1.so,module2.so</i></dt> 
<dd>Load the comma-separated list of modules. Only used by the test suite. The file is searched for in <i>/usr/lib/aarch64-linux-gnu/weston</i>, or you can pass an absolute path.</dd> 
<dt><b>--no-config</b></dt> 
<dd>Do not read <i>weston.ini</i> for the compositor. Avoids e.g. loading compositor modules via the configuration file, which is useful for unit tests.</dd> 
<dt><b>--renderer</b>=<i>renderer</i></dt> 
<dd>Select which renderer to use for Weston's internal composition. Defaults to automatic selection.</dd> 
<dt><b>--shell</b>=<i>shell</i></dt> 
<dd>Select which shell to load to provide Weston's user interface. See <b>ENVIRONMENT</b>.</dd> 
<dt><b>-S</b><i>name</i>, <b>--socket</b>=<i>name</i></dt> 
<dd>Weston will listen in the Wayland socket called <i>name</i>. Weston will export <b>WAYLAND_DISPLAY</b> with this value in the environment for all child processes to allow them to connect to the right server automatically. <b>--version</b> Print the program version.</dd> 
<dt><b>--wait-for-debugger</b></dt> 
<dd>Raises SIGSTOP before initializing the compositor. This allows the user to attach with a debugger and continue execution by sending SIGCONT. This is useful for debugging a crash on start-up when it would be inconvenient to launch weston directly from a debugger. There is also a <i>weston.ini</i> option to do the same.</dd> 
<dt><b>--xwayland</b></dt> 
<dd>Support X11 clients through the Xwayland server.</dd>
</dl> <h3>DRM backend options:</h3>
<p>See <b>weston-drm</b>(7).</p> <h3>Wayland backend options:</h3>
<dl> 
<dt><b>--display</b>=<i>display</i></dt> 
<dd>Name of the Wayland display to connect to, see also <i>WAYLAND_DISPLAY</i> of the environment.</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>Create a single fullscreen output</dd> 
<dt><b>--output-count</b>=<i>N</i></dt> 
<dd>Create <i>N</i> Wayland windows to emulate the same number of outputs.</dd> 
<dt><b>--width</b>=<i>W</i>, <b>--height</b>=<i>H</i></dt> 
<dd>Make all outputs have a size of <i>W</i>x<i>H</i> pixels.</dd> 
<dt><b>--scale=<i>N</i></b></dt> 
<dd>Give all outputs a scale factor of <i>N.</i></dd> 
<dt><b>--use-pixman</b></dt> 
<dd>Deprecated in favour of the <b>--renderer</b> option. Use the pixman renderer. By default weston will try to use EGL and GLES2 for rendering and will fall back to the pixman-based renderer for software compositing if EGL cannot be used. Passing this option will force weston to use the pixman renderer.</dd>
</dl> <h3>X11 backend options:</h3>
<dl> 
<dt><b>--fullscreen</b></dt> 
 
<dt><b>--no-input</b></dt> 
<dd>Do not provide any input devices. Used for testing input-less Weston.</dd> 
<dt><b>--output-count</b>=<i>N</i></dt> 
<dd>Create <i>N</i> X windows to emulate the same number of outputs.</dd> 
<dt><b>--width</b>=<i>W</i>, <b>--height</b>=<i>H</i></dt> 
<dd>Make the default size of each X window <i>W</i>x<i>H</i> pixels.</dd> 
<dt><b>--scale=<i>N</i></b></dt> 
<dd>Give all outputs a scale factor of <i>N.</i></dd> 
<dt><b>--use-pixman</b></dt> 
<dd>Deprecated in favour of the <b>--renderer</b> option. Use the pixman renderer. By default weston will try to use EGL and GLES2 for rendering. Passing this option will make weston use the pixman library for software compsiting.</dd>
</dl> <h3>RDP backend options:</h3>
<p>See <b>weston-rdp</b>(7).</p> <h3>VNC backend options:</h3>
<p>See <b>weston-vnc</b>(7).</p> <h3>headless backend options:</h3>
<dl> 
<dt><b>--width</b>=<i>W</i>, <b>--height</b>=<i>H</i></dt> 
<dd>Make the default size of each output <i>W</i>x<i>H</i> pixels.</dd> 
<dt><b>--scale=<i>N</i></b></dt> 
<dd>Give all outputs a scale factor of <i>N</i>.</dd> 
<dt><b>--transform</b>=<i>transform</i></dt> 
<dd>Transform for the output, which can be rotated in 90-degree steps and possibly flipped. Possible values are <b>normal</b>, <b>rotate-90</b>, <b>rotate-180</b>, <b>rotate-270</b>, <b>flipped</b>, <b>flipped-rotate-90</b>, <b>flipped-rotate-180</b>, and <b>flipped-rotate-270</b>.</dd> 
<dt><b>--no-outputs</b></dt> 
<dd>Do not create any virtual outputs.</dd> 
<dt><b>--refresh-rate=<i>N</i></b></dt> 
<dd>Give all outputs a refresh rate of <i>N</i> mHz (60,000 mHz by default). Supported values range from 0 mHz to 1,000,000 mHz. 0 is a special value that repaints as soon as possible on capture requests only, not on damages.</dd>
</dl> <h3>lua shell options:</h3>
<dl> 
<dt><b>--lua-script</b>=<i>script</i></dt> 
<dd>Override weston.ini lua-script= with <i>script</i>. Path can be either absolute or relative using the current working directory.</dd>
</dl> <h2>FILES</h2>
<p>If the environment variable is set, the configuration file is read from the respective path.</p>
<p><b>$XDG_CONFIG_HOME</b><i>/weston.ini</i> <br/> <b>$HOME</b><i>/.config/weston.ini</i> <br/>
</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>The X display. If <b>DISPLAY</b> is set, and <b>WAYLAND_DISPLAY</b> is not set, the default backend becomes <i>x11</i>.</dd> 
<dt><b>WAYLAND_DEBUG</b></dt> 
<dd>If set to any value, causes libwayland to print the live protocol to stderr.</dd> 
<dt><b>WAYLAND_DISPLAY</b></dt> 
<dd>The name of the display (socket) of an already running Wayland server, without the path. The directory path is always taken from <b>XDG_RUNTIME_DIR</b>. If <b>WAYLAND_DISPLAY</b> is not set, the socket name is &quot;wayland-0&quot;. <p>If <b>WAYLAND_DISPLAY</b> is already set, the default backend becomes <i>wayland</i>. This allows launching Weston as a nested server.</p> </dd> 
<dt><b>WAYLAND_SOCKET</b></dt> 
<dd>For Wayland clients, holds the file descriptor of an open local socket to a Wayland server.</dd> 
<dt><b>WESTON_CONFIG_FILE</b></dt> 
<dd>Weston sets this variable to the absolute path of the configuration file it loads, or to the empty string if no file is used. Programs that use <i>weston.ini</i> will read the file specified by this variable instead, or do not read any file if it is empty. Unset variable causes falling back to the default name <i>weston.ini</i>.</dd> 
<dt><b>XCURSOR_PATH</b></dt> 
<dd>Set the list of paths to look for cursors in. It changes both libwayland-cursor and libXcursor, so it affects both Wayland and X11 based clients. See <b>xcursor</b> (3).</dd> 
<dt><b>XCURSOR_SIZE</b></dt> 
<dd>This variable can be set for choosing an specific size of cursor. Affect Wayland and X11 clients. See <b>xcursor</b> (3).</dd> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>If set, specifies the directory where to look for <b>weston.ini</b>.</dd> 
<dt><b>XDG_RUNTIME_DIR</b></dt> 
<dd>The directory for Weston's socket and lock files. Wayland clients will automatically use this.</dd>
</dl> <h2>PROGRAM EXECUTION</h2>
<p>It is possible to execute a program that will be run by Weston.</p>
<dl> 
<dt>By using this syntax :</dt> 
<dd>weston [options] -- [program [arguments]]</dd>
</dl>
<p>The '--' here is mandatory to execute a program. There are examples in the <b>EXAMPLES</b> section.</p> <h2>BUGS</h2>
<p>Bugs should be reported to <b>https://gitlab.freedesktop.org/wayland/weston/</b>.</p> <h2>WWW</h2>
<p>https://wayland.freedesktop.org/</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Launch Weston with the DRM backend on a VT</dt> 
<dd>weston</dd> 
<dt>Launch Weston with the DRM backend and XWayland support</dt> 
<dd>weston --xwayland</dd> 
<dt>Launch Weston (wayland-1) nested in another Weston instance (wayland-0)</dt> 
<dd>WAYLAND_DISPLAY=wayland-0 weston -Swayland-1</dd> 
<dt>From an X terminal, launch Weston with the x11 backend</dt> 
<dd>weston</dd> 
<dt>Launch Weston and make it start weston-terminal</dt> 
<dd>weston -- /usr/local/bin/weston-terminal</dd> 
<dt>Launch Weston with the kiosk shell and make it start weston-simple-egl</dt> 
<dd>weston --shell=kiosk-shell.so -- /usr/local/bin/weston-simple-egl</dd> 
<dt>Launch Weston with the kiosk shell and open a pdf document with mupdf</dt> 
<dd>weston --shell=kiosk-shell.so -- mupdf /home/user/Documents/krh/wayland.pdf</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>weston-bindings</b>(7), <b>weston-debug</b>(1), <b>weston-drm</b>(7), <b>weston-rdp</b>(7), <b>weston-vnc</b>(7), <b>weston.ini</b>(5)</p>

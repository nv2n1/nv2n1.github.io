---
title: "weston-bindings(7)"
name: "weston-bindings"
section: "7"
letter: "w"
url: "/docs/linux/man/7-weston-bindings/"
description: "weston-bindings – a list of keyboard bindings for Weston - the reference Wayland compositor"
---

<p>weston-bindings – a list of keyboard bindings for <b>Weston</b> - the reference Wayland compositor</p> <h2>INTRODUCTION</h2>
<p>The Weston desktop shell has a number of keyboard shortcuts. They are listed here.</p> <h2>DESCRIPTION</h2>
<p>Almost all keyboard shortcuts for <b>Weston</b> include a specified modifier <i>mod</i> which is determined in the file <b>weston.ini</b>(5). <br/> <b>mod + Shift + F</b></p>
<p>Make active window fullscreen</p>
<p><b>mod + K</b></p>
<p>Kill active window</p>
<p><b>mod + Shift + M</b></p>
<p>Maximize active window</p>
<p><b>mod + Shift + KEY_LEFT</b></p>
<p>Make the active window tiled left.</p>
<p><b>mod + Shift + KEY_RIGHT</b></p>
<p>Make the active window tiled right.</p>
<p><b>mod + Shift + KEY_UP</b></p>
<p>Make the active window tiled top.</p>
<p><b>mod + Shift + KEY_DOWN</b></p>
<p>Make the active window tiled bottom.</p>
<p><b>mod + Tab</b></p>
<p>Switch active window</p>
<p><b>Ctrl + Alt + Backspace</b></p>
<p>If supported, terminate Weston. (Note this combination often is used to hard restart Xorg.)</p>
<p><b>Ctrl + Alt + F</b></p>
<p>Toggle if Weston is fullscreen; only works when nested under a Wayland compositor</p>
<p><b>Ctrl + Alt + S</b></p>
<p>Share output screen, if possible</p>
<p><b>Ctrl + Alt + F1/F2/F3/F4/F5/F6/F7/F8</b></p>
<p>Switch virtual terminal, if possible</p>
<p><b>Super + S</b></p>
<p>Make a screenshot of the desktop</p>
<p><b>Super + R</b></p>
<p>Start or stop recording video of the desktop</p> <h3>TOUCH / MOUSE BINDINGS</h3>
<p>There are also a number of bindings involving a mouse: <br/> <b><i>&lt;Touch&gt;</i><i>, </i><i>&lt;Left button&gt;</i><b>, </b><i>&lt;Right button&gt;</i><b></b></b></p>
<p>Activate clicked window</p>
<p><b>Super + Alt + <i>&lt;Vertical Scroll&gt;</i><b></b></b></p>
<p>Change the opacity of a window</p>
<p><b>mod + <i>&lt;Left button&gt;</i><b></b></b></p>
<p>Click and drag to move a window</p>
<p><b>mod + Shift + <i>&lt;Left button&gt;</i><b>, mod + </b><i>&lt;Right button&gt;</i><b>, mod + </b><i>&lt;Touch&gt;</i><b></b></b></p>
<p>Click and drag to resize a window</p>
<p><b>mod + <i>&lt;Middle button&gt;</i><b></b></b></p>
<p>Rotate the window (if supported)</p> <h3>DEBUG BINDINGS</h3>
<p>The combination <b>mod + Shift + Space</b> begins a debug binding. Debug bindings are completed by pressing an additional key. For example, pressing M may cycle through the GL renderer debug modes. Most debug effects can be disabled again by repeating the command. Debug bindings are often tied to specific backends. Below are the debug bindings available.</p>

<p>- KEY_D :</p><p>Subscribe for flight recorder.</p><p>- KEY_C :</p><p>Enable/Disable cursor planes.</p><p>- KEY_V :</p><p>Enable/Disable opportunistic use of direct scanout of client buffers in the DRM-backend. When disabled, all graphics goes through the renderer in use. Does not interfere with the cursor planes.</p><p>- KEY_M :</p><p>Cycle through renderer debug modes. gl-renderer debug modes: none, wireframe, batches, damage, opaque. vulkan-renderer debug modes: none, fragment.</p><p>- KEY_R :</p><p>Enable repaint debugging for Pixman.</p>
 <h2>SEE ALSO</h2>
<p><b>weston</b>(1), <b>weston-drm</b>(7), <b>weston.ini</b>(5), <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></b>(7)</p>

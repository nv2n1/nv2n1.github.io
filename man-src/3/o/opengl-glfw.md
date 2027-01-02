---
title: "OpenGL::GLFW(3)"
name: "opengl-glfw"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opengl-glfw/"
description: "OpenGL::GLFW – Perl bindings for the GLFW library"
---

<p>OpenGL::GLFW – Perl bindings for the GLFW library</p> <h2>SYNOPSIS</h2>
<pre><code>  use OpenGL::GLFW qw(:all);
  use OpenGL::Modern qw(:all);  # for OpenGL</code></pre><h2>DESCRIPTION</h2>
<p>OpenGL::GLFW provides perl5 bindings to the GLFW library for OpenGL applications development. The implementation is a direct translation of the GLFW C interface to perl. You can use the official GLFW documentation at &lt;http://www.glfw.org/documentation.html&gt; for the specifics of the GLFW API. The documentation here is on the perl usages and calling conventions.</p>
<p>At the top level, we have the following correspondences between these perl bindings and the C API:</p>
<ul> <li>&quot;GLFWwindow&quot;, &quot;GLFWmonitor&quot;, and &quot;GLFWcursor&quot; are opaque data types and pointers to them are returned as perl scalar references.</li> <li>&quot;GLFWvidmode&quot;, &quot;GLFWgammaramp&quot;, and &quot;GLFWimage&quot; types are mapped to perl hashes and passed and returned as the corresponding references. <p>The pointers to red, green, and blue channels of the gamma ramp become strings of packed ushort values.</p> <p>Similarly, the pointer to pixels in the images use a packed string of &quot;4 x width x height&quot; unsigned char values per pixel as &quot;[R,G,B,A]&quot; for pixels &quot;(0,0)&quot; through &quot;(width-1,height-1)&quot;.</p> <p>See the &quot;examples/checkimg.pl&quot; for an example using the Perl Data Language module, PDL, to construct the the &quot;GLFWimage&quot; hash.</p> </li> <li>The glfwSetXxxCallback routines do not implement the return value for the previous callback. If you need it, you'll need to track and save yourself.</li> <li>Vulkan is not currently supported and &quot;glfwVulkanSupported&quot; always returns false.</li> <li>Neither &quot;glfwGetProcAddress&quot; nor &quot;glfwExtensionSupported&quot; are implemented. Please use the OpenGL::Modern or OpenGL modules instead.</li>
</ul> <h3>EXPORT</h3>
<p>None by default.</p> <h2>PERL USAGE</h2> <h3>Per-window callbacks</h3>
<pre>  glfwSetWindowPosCallback($window, $cbfun)
  $windowpos_cbfun = sub ($window, $xpos, $ypos) { ... }
  glfwSetWindowSizeCallback($window, $cbfun)
  $windowsize_cbfun = sub ($window, $width, $height) { ... }
  glfwSetWindowCloseCallback($window, $cbfun)
  $windowclose_cbfun = sub ($window) { ... }
  glfwSetWindowRefreshCallback($window, $cbfun)
  $windowrefresh_cbfun = sub ($window) { ... }
  glfwSetWindowFocusCallback($window, $cbfun)
  $windowfocus_cbfun = sub ($window, $focused) { ... }
  glfwSetWindowIconifyCallback($window, $cbfun)
  $windowiconify_cbfun = sub ($window, $iconified) { ... }
  glfwSetFramebufferSizeCallback($window, $cbfun)
  $framebuffersize_cbfun = sub ($window, $width, $height) { ... }
  glfwSetKeyCallback($window, $cbfun)
  $key_cbfun = sub ($window, $key, $scancode, $action, $mods) { ... }
  glfwSetCharCallback($window, $cbfun)
  $char_cbfun = sub ($window, $codepoint) { ... }
  glfwSetCharModsCallback($window, $cbfun)
  $charmods_cbfun = sub ($window, $codepoint, $mods) { ... }
  glfwSetMouseButtonCallback($window, $cbfun)
  $mousebutton_cbfun = sub ($window, $button, $action, $mods) { ... }
  glfwSetCursorPosCallback($window, $cbfun)
  $cursorpos_cbfun = sub ($window, $xpos, $ypos) { ... }
  glfwSetCursorEnterCallback($window, $cbfun)
  $cursorenter_cbfun = sub ($window, $entered) { ... }
  glfwSetScrollCallback($window, $cbfun)
  $scroll_cbfun = sub ($window, $xoffset, $yoffset) { ... }
  glfwSetDropCallback($window, $cbfun)
  $drop_cbfun = sub ($window, $count, @paths) { ... }
</pre> <h3>Global callbacks</h3>
<pre>  glfwSetErrorCallback($cbfun)
  $error_cbfun = sub ($error, $description) { ... }
  glfwSetMonitorCallback($cbfun)
  $monitor_cbfun = sub ($monitor, $event) { ... }
  glfwSetJoystickCallback($cbfun)
  $joystick_cbfun = sub ($joy_id, $event) { ... }
</pre> <h3>Icons/Cursors/Images</h3>
<pre>  glfwSetWindowIcon($window, $image_hash, ...)
  $cursor = glfwCreateCursor($image_hash, $xhot, $yhot)
  $cursor = glfwCreateStandardCursor($shape)
  glfwDestroyCursor($cursor)
  glfwSetCursor($window, $cursor)
</pre>
<p>where</p>

<pre>  $image_hash = {
    # The width, in pixels, of this image.
    width  =&gt; $width,
    # The height, in pixels, of this image.
    height =&gt; $height,
    # The pixel data of this image, arranged
    # left-to-right, top-to-bottom in a packed
    # string of unsigned char data.
    pixels =&gt; $pixels
  }
</pre> <h3>Monitors</h3>
<pre>  $monitor = glfwGetPrimaryMonitor()
  @monitors = glfwGetMonitors()
  $name = glfwGetMonitorName($monitor)
  ($widthMM, $heightMM) = glfwGetMonitorPhysicalSize($monitor)
  ($xpos, $ypos) = glfwGetMonitorPos($monitor)
  ($xpos, $ypos, $width, $height) = glfwGetMonitorWorkarea($monitor)
</pre> <h3>Gamma Settings</h3>
<pre>  glfwSetGamma($monitor, $gamma)
  $gammaramp_hash = glfwGetGammaRamp($monitor)
  glfwSetGammaRamp($monitor, $gammaramp_hash)
</pre>
<p>where</p>

<pre>  $gammaramp_hash = {
    # An array of values describing the
    # response of the red channel as a
    # string of packed unsigned short data.
    red =&gt; $red,
    # An array of values describing the
    # response of the green channel as a
    # string of packed unsigned short data.
    green =&gt; $green,
    # An array of values describing the
    # response of the blue channel as a
    # string of packed unsigned short data.
    blue =&gt; $blue,
    # The number of elements in each array.
    size =&gt; $size
  }
</pre> <h3>Video Mode</h3>
<pre>  $vidmode_hash = glfwGetVideoMode($monitor)
  @vidmodes = glfwGetVideoModes($monitor);  # elements are vid mode hashes
</pre>
<p>where</p>

<pre>  $vidmode_hash = {
    # The width, in screen coordinates, of the video mode.
    width =&gt; $width,
    # The height, in screen coordinates, of the video mode.
    height =&gt; $height,
    # The bit depth of the red channel of the video mode.
    redBits =&gt; $redBits,
    # The bit depth of the green channel of the video mode.
    greenBits =&gt; $greenBits,
    # The bit depth of the blue channel of the video mode.
    blueBits =&gt; $blueBitsm,
    # The refresh rate, in Hz, of the video mode.
    refreshRate =&gt; $refreshRate
  }
</pre> <h3>Windows and Interaction</h3>
<pre>  $monitor = glfwGetWindowMonitor($window); # monitor of full screen window or undef?
  $window = glfwCreateWindow($width, $height, $title, $monitor or NULL, $share_window or NULL)
  glfwSetWindowMonitor($window, $monitor, $xpos, $ypos, $width, $height, $refreshRate)
  $window = glfwGetCurrentContext()
  $value = glfwGetInputMode($window, $mode)
  $pressed = glfwGetKey($window, $key)
  $pressed = glfwGetMouseButton($window, $button)
  $value = glfwGetWindowAttrib($window, $attrib)
  $value = glfwWindowShouldClose($window)
  glfwDestroyWindow($window)
  glfwFocusWindow($window)
  $string = glfwGetClipboardString($window)
  ($xpos, $ypos) = glfwGetCursorPos($window)
  ($width, $height) = glfwGetFramebufferSize($window)
  ($left, $top, $right, $bottom) = glfwGetWindowFrameSize($window)
  ($xpos, $ypos) = glfwGetWindowPos($window)
  ($width, $height) = glfwGetWindowSize($window)
  glfwHideWindow($window)
  glfwIconifyWindow($window)
  glfwMakeContextCurrent($window)
  glfwMaximizeWindow($window)
  glfwRestoreWindow($window)
  glfwSetClipboardString($window, $string)
  glfwSetCursorPos($window, $xpos, $ypos)
  glfwSetInputMode($window, $mode, $value)
  glfwSetWindowAspectRatio($window, $numer, $denom)
  glfwSetWindowPos($window, $xpos, $ypos)
  glfwSetWindowShouldClose($window, $value)
  glfwSetWindowSize($window, $width, $height)
  glfwSetWindowSizeLimits($window, $minwidth, $minheight, $maxwidth, $maxheight)
  glfwSetWindowTitle($window, $title)
  glfwSetWindowUserPointer($window, $ref)
  glfwShowWindow($window)
  glfwSwapBuffers($window)
  $ref = glfwGetWindowUserPointer($window)
  glfwDefaultWindowHints()
  ($major, $minor, $rev) = glfwGetVersion()
  glfwPollEvents()
  glfwPostEmptyEvent()
  glfwSetTime($time)
  glfwSwapInterval($interval)
  glfwTerminate()
  glfwWaitEvents()
  glfwWaitEventsTimeout($timeout)
  glfwWindowHint($hint, $value)
  $name = glfwGetJoystickName($joy)
  $name = glfwGetKeyName($key, $scancode)
  $version = glfwGetVersionString()
  @axes = glfwGetJoystickAxes($joy)
  @buttons = glfwGetJoystickButtons($joy)
  $status = glfwInit()
  $ispresent = glfwJoystickPresent($joy)
  $time = glfwGetTime()
  $frequency = glfwGetTimerFrequency()
  $timervalue = glfwGetTimerValue()
  $supported = glfwVulkanSupported()
</pre> <h3>GLFW OpenGL Extension checks are not implemented</h3>
<pre>  glfwExtensionSupported
  glfwGetProcAddress
</pre> <h3>Vulkan not implemented</h3>
<pre>  glfwGetRequiredInstanceExtensions
  glfwGetInstanceProcAddress
  glfwGetPhysicalDevicePresentationSupport
  glfwCreateWindowSurface
</pre> <h2>SEE ALSO</h2>
<p>See the OpenGL::Modern module for the perl bindings for modern OpenGL APIs and the original perl OpenGL module bindings for OpenGL 1.x-2 with and some extensions.</p>
<p>Please use the Perl OpenGL mailing list at sf.net &lt;https://sourceforge.net/p/pogl/mailman/?source=navbar&gt; ask questions, provide feedback or to discuss OpenGL::GLFW.</p>
<p>Perl OpenGL IRC is at #pogl on irc.perl.org and may also be used for GLFW topics.</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &lt;chm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2017 by Chris Marshall, &lt;chm@cpan.org&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.1 or, at your option, any later version of Perl 5 you may have available.</p>

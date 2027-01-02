---
title: "weston-drm(7)"
name: "weston-drm"
section: "7"
letter: "w"
url: "/docs/linux/man/7-weston-drm/"
description: "weston-drm – the DRM backend for Weston"
---

<p>weston-drm – the DRM backend for Weston</p> <h2>SYNOPSIS</h2>
<pre><code>weston --backend=drm</code></pre><h2>DESCRIPTION</h2>
<p>The DRM backend is the native Weston backend for systems that support the Linux kernel DRM, kernel mode setting (KMS), and evdev input devices. It is the recommended backend for desktop PCs, and aims to provide the full Wayland experience with the &quot;every frame is perfect&quot; concept. It also relies on the Mesa GBM interface.</p>
<p>With the DRM backend, <b>weston</b> runs without any underlying windowing system. The backend uses the Linux KMS API to detect connected monitors. Monitor hot-plugging is supported. Input devices are found automatically by <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7). Compositing happens mainly in GL ES 2, initialized through EGL, or Vulkan. It is also possible to take advantage of hardware cursors and overlays, when they exist and are functional. Full-screen surfaces will be scanned out directly without compositing, when possible. Hardware accelerated clients are supported via EGL or Vulkan.</p>
<p>The backend chooses the DRM graphics device first based on seat id. If seat identifiers are not set, it looks for the graphics device that was used in boot. If that is not found, it finally chooses the first DRM device returned by <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7). Combining multiple graphics devices is not supported yet.</p>
<p>The DRM backend also supports virtual outputs that are transmitted over an RTP session as a series of JPEG images (RTP payload type 26) to a remote client. Virtual outputs are configured in the <b>remote-output</b> section of <b>weston.ini.</b></p> <h2>CONFIGURATION</h2>
<p>The DRM backend uses the following entries from <b>weston.ini</b>.</p> <h3>Section core</h3>
<dl> 
<dt><b>gbm-format</b>=<i>format</i></dt> 
<dd>Sets the default pixel format for DRM KMS framebuffers. <i>Format</i> can be <b>xrgb8888</b>, <b>xrgb2101010</b>, <b>rgb565</b> or others. Weston recognizes the names of most pixel formats defined by the kernel DRM subsystem in <b>drm_fourcc.h</b> header without the DRM_FORMAT_ prefix. The actually supported pixel formats depend on the DRM driver and hardware, and the renderer used. Using Pixman-renderer, DRM-backend supports <b>xrgb8888</b>, <b>xrgb2101010</b>, <b>rgb565</b> and some of their permutations. The formats supported with GL-renderer or vulkan-renderer depend on the driver implementations. The names are case-insensitive. This setting applies only to outputs in SDR mode, see <b>eotf-mode</b> in <b>weston.ini</b>(5). If the hardware platform supports hardware planes placed under the DRM primary plane type (underlays), specifying <b>argb8888</b> would be needed for Weston to display content lifted into such hardware planes. If not specified, <b>xrgb8888</b> is used. See also <b>gbm-format</b> in <b>output</b> section.</dd> 
<dt><b>pageflip-timeout</b>=<i>milliseconds</i></dt> 
<dd>sets Weston's pageflip timeout in milliseconds. This sets a timer to exit gracefully with a log message and an exit code of 1 in case the DRM driver is non-responsive. Setting it to 0 disables this feature.</dd> 
<dt><b>offload-blend-to-output</b>=<i>true</i></dt> 
<dd>Allow backend to offload the blend-to-output color transformation (whenever possible) instead of performing this transformation in the renderer. Only the DRM-backend is capable of doing that at the moment. Requires color management enabled. Boolean, defaults to <b>false</b>. <p><i>CAVEAT:</i> This may result in loss of color precision and may cause color banding.</p>  </dd>
</dl> <h3>Section output</h3>
<dl> 
<dt><b>name</b>=<i>connector</i></dt> 
<dd>The KMS connector name identifying the output, for instance <i>LVDS1</i>.</dd> 
<dt><b>mode</b>=<i>mode</i></dt> 
<dd>Specify the video mode for the output. The argument <i>mode</i> can be one of the words <b>off</b> to turn the output off, <b>preferred</b> to use the monitor's preferred video mode, or <b>current</b> to use the current video mode and avoid a mode switch. It can also be a resolution as:</dd> 
<dt><b>mode</b>=<i>width</i><b>x</b><i>height</i></dt> 
 
<dt><b>mode</b>=<i>width</i><b>x</b><i>height</i><b>@</b><i>refresh_rate</i></dt> 
<dd>Specify a mode with a given refresh-rate measured in Hz.</dd> 
<dt><b>mode</b>=<i>width</i><b>x</b><i>height</i><b>@</b><i>refresh_rate ratio</i></dt> 
<dd>Here <i>ratio</i> is Picture Aspect-Ratio which can have values as 4:3, 16:9, 64:27, and 256:135. This resolution-format helps to select a CEA mode, if such a video mode is present in the mode-list of the output. <p>CEA defines the timing of a video mode, which is considered as a standard for HDMI spcification and compliance testing. It defines each and every parameter of a video mode, like hactive, vactive, vfront, vback etc., including aspect-ratio information. For CEA modes, the drm layer, stores this aspect-ratio information in user-mode (drmModeModeInfo) flag bits 19-22. For the non-CEA modes a value of 0 is stored in the aspect-ratio flag bits.</p> <p>Each CEA-mode is identified by a unique, Video Identification Code (VIC). For example, VIC=4 is 1280x720@60 aspect-ratio 16:9. This mode will be different than a non-CEA mode 1280x720@60 0:0. When the video mode 1280x720@60 0:0 is applied, since its timing doesn't exactly match with the CEA information for VIC=4, it would be treated as a non-CEA mode. Also, while setting the HDMI-AVI-Inforframe, VIC parameter will be given as '0'. If video mode 1280x720@60 16:9 is applied, its CEA timimgs matches with that of video mode with VIC=4, so the VIC parameter in HDMI-AVI-Infoframe will be set to 4.</p> <p>Many a times, an output may have both CEA and non-CEA modes, which are similar in all resepct, differing only in the aspect-ratio. A user can select a CEA mode by giving the aspect-ratio, along with the other arguments for the mode. By omitting the aspect-ratio, user can specify the non-CEA modes. This helps when certification testing is done, in tests like 7-27, the HDMI-analyzer applies a particular CEA mode, and expects the applied mode to be with exactly same timings, including the aspect-ratio and VIC field.</p> <p>The resolution can also be a detailed mode line as below.</p> </dd> 
<dt><b>mode</b>=<i>dotclock hdisp hsyncstart hsyncend htotal vdisp vsyncstart vsyncend vtotal hflag vflag</i></dt> 
<dd>Use the given detailed mode line as the video mode for this output. The definition is the same as in <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5), and <b><a href="/docs/linux/man/1-cvt/">cvt</a></b>(1) can generate detailed mode lines.</dd> 
<dt><b>transform</b>=<i>transform</i></dt> 
<dd>Transform for the output, which can be rotated in 90-degree steps and possibly flipped. Possible values are <b>normal</b>, <b>rotate-90</b>, <b>rotate-180</b>, <b>rotate-270</b>, <b>flipped</b>, <b>flipped-rotate-90</b>, <b>flipped-rotate-180</b>, and <b>flipped-rotate-270</b>.</dd> 
<dt><b>gbm-format</b>=<i>format</i></dt> 
<dd>Set the DRM KMS framebuffer format for this specific output. If not set, the value from <b>gbm-format</b> option in <b>core</b> section is used for SDR mode outputs and <b>xrgb2101010</b> for other modes. For the possible values for <i>format</i> see <b>gbm-format</b> option in <b>core</b> section. For SDR mode, see <b>eotf-mode</b> in <b>weston.ini</b>(7).</dd> 
<dt><b>pixman-shadow</b>=<i>boolean</i></dt> 
<dd>If using the Pixman-renderer, use shadow framebuffers. Defaults to <b>true</b>.</dd> 
<dt><b>clone-of</b>=<i>name</i></dt> 
<dd>Make this output (connector) a clone of another. The argument <i>name</i> is the <b>name</b> value of another output section. The referred to output section must exist. When this key is present in an output section, all other keys have no effect on the configuration.</dd> 
<dt><b>force-on</b>=<i>true</i></dt> 
<dd>Force the output to be enabled even if the connector is disconnected. Defaults to false. Note that <b>mode=off</b> will override <b>force-on=true</b>. When a connector is disconnected, there is no EDID information to provide a list of video modes. Therefore a forced output should also have a detailed mode line specified.</dd> 
<dt><b>max-bpc</b>=<i>N</i></dt> 
<dd>Set &quot;<b>max bpc</b>&quot; KMS property to value <i>N</i>, silently clamped to the hardware driver supported range. This artificially limits the driver chosen link bits-per-channel which may be useful for working around sink hardware (e.g. monitor) limitations. The default is 16 which is practically unlimited. If you need to work around hardware issues, try a lower value like 8. A value of 0 means that the current max bpc will be reprogrammed.  </dd>
</dl> <h3>Section remote-output</h3>
<dl> 
<dt><b>name</b>=<i>name</i></dt> 
<dd>Specify unique name for the output.</dd> 
<dt><b>mode</b>=<i>mode</i></dt> 
<dd>Specify the video mode for the output. The argument <i>mode</i> is a resolution setting, such as:</dd> 
<dt><b>mode</b>=<i>widthxheight</i></dt> 
 
<dt><b>mode</b>=<i>widthxheight@refresh_rate</i></dt> 
<dd>If refresh_rate is not specified it will default to a 60Hz.</dd> 
<dt><b>host</b>=<i>host</i></dt> 
<dd>Specify the host name or IP Address that the remote output will be transmitted to.</dd> 
<dt><b>port</b>=<i>port</i></dt> 
<dd>Specify the port number to transmit the remote output to. Usable port range is 1-65533.</dd> 
<dt><b>gst-pipeline</b>=<i>pipeline</i></dt> 
<dd>Specify the gstreamer pipeline. It is necessary that source is appsrc, its name is &quot;src&quot;, and sink name is &quot;sink&quot; in <i>pipeline.</i> Ignore port and host configuration if the gst-pipeline is specified.  </dd>
</dl> <h2>OPTIONS</h2>
<p>When the DRM backend is loaded, <b>weston</b> will understand the following additional command line options.</p>
<dl> 
<dt><b>--current-mode</b></dt> 
<dd>By default, use the current video mode of all outputs, instead of switching to the monitor preferred mode.</dd> 
<dt><b>--drm-device</b>=<i>cardN</i></dt> 
<dd>Use the DRM device <i>cardN</i> for rendering and output instead of the default heuristics based on seat assignments and boot VGA status. For example, use <b>card0</b>.</dd> 
<dt><b>--additional-devices</b>=<i>cardN</i></dt> 
<dd>Comma separated list of secondary DRM devices <i>cardM,cardN</i> that will only be used as outputs, but not for rendering. For example, use <b>card1,card2</b>.</dd> 
<dt><b>--seat</b>=<i>seatid</i></dt> 
<dd>Use graphics and input devices designated for seat <i>seatid</i> instead of the seat defined in the environment variable <b>XDG_SEAT</b>. If neither is specified, seat0 will be assumed.</dd> 
<dt><b>--continue-without-input</b></dt> 
<dd>Allow Weston to start without input devices. Used for testing purposes.</dd> 
<dt><b>--disable-drm-state-reuse</b></dt> 
<dd>Force-rebuild the DRM state on every frame (only available in combination with --debug). Used for testing purposes.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>WESTON_LIBINPUT_LOG_PRIORITY</b></dt> 
<dd>The minimum libinput verbosity level to be printed to Weston's log. Valid values are <b>debug</b>, <b>info</b>, and <b>error</b>. Default is <b>info</b>.</dd> 
<dt><b>XDG_SEAT</b></dt> 
<dd>The seat Weston will start on, unless overridden on the command line.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>weston</b>(1)</p>

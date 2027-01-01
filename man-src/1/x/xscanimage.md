---
title: "xscanimage(1)"
name: "xscanimage"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscanimage/"
description: "xscanimage – scan an image"
---

<p>xscanimage – scan an image</p> <h2>SYNOPSIS</h2>
<pre><code>xscanimage [--version|-V] [--help|-h] [--display d] [--no-xshm] [--sync] [devicename]</code></pre><h2>DESCRIPTION</h2>
<p><b>xscanimage</b> provides a graphical user-interface to control an image acquisition device such as a flatbed scanner or a camera. It allows previewing and scanning individual images and can be invoked either directly from the command-line or through The GIMP image manipulation program. In the former case, <b>xscanimage</b> acts as a stand-alone program that saves acquired images in a suitable PNM format (PBM for black-and-white images, PGM for grayscale images, and PPM for color images). In the latter case, the images are directly passed to The GIMP for further processing.</p>
<p><b>xscanimage</b> accesses image acquisition devices through the SANE (Scanner Access Now Easy) interface. The list of available devices depends on installed hardware and configuration. When invoked without an explicit devicename argument, <b>xscanimage</b> presents a dialog listing of all known and available devices. If the environment variable SANE_DEFAULT_DEVICE is set to the devicename, the device is preselected in the dialog. To access an available device that is not known to the system, the devicename must be specified explicitly. The format of devicename is backendname:devicefile (e.g. umax:/dev/sga).</p> <h2>RUNNING UNDER THE GIMP</h2>
<p>To run <b>xscanimage</b> under the <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1), simply copy it to one of the <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) plug-ins directories. If you want to conserve disk-space, you can create a symlink instead. For example, for gimp-1.0.x the command</p>
<p>ln -s @BINDIR@/xscanimage ~/.gimp/plug-ins/</p>
<p>and for gimp-1.2.x the command</p>
<p>ln -s @BINDIR@/xscanimage ~/.gimp-1.2/plug-ins/</p>
<p>adds a symlink for the <b>xscanimage</b> binary to the user's plug-ins directory. After creating this symlink, <b>xscanimage</b> will be queried by <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) the next time it's invoked. From then on, <b>xscanimage</b> can be invoked through &quot;File-&gt;Acquire-&gt;Xscanimage-&gt;Device dialog...&quot; menu entry.</p>
<p>You'll also find that the &quot;File-&gt;Acquire-&gt;Xscanimage&quot; menu contains short-cuts to the SANE devices that were available at the time <b>xscanimage</b> was queried. For example, the first PNM pseudo-device is typically available as the short-cut &quot;File-&gt;Acquire-&gt;Xscanimage-&gt;pnm:0&quot;. Note that <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) caches these short-cuts in ~/.gimp/pluginrc. Thus, when the list of available devices changes (e.g., a new scanner is installed), then it is typically desirable to rebuild this cache. To do this, you can either <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) the <b>xscanimage</b> binary (e.g., &quot;touch @BINDIR@/xscanimage&quot;) or delete the plug-ins cache (e.g., &quot;rm ~/.gimp/plug-ins&quot;). Either way, invoking <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) afterwards will cause the pluginrc to be rebuilt.</p> <h2>OPTIONS</h2>
<p>If the <b>--version (-V)</b> option is given, <b>xscanimage</b> will output its version number.</p>
<p>The <b>--help (-h)</b> flag prints a short summary of options.</p>
<p>The <b>--display</b> flag selects the X11 display used to present the graphical user-interface (see <b>X</b>(1) for details).</p>
<p>The <b>--no-xshm</b> flag requests not to use shared memory images. Shared memory images usually enhance performance but cause problems with some buggy X11 servers. Unless your X11 server dies when running this program, there is no need or advantage to specify this flag.</p>
<p>The <b>--sync</b> flag requests a synchronous connection with the X11 server. This is for debugging purposes only.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEFAULT_DEVICE</b></dt> 
<dd>The default device-name. Example: SANE_DEFAULT_DEVICE=&quot;hp:/dev/scanner&quot;.</dd> 
<dt><b>SANE_DEBUG_XSCANIMAGE</b></dt> 
<dd>This environment variable controls the debug level xscanimage. Higher debug levels increase the verbosity of the output. <p> <br/> Value Descsription <br/> 0 print fatal errors <br/> 1 print errors <br/> 2 print warnings <br/> 3 print information messages <br/> 4 print everything</p> <p> <br/> Example: <br/> SANE_DEBUG_XSCANIMAGE=3</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.sane/xscanimage/xscanimage.rc</i></dt> 
<dd>This files holds the user preferences. Normally, this file should not be manipulated directly. Instead, the user should customize the program through the &quot;Preferences&quot; dialog.</dd> 
<dt><i>$HOME/.sane/xscanimage/devicename.rc</i></dt> 
<dd>For each device, there is one rc-file that holds the saved settings for that particular device. Normally, this file should not be manipulated directly. Instead, the user should use the <b>xscanimage</b> interface to select appropriate values and then save the device settings using the &quot;Preferences-&gt;Save Device Settings&quot; menubar entry.</dd> 
<dt><i>$HOME/.sane/preview-devicename.ppm</i></dt> 
<dd>After acquiring a preview, <b>xscanimage</b> normally saves the preview image in this device-specific file. Thus, next time the program is started up, the program can present the old preview image. This feature can be turned off through the &quot;Preferences-&gt;Preview Options...&quot; dialog.</dd> 
<dt><i>@DATADIR@/sane-style.rc</i></dt> 
<dd>This system-wide file controls the aspects of the user-interface such as colors and fonts. It is a GTK style file and provides fine control over the visual aspects of the user-interface.</dd> 
<dt><i>$HOME/.sane/sane-style.rc</i></dt> 
<dd>This file serves the same purpose as the system-wide style file. If present, it takes precedence over the system wide style file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-sane/">sane</a>(7), <a href="/docs/linux/man/1-gimp/">gimp</a>(1), <a href="/docs/linux/man/1-xcam/">xcam</a>(1), <a href="/docs/linux/man/1-scanimage/">scanimage</a>(1), <a href="/docs/linux/man/1-scanadf/">scanadf</a>(1), <a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a>(5), <a href="/docs/linux/man/5-sane-dll/">sane-dll</a>(5), <a href="/docs/linux/man/5-sane-net/">sane-net</a>(5), sane-&quot;backendname&quot;(5)</p> <h2>AUTHOR</h2>
<p>Tristan Tarrant, Andreas Beck, David Mosberger, and Henning Meier-Geinitz</p>

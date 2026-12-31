---

title: "xsane(1)"
name: "xsane"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsane/"
description: "xsane – scanner frontend for SANE"
---

<p>xsane – scanner frontend for SANE</p> <h2>SYNOPSIS</h2>
<pre><code>xsane [--version|-v] [--license|-l] [--device-settings file |-d file] [--viewer|-V] [--save|-s] [--copy|-c] [--fax|-f] [--mail|-m] [--no-mode-selection|-n] [--Fixed|-F] [--Resizable|-R] [--print-filenames|-p] [--force-filename name |-N name] [--display d] [--sync] [devicename]</code></pre><h2>DESCRIPTION</h2>
<p><b>xsane</b> provides a graphical user-interface to control an image acquisition device such as a flatbed scanner. It allows previewing and scanning individual images and can be invoked either directly from the command-line or through The GIMP image manipulation program. In the former case, <b>xsane</b> acts as a stand-alone program that saves acquired images in a suitable PNM format (PBM for black-and-white images, PGM for grayscale images, and PPM for color images) or converts the image to JPEG, PNG, PS or TIFF. In the latter case, the images are directly passed to The GIMP for further processing.</p>
<p><b>xsane</b> accesses image acquisition devices through the SANE (Scanner Access Now Easy) interface. The list of available devices depends on installed hardware and configuration. When invoked without an explicit devicename argument, <b>xsane</b> presents a dialog listing all known and available devices. To access an available device that is not known to the system, the devicename must be specified explicitly. The format of devicename is backendname:devicefile (eg: umax:/dev/sga).</p> <h2>RUNNING UNDER THE GIMP</h2>
<p>To run <b>xsane</b> under the <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1), you should at first make sure that xsane is compiled with gimp support by entering &quot;xsane -v&quot; on a shell. If xsane is compiled with gimp support then simply set a symbolic link from the xsane-binary to one of the <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) plug-ins directories. For example, for gimp-1.0.x the command</p>

<p>ln -s /usr/bin/xsane ~/.gimp/plug-ins/</p>
<p>for gimp 1.2.x the command:</p>

<p>ln -s /usr/bin/xsane ~/.gimp-1.2/plug-ins/</p>
<p>and for gimp 2.0.x the command:</p>

<p>ln -s /usr/bin/xsane ~/.gimp-2.0/plug-ins/</p>
<p>adds a symlink for the <b>xsane</b> binary to the user's plug-ins directory. After creating this symlink, <b>xsane</b> will be queried by <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) the next time it's invoked. From then on, <b>xsane</b> can be invoked through &quot;Xtns-&gt;XSane-&gt;Device dialog...&quot; (gimp-1.0.x) or through &quot;File-&gt;Acquire-&gt;XSane-&gt;Device dialog...&quot; (gimp-1.2.x and 2.0.x) menu entry.</p>
<p>You'll also find that the &quot;Xtns-&gt;XSane&quot; or &quot;File-&gt;Acquire-&gt;XSane&quot; menu contains short-cuts to the SANE devices that were available at the time the <b>xsane</b> was queried. Note that <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) caches these short-cuts in ~/.gimp/pluginrc. Thus, when the list of available devices changes (e.g., a new scanner is installed or the device of the scanner has changed), then it is typically desirable to rebuild this cache. To do this, you can either <b><a href="/docs/linux/man/1-touch/">touch</a></b>(1) the <b>xsane</b> binary (e.g., &quot;touch /usr/bin/xsane&quot;) or delete the plugin cache (e.g., &quot;rm ~/.gimp/pluginrc&quot;). Either way, invoking <b><a href="/docs/linux/man/1-gimp/">gimp</a></b>(1) afterwards will cause the pluginrc to be rebuilt.</p>
<p>When <b>xsane</b> is started from the <b>gimp</b> then it is not possible to add a devicename explicitly. You have to make the devices known to the system by configuring <b>sane-dll, sane-net</b> and <b>saned.</b></p>
 <h2>OPTIONS</h2>
<p>If the <b>--version</b> or <b>-v</b> flag is given xsane prints a version information, some information about gtk+ and gimp version it is compiled against and lists the supported file formats, then it exits.</p>
<p>when the <b>--license</b> or <b>-l</b> flag is given xsane prints license information and exits.</p>
<p>The <b>--device-settings</b> or <b>-d</b> flag reads the next option as default filename for device settings. The extension &quot;.drc&quot; must not be included.</p>
<p>The <b>--viewer</b> or <b>-V</b> flag forces xsane to start in viewer mode.</p>
<p>The <b>--save</b> or <b>-s</b> flag forces xsane to start in save mode.</p>
<p>The <b>--copy</b> or <b>-c</b> flag forces xsane to start in copy mode.</p>
<p>The <b>--fax</b> or <b>-f</b> flag forces xsane to start in fax mode.</p>
<p>The <b>--mail</b> or <b>-m</b> flag forces xsane to start in mail mode.</p>
<p>The <b>--no-mode-selection</b> or <b>-n</b> flag disables the menu for xsane mode selection (viewer, save, copy, fax, mail).</p>
<p>If the <b>--Fixed</b> or <b>-F</b> flag is given then xsane uses a fixed, non resizable main window. The flag overwrites the preferences value.</p>
<p>If the <b>--Resizable</b> or <b>-R</b> flag is given then xsane uses a scrolled and resizable main window. The flag overwrites the preferences value.</p>
<p>If <b>--print-filenames</b> or <b>-p</b> flag is given then xsane prints the names of created files to the standard output.</p>
<p>When the flag <b>--force-filename</b> or <b>-N</b> is given then xsane reads the next option as default image filename. The name should be of the format &quot;name-001.ext&quot;. (or any other number instead of 001) that 001 part will be used as a filename counter if xsane is so configured. Beware that the number of digits must correspond to the configuration of xsane. The selection box for filenames is disabled. This option normally should be used with the option <b>--no-mode-selection</b> and <b>--save.</b></p>
<p>The <b>--display</b> flag selects the X11 display used to present the graphical user-interface (see <b>X</b>(1) for details).</p>
<p>The <b>--sync</b> flag requests a synchronous connection with the X11 server. This is for debugging purposes only.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>SANE_DEFAULT_DEVICE</i></dt> 
<dd>is used to preselect the device in the device dialog. This way you only have to accept the device (&lt;ENTER&gt; or OK-Button).  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.sane/xsane/xsane.rc</i></dt> 
<dd>This files holds the user preferences. Normally, this file should not be manipulated directly. Instead, the user should customize the program through the &quot;Preferences&quot; menu.</dd> 
<dt><i>$HOME/.sane/xsane/devicename.rc</i></dt> 
<dd>For each device, there is one rc-file that holds the saved settings for that particular device. Normally, this file should not be manipulated directly. Instead, the user should use the <b>xsane</b> interface to select appropriate values and then save the device settings using the &quot;Preferences-&gt;Save Device Settings&quot; menubar entry.</dd> 
<dt><i>/usr/share/sane/xsane/xsane-style.rc</i></dt> 
<dd>This system-wide file controls the aspects of the user-interface such as colors and fonts. It is a GTK style file and provides fine control over the visual aspects of the user-interface.</dd> 
<dt><i>$HOME/.sane/xsane/xsane-style.rc</i></dt> 
<dd>This file serves the same purpose as the system-wide style file. If present, it takes precedence over the system wide style file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gimp/">gimp</a>(1), xscanimage(1), <a href="/docs/linux/man/1-scanimage/">scanimage</a>(1), <a href="/docs/linux/man/5-sane-dll/">sane-dll</a>(5), <a href="/docs/linux/man/5-sane-net/">sane-net</a>(5), saned(1), <a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a>(5), <a href="/docs/linux/man/5-sane-usb/">sane-usb</a>(5), sane-&quot;backendname&quot;(5)</p> <h2>AUTHOR</h2>
<p>Oliver Rauch &lt;Oliver.Rauch@rauch-domain.de&gt;</p>

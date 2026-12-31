---

title: "xcam(1)"
name: "xcam"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xcam/"
description: "xcam – a graphical camera frontend for SANE"
---

<p>xcam – a graphical camera frontend for SANE</p> <h2>SYNOPSIS</h2>
<pre><code>xcam [--buffer|-B] [--version|-V] [--help|-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>xcam</b> provides a graphical user-interface to control an image acquisition device such as a flatbed scanner or a camera. It allows scanning individual images and can be invoked directly from the command-line.</p>
<p><b>xcam</b> acts as a stand-alone program that saves acquired images in a suitable PNM format (PBM for black-and-white images, PGM for grayscale images, and PPM for color images).</p>
<p><b>xcam</b> accesses image acquisition devices through the SANE (Scanner Access Now Easy) interface. The list of available devices depends on installed hardware and configuration.</p>
<p><b>xcam</b> presents a menu listing of all known and available devices.</p>
 <h2>OPTIONS</h2>
<p>If the <b>--Buffer (-B)</b> option is given, <b>xcam</b> will use a 1024 kByte input buffer instead of the default 32 kByte.</p>
<p>If the <b>--version (-V)</b> option is given, <b>xcam</b> will output its version number.</p>
<p>The <b>--help (-h)</b> flag prints a short summary of options.</p>
<dl> 
<dt><b>SANE_DEBUG_XCAM</b></dt> 
<dd>This environment variable controls the debug level of xcam. Higher debug levels increase the verbosity of the output. <p> <br/> Value Descsription <br/> 0 print fatal errors <br/> 1 print errors <br/> 2 print warnings <br/> 3 print information messages <br/> 4 print everything</p> <p> <br/> Example: <br/> SANE_DEBUG_XCAM=3</p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.sane/xcam/devicename.rc</i></dt> 
<dd>For each device, there is one rc-file that holds the saved settings for that particular device. Normally, this file should not be manipulated directly. Instead, the user should use the <b>xcam</b> interface to select appropriate values and then save the device settings using the &quot;Preferences-&gt;Save as default settings&quot; menubar entry.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-sane/">sane</a>(7), xscanimage(1), <a href="/docs/linux/man/1-scanimage/">scanimage</a>(1), <a href="/docs/linux/man/5-sane-dll/">sane-dll</a>(5) and the backend manpages</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang</p>
<p>Gerard Klaver (2005 update)</p>

---
title: "radeon(4)"
name: "radeon"
section: "4"
letter: "r"
url: "/docs/linux/man/4-radeon/"
description: "radeon – ATI/AMD RADEON video driver"
---

<p>radeon – ATI/AMD RADEON video driver</p> <h2>SYNOPSIS</h2>
<pre><code>Section "Device"
  Identifier "devname"
  Driver "radeon"
  ...
EndSection</code></pre><h2>DESCRIPTION</h2>
<p><b>radeon</b> is an Xorg driver for ATI/AMD RADEON-based video cards with the following features:</p>

<dl> 
<dt>•</dt> 
<dd>Full support for 8-, 15-, 16- and 24-bit pixel depths, and for 30-bit depth on Linux 3.16 and later;</dd> 
<dt>•</dt> 
<dd>RandR 1.2 and RandR 1.3 support;</dd> 
<dt>•</dt> 
<dd>Full EXA 2D acceleration;</dd> 
<dt>•</dt> 
<dd>Textured XVideo acceleration including anti-tearing support (Bicubic filtering only available on R/RV3xx, R/RV/RS4xx, R/RV5xx, and RS6xx/RS740);</dd> 
<dt>•</dt> 
<dd>3D acceleration;</dd>
</dl> <h2>SUPPORTED HARDWARE</h2>
<p>The <b>radeon</b> driver supports PCI, AGP, and PCIe video cards based on the following ATI/AMD chips (note: list is non-exhaustive):</p>

<dl> 
<dt><b>R100</b></dt> 
<dd>Radeon 7200</dd> 
<dt><b>RV100</b></dt> 
<dd>Radeon 7000(VE), M6, RN50/ES1000</dd> 
<dt><b>RS100</b></dt> 
<dd>Radeon IGP320(M)</dd> 
<dt><b>RV200</b></dt> 
<dd>Radeon 7500, M7, FireGL 7800</dd> 
<dt><b>RS200</b></dt> 
<dd>Radeon IGP330(M)/IGP340(M)</dd> 
<dt><b>RS250</b></dt> 
<dd>Radeon Mobility 7000 IGP</dd> 
<dt><b>R200</b></dt> 
<dd>Radeon 8500, 9100, FireGL 8800/8700</dd> 
<dt><b>RV250</b></dt> 
<dd>Radeon 9000PRO/9000, M9</dd> 
<dt><b>RV280</b></dt> 
<dd>Radeon 9200PRO/9200/9200SE/9250, M9+</dd> 
<dt><b>RS300</b></dt> 
<dd>Radeon 9100 IGP</dd> 
<dt><b>RS350</b></dt> 
<dd>Radeon 9200 IGP</dd> 
<dt><b>RS400/RS480</b></dt> 
<dd>Radeon XPRESS 200(M)/1100 IGP</dd> 
<dt><b>R300</b></dt> 
<dd>Radeon 9700PRO/9700/9500PRO/9500/9600TX, FireGL X1/Z1</dd> 
<dt><b>R350</b></dt> 
<dd>Radeon 9800PRO/9800SE/9800, FireGL X2</dd> 
<dt><b>R360</b></dt> 
<dd>Radeon 9800XT</dd> 
<dt><b>RV350</b></dt> 
<dd>Radeon 9600PRO/9600SE/9600/9550, M10/M11, FireGL T2</dd> 
<dt><b>RV360</b></dt> 
<dd>Radeon 9600XT</dd> 
<dt><b>RV370</b></dt> 
<dd>Radeon X300, M22</dd> 
<dt><b>RV380</b></dt> 
<dd>Radeon X600, M24</dd> 
<dt><b>RV410</b></dt> 
<dd>Radeon X700, M26 PCIe</dd> 
<dt><b>R420</b></dt> 
<dd>Radeon X800 AGP</dd> 
<dt><b>R423/R430</b></dt> 
<dd>Radeon X800, M28 PCIe</dd> 
<dt><b>R480/R481</b></dt> 
<dd>Radeon X850 PCIe/AGP</dd> 
<dt><b>RV505/RV515/RV516/RV550</b></dt> 
<dd>Radeon X1300/X1400/X1500/X1550/X2300</dd> 
<dt><b>R520</b></dt> 
<dd>Radeon X1800</dd> 
<dt><b>RV530/RV560</b></dt> 
<dd>Radeon X1600/X1650/X1700</dd> 
<dt><b>RV570/R580</b></dt> 
<dd>Radeon X1900/X1950</dd> 
<dt><b>RS600/RS690/RS740</b></dt> 
<dd>Radeon X1200/X1250/X2100</dd> 
<dt><b>R600</b></dt> 
<dd>Radeon HD 2900</dd> 
<dt><b>RV610/RV630</b></dt> 
<dd>Radeon HD 2400/2600/2700/4200/4225/4250</dd> 
<dt><b>RV620/RV635</b></dt> 
<dd>Radeon HD 3410/3430/3450/3470/3650/3670</dd> 
<dt><b>RV670</b></dt> 
<dd>Radeon HD 3690/3850/3870</dd> 
<dt><b>RS780/RS880</b></dt> 
<dd>Radeon HD 3100/3200/3300/4100/4200/4250/4290</dd> 
<dt><b>RV710/RV730</b></dt> 
<dd>Radeon HD 4330/4350/4550/4650/4670/5145/5165/530v/545v/560v/565v</dd> 
<dt><b>RV740/RV770/RV790</b></dt> 
<dd>Radeon HD 4770/4730/4830/4850/4860/4870/4890</dd> 
<dt><b>CEDAR</b></dt> 
<dd>Radeon HD 5430/5450/6330/6350/6370</dd> 
<dt><b>REDWOOD</b></dt> 
<dd>Radeon HD 5550/5570/5650/5670/5730/5750/5770/6530/6550/6570</dd> 
<dt><b>JUNIPER</b></dt> 
<dd>Radeon HD 5750/5770/5830/5850/5870/6750/6770/6830/6850/6870</dd> 
<dt><b>CYPRESS</b></dt> 
<dd>Radeon HD 5830/5850/5870</dd> 
<dt><b>HEMLOCK</b></dt> 
<dd>Radeon HD 5970</dd> 
<dt><b>PALM</b></dt> 
<dd>Radeon HD 6310/6250</dd> 
<dt><b>SUMO/SUMO2</b></dt> 
<dd>Radeon HD 6370/6380/6410/6480/6520/6530/6550/6620</dd> 
<dt><b>BARTS</b></dt> 
<dd>Radeon HD 6790/6850/6870/6950/6970/6990</dd> 
<dt><b>TURKS</b></dt> 
<dd>Radeon HD 6570/6630/6650/6670/6730/6750/6770</dd> 
<dt><b>CAICOS</b></dt> 
<dd>Radeon HD 6430/6450/6470/6490</dd> 
<dt><b>CAYMAN</b></dt> 
<dd>Radeon HD 6950/6970/6990</dd> 
<dt><b>ARUBA</b></dt> 
<dd>Radeon HD 7000 series</dd> 
<dt><b>TAHITI</b></dt> 
<dd>Radeon HD 7900 series</dd> 
<dt><b>PITCAIRN</b></dt> 
<dd>Radeon HD 7800 series</dd> 
<dt><b>VERDE</b></dt> 
<dd>Radeon HD 7700 series</dd> 
<dt><b>OLAND</b></dt> 
<dd>Radeon HD 8000 series</dd> 
<dt><b>HAINAN</b></dt> 
<dd>Radeon HD 8000 series</dd> 
<dt><b>BONAIRE</b></dt> 
<dd>Radeon HD 7790 series</dd> 
<dt><b>KAVERI</b></dt> 
<dd>KAVERI APUs</dd> 
<dt><b>KABINI</b></dt> 
<dd>KABINI APUs</dd> 
<dt><b>HAWAII</b></dt> 
<dd>Radeon R9 series</dd> 
<dt><b>MULLINS</b></dt> 
<dd>MULLINS APUs</dd>
</dl> <h2>CONFIGURATION DETAILS</h2>
<p>Please refer to <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for general configuration details. This section only covers configuration details specific to this driver.</p>
<p>The following driver <b>Options</b> are supported:</p>
<dl> 
<dt><b>Option &quot;SWcursor&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Selects software cursor. The default is <b>off.</b></dd> 
<dt><b>Option &quot;Accel&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enables or disables all hardware acceleration. <br/> The default is <b>on.</b></dd> 
<dt><b>Option &quot;ZaphodHeads&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Specify the RandR output(s) to use with zaphod mode for a particular driver instance. If you use this option you must use this option for all instances of the driver. <br/> For example: <b>Option &quot;ZaphodHeads&quot; &quot;LVDS,VGA-0&quot;</b> will assign xrandr outputs LVDS and VGA-0 to this instance of the driver.</dd> 
<dt><b>Option &quot;ColorTiling&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>The framebuffer can be addressed either in linear or tiled mode. Tiled mode can provide significant performance benefits with 3D applications. Tiling will be disabled if the drm module is too old or if the current display configuration does not support it. On R600+ this enables 1D tiling mode. <br/> The default value is <b>on</b> for R/RV3XX, R/RV4XX, R/RV5XX, RS6XX, RS740, R/RV6XX, R/RV7XX, RS780, RS880, EVERGREEN, CAYMAN, ARUBA, Southern Islands, and Sea Islands and <b>off</b> for R/RV/RS1XX, R/RV/RS2XX, RS3XX, and RS690/RS780/RS880 when fast fb feature is enabled.</dd> 
<dt><b>Option &quot;ColorTiling2D&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>The framebuffer can be addressed either in linear, 1D, or 2D tiled modes. 2D tiled mode can provide significant performance benefits over 1D tiling with 3D applications. Tiling will be disabled if the drm module is too old or if the current display configuration does not support it. KMS ColorTiling2D is only supported on R600 and newer chips and requires Mesa 9.0 or newer for R6xx-ARUBA, Mesa 9.2 or newer for Southern Islands, and Mesa 10.1 or newer for Sea Islands. <br/> The default value is <b>on</b> for R/RV6XX, R/RV7XX, RS780, RS880, EVERGREEN, CAYMAN, ARUBA, Southern Islands, and Sea Islands.</dd> 
<dt><b>Option &quot;DRI&quot; &quot;</b><i>integer</i><b>&quot;</b></dt> 
<dd>Define the maximum level of DRI to enable. Valid values are 2 for DRI2 or 3 for DRI3. The default is <b>3 for DRI3</b> if the Xorg version is &gt;= 1.18.3 and glamor is enabled, otherwise <b>2 for DRI2. Note:</b> DRI3 may not work correctly in all cases with EXA, enable at your own risk.</dd> 
<dt><b>Option &quot;EnablePageFlip&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Enable DRI2 page flipping. The default is <b>on.</b> Pageflipping is supported on all radeon hardware.</dd> 
<dt><b>Option &quot;TearFree&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Set the default value of the per-output 'TearFree' property, which controls tearing prevention using the hardware page flipping mechanism. TearFree is on for any CRTC associated with one or more outputs with TearFree on. Two separate scanout buffers need to be allocated for each CRTC with TearFree on. If this option is set, the default value of the property is 'on' or 'off' accordingly. If this option isn't set, the default value of the property is <b>auto,</b> which means that TearFree is on for rotated outputs, outputs with RandR transforms applied and for RandR 1.4 secondary outputs, otherwise off.</dd> 
<dt><b>Option &quot;AccelMethod&quot; &quot;</b><i>string</i><b>&quot;</b></dt> 
<dd>Chooses between available acceleration architectures. Valid values are <b>EXA</b> (for pre-TAHITI GPUs) and <b>glamor</b> (for R300 or higher). The default is <b>glamor</b> with R600 or newer (with Xorg &gt;= 1.18.3, otherwise with TAHITI or newer), otherwise <b>EXA.</b>  </dd>
</dl>
<p>The following driver <b>Options</b> are supported for <b>glamor</b> :</p>
<dl> 
<dt><b>Option &quot;ShadowPrimary&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This option enables a so-called &quot;shadow primary&quot; buffer for fast CPU access to pixel data, and separate scanout buffers for each display controller (CRTC). This may improve performance for some 2D workloads, potentially at the expense of other (e.g. 3D, video) workloads. Note in particular that enabling this option currently disables page flipping. The default is <b>off.</b>  </dd>
</dl>
<p>The following driver <b>Options</b> are supported for <b>EXA</b> :</p>
<dl> 
<dt><b>Option &quot;EXAVSync&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This option attempts to avoid tearing by stalling the engine until the display controller has passed the destination region. It reduces tearing at the cost of performance and has been known to cause instability on some chips. The default is <b>off.</b></dd> 
<dt><b>Option &quot;EXAPixmaps&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>Under KMS, to avoid thrashing pixmaps in/out of VRAM on low memory cards, we use a heuristic based on VRAM amount to determine whether to allow EXA to use VRAM for non-essential pixmaps. This option allows us to override the heuristic. The default is <b>on</b> with &gt; 32MB VRAM, off with &lt; 32MB or when fast fb feature is enabled for RS690/RS780/RS880.</dd> 
<dt><b>Option &quot;SwapbuffersWait&quot; &quot;</b><i>boolean</i><b>&quot;</b></dt> 
<dd>This option controls the behavior of glXSwapBuffers and glXCopySubBufferMESA calls by GL applications. If enabled, the calls will avoid tearing by making sure the display scanline is outside of the area to be copied before the copy occurs. If disabled, no scanline synchronization is performed, meaning tearing will likely occur. Note that when enabled, this option can adversely affect the framerate of applications that render frames at less than refresh rate.</dd>
<dd>The default value is <b>on.</b>  </dd></dl> <h2>TEXTURED VIDEO ATTRIBUTES</h2>
<p>The driver supports the following X11 Xv attributes for Textured Video. You can use the &quot;xvattr&quot; tool to query/set those attributes at runtime.</p>

<dl> 
<dt><b>XV_VSYNC</b></dt> 
<dd>XV_VSYNC is used to control whether textured adapter synchronizes the screen update to the monitor vertical refresh to eliminate tearing. It has two values: 'off'(0) and 'on'(1). The default is <b>'on'(1).</b>  </dd> 
<dt><b>XV_CRTC</b></dt> 
<dd>XV_CRTC is used to control which display controller (crtc) the textured adapter synchronizes the screen update with when XV_VSYNC is enabled. The default, 'auto'(-1), will sync to the display controller that more of the video is on; when this is ambiguous, the display controller associated with the RandR primary output is preferred. This attribute is useful for things like clone mode where the user can best decide which display should be synced. The default is <b>'auto'(-1).</b>  </dd> 
<dt><b>XV_BICUBIC</b></dt> 
<dd>XV_BICUBIC is used to control whether textured adapter should apply a bicubic filter to smooth the output. It has three values: 'off'(0), 'on'(1) and 'auto'(2). 'off' means never apply the filter, 'on' means always apply the filter and 'auto' means apply the filter only if the X and Y sizes are scaled to more than double to avoid blurred output. Bicubic filtering is not currently compatible with other Xv attributes like hue, contrast, and brightness, and must be disabled to use those attributes. The default is <b>'off'(0).</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), <a href="/docs/linux/man/1-xserver/">Xserver</a>(1), <a href="/docs/linux/man/7-x/">X</a>(7)</p>
<dl> 
<dt> 1.</dt> 
<dd>Wiki page:</dd>
</dl>
<p>https://www.x.org/wiki/radeon</p>
<dl> 
<dt> 2.</dt> 
<dd>Overview about radeon development code:</dd>
</dl>
<p>https://cgit.freedesktop.org/xorg/driver/xf86-video-ati/</p>
<dl> 
<dt> 3.</dt> 
<dd>Mailing list:</dd>
</dl>
<p>https://lists.freedesktop.org/mailman/listinfo/amd-gfx</p>
<dl> 
<dt> 4.</dt> 
<dd>IRC channel:</dd>
</dl>
<p>#radeon on irc.freenode.net</p>
<dl> 
<dt> 5.</dt> 
<dd>Query the bugtracker for radeon bugs:</dd>
</dl>
<p>https://bugs.freedesktop.org/query.cgi?product=xorg&amp;component=Driver/Radeon</p>
<dl> 
<dt> 6.</dt> 
<dd>Submit bugs &amp; patches:</dd>
</dl>
<p>https://bugs.freedesktop.org/enter_bug.cgi?product=xorg&amp;component=Driver/Radeon</p>
 <h2>AUTHORS</h2>
<pre>Authors include:
Rickard E. (Rik) Faith   <i>faith@precisioninsight.com</i>
Kevin E. Martin          <i>kem@freedesktop.org</i>
Alan Hourihane           <i>alanh@fairlite.demon.co.uk</i>
Marc Aurele La France    <i>tsi@xfree86.org</i>
Benjamin Herrenschmidt   <i>benh@kernel.crashing.org</i>
Michel Dänzer            <i>michel@daenzer.net</i>
Alex Deucher             <i>alexdeucher@gmail.com</i>
Bogdan D.                <i>bogdand@users.sourceforge.net</i>
Eric Anholt              <i>eric@anholt.net</i></pre>

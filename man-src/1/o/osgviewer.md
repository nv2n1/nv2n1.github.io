---
title: "osgviewer(1)"
name: "osgviewer"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osgviewer/"
description: "osgviewer – 3D viewer for multiple file formats."
---

<p>osgviewer – 3D viewer for multiple file formats.</p> <h2>SYNOPSIS</h2>
<pre><code>osgviewer [options] filename ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--COMPUTE_NEAR_FAR_MODE</b> &lt;mode&gt;</dt> 
<dd>DO_NOT_COMPUTE_NEAR_FAR | COMPUTE_NEAR_FAR_USING_BOUNDING_VOLUMES | COMPUTE_NEAR_FAR_USING_PRIMITIVES</dd> 
<dt><b>--CullDrawThreadPerContext</b></dt> 
<dd>Select CullDrawThreadPerContext threading model for viewer.</dd> 
<dt><b>--CullThreadPerCameraDrawThreadPerContext</b></dt> 
<dd>Select CullThreadPerCameraDrawThreadPerContext threading model for viewer.</dd> 
<dt><b>--DrawThreadPerContext</b></dt> 
<dd>Select DrawThreadPerContext threading model for viewer.</dd> 
<dt><b>--NEAR_FAR_RATIO</b> &lt;float&gt;</dt> 
<dd>Set the ratio between near and far planes - must greater than 0.0 but less than 1.0.</dd> 
<dt><b>--SingleThreaded</b></dt> 
<dd>Select SingleThreaded threading model for viewer.</dd> 
<dt><b>--accum-rgb</b></dt> 
<dd>Request a rgb accumulator buffer visual</dd> 
<dt><b>--accum-rgba</b></dt> 
<dd>Request a rgb accumulator buffer visual</dd> 
<dt><b>--borderless-window</b> &lt;x y w h&gt;</dt> 
<dd>Set the position (x,y) and size (w,h) of a borderless viewer window.</dd> 
<dt><b>--cc</b></dt> 
<dd>Request use of compile contexts and threads</dd> 
<dt><b>--clear-color</b> &lt;color&gt;</dt> 
<dd>Set the background color of the viewer in the form &quot;r,g,b[,a]&quot;.</dd> 
<dt><b>--dem</b> &lt;filename&gt;</dt> 
<dd>Load an image/DEM and render it on a HeightField</dd> 
<dt><b>--device</b> &lt;device-name&gt;</dt> 
<dd>add named device to the viewer</dd> 
<dt><b>--display</b> &lt;type&gt;</dt> 
<dd>MONITOR | POWERWALL | REALITY_CENTER | HEAD_MOUNTED_DISPLAY</dd> 
<dt><b>--enable-object-cache</b></dt> 
<dd>Enable caching of objects, images, etc.</dd> 
<dt><b>--gl-flags</b> &lt;mask&gt; Set the hint of which GL flags projfile mask to use when</dt> 
<dd>creating graphics contexts.</dd> 
<dt><b>--gl-profile-mask</b> &lt;mask&gt;</dt> 
<dd>Set the hint of which GL context profile mask to use when creating graphics contexts.</dd> 
<dt><b>--gl-version</b> &lt;major.minor&gt;</dt> 
<dd>Set the hint of which GL version to use when creating graphics contexts.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Display all command line, env vars and keyboard &amp; mouse bindings.</dd> 
<dt><b>--help-env</b></dt> 
<dd>Display environmental variables available</dd> 
<dt><b>--help-keys</b></dt> 
<dd>Display keyboard &amp; mouse bindings available</dd> 
<dt><b>--image</b> &lt;filename&gt;</dt> 
<dd>Load an image and render it on a quad</dd> 
<dt><b>--implicit-buffer-attachment-render-mask</b></dt> 
<dd>OFF | DEFAULT | [~]COLOR | [~]DEPTH | [~]STENCIL. Substitute missing buffer attachments for render FBO</dd> 
<dt><b>--implicit-buffer-attachment-resolve-mask</b></dt> 
<dd>OFF | DEFAULT | [~]COLOR | [~]DEPTH | [~]STENCIL. Substitute missing buffer attachments for resolve FBO</dd> 
<dt><b>--keystone</b> &lt;filename&gt;</dt> 
<dd>Specify a keystone file to be used by the viewer for keystone correction.</dd> 
<dt><b>--keystone-off</b></dt> 
<dd>Set the keystone hint to false.</dd> 
<dt><b>--keystone-on</b></dt> 
<dd>Set the keystone hint to true to tell the viewer to do keystone correction.</dd> 
<dt><b>--login</b> &lt;url&gt; &lt;username&gt; &lt;password&gt;</dt> 
<dd>Provide authentication information for http file access.</dd> 
<dt><b>--menubar-behavior</b> &lt;behavior&gt;</dt> 
<dd>Set the menubar behavior (AUTO_HIDE | FORCE_HIDE | FORCE_SHOW)</dd> 
<dt><b>--rgba</b></dt> 
<dd>Request a RGBA color buffer visual</dd> 
<dt><b>--run-continuous</b></dt> 
<dd>Set the run methods frame rate management to rendering frames continuously.</dd> 
<dt><b>--run-max-frame-rate</b></dt> 
<dd>Set the run methods maximum permissible frame rate, 0.0 is default and switching off frame rate capping.</dd> 
<dt><b>--run-on-demand</b></dt> 
<dd>Set the run methods frame rate management to only rendering frames when required.</dd> 
<dt><b>--samples</b> &lt;num&gt;</dt> 
<dd>Request a multisample visual</dd> 
<dt><b>--screen</b> &lt;num&gt;</dt> 
<dd>Set the screen to use when multiple screens are present.</dd> 
<dt><b>--serialize-draw</b> &lt;mode&gt;</dt> 
<dd>OFF | ON - set the serialization of draw dispatch</dd> 
<dt><b>--speed</b> &lt;factor&gt;</dt> 
<dd>Speed factor for animation playing (1 == normal speed).</dd> 
<dt><b>--stats</b></dt> 
<dd>print out load and compile timing stats</dd> 
<dt><b>--stencil</b></dt> 
<dd>Request a stencil buffer visual</dd> 
<dt><b>--stereo</b></dt> 
<dd>Use default stereo mode which is ANAGLYPHIC if not overridden by environmental variable</dd> 
<dt><b>--stereo</b> &lt;mode&gt;</dt> 
<dd>ANAGLYPHIC | QUAD_BUFFER | HORIZONTAL_SPLIT | VERTICAL_SPLIT | LEFT_EYE | RIGHT_EYE | HORIZONTAL_INTERLACE | VERTICAL_INTERLACE | CHECKERBOARD | ON | OFF</dd> 
<dt><b>--swap-method</b> &lt;method&gt;</dt> 
<dd>DEFAULT | EXCHANGE | COPY | UNDEFINED. Select preferred swap method.</dd> 
<dt><b>--sync</b></dt> 
<dd>Enable sync of swap buffers</dd> 
<dt><b>--window</b> &lt;x y w h&gt;</dt> 
<dd>Set the position (x,y) and size (w,h) of the viewer window.</dd> 
<dt><b>-O</b> &lt;option_string&gt;</dt> 
<dd>Provide an option string to reader/writers used to load databases</dd> 
<dt><b>-e</b> &lt;extension&gt;</dt> 
<dd>Load the plugin associated with handling files with specified extension</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display command line parameters</dd> 
<dt><b>-l</b> &lt;library&gt;</dt> 
<dd>Load the plugin</dd> 
<dt><b>-p</b> &lt;filename&gt;</dt> 
<dd>Play specified camera path animation file, previously saved with 'z' key.</dd>
</dl>

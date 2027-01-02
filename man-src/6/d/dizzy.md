---
title: "dizzy(6)"
name: "dizzy"
section: "6"
letter: "d"
url: "/docs/linux/man/6-dizzy/"
description: "dizzy – a graphics demo that makes you dizzy using rotating textures"
---

<p>dizzy – a graphics demo that makes you dizzy using rotating textures</p> <h2>SYNOPSIS</h2>
<pre><code>dizzy [-f|-w width -h height] [-t switch_module] [-T options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dizzy</b> is a graphics demo that rotates planes of patterns on a colored background to make you dizzy. Textures can be cross-faded and there is a mode that automatically changes textures, allowing Dizzy to be run as a screensaver.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b> <i>width</i></dt> 
 
<dt><b>--width</b> <i>width</i></dt> 
 
<dt><b>-h</b> <i>height</i></dt> 
 
<dt><b>--height</b> <i>height</i></dt> 
<dd>Sets the window width and height.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--fullscreen</b></dt> 
<dd>Attempts to switch into a true fullscreen mode, if possible. The window size parameters are ignored.</dd> 
<dt><b>-a</b></dt> 
 
<dt><b>--automode</b> <i>time</i></dt> 
<dd>Automatically switches textures after a specified number of seconds has passed. <i>time</i> can be fractional and the decimal separator is always the period.</dd> 
<dt><b>-t</b> <i>module</i></dt> 
 
<dt><b>--texswitcher</b> <i>module</i></dt> 
<dd>Selects the texture switching module to use. Default is <b>Simple</b>. <p>See below for available texture switchers and their descriptions.</p> </dd> 
<dt><b>-T</b> <i>option</i>=<i>value</i></dt> 
 
<dt><b>--texswitcher-options</b> <i>option</i>=<i>value</i></dt> 
<dd>Passes an option <i>option</i> with the value <i>value</i> to the selected texture switcher. The available options depend on the texture switcher used. <p>This option can be given multiple times to set multiple options.</p> </dd> 
<dt><b>-d</b> <i>module</i></dt> 
 
<dt><b>--rotswitcher</b> <i>module</i></dt> 
<dd>Selects the rotator switching module to use. Default is <b>Simple</b>. <p>See below for available texture switchers and their descriptions.</p> </dd> 
<dt><b>-D</b> <i>option</i>=<i>value</i></dt> 
 
<dt><b>--rotswitcher-options</b> <i>option</i>=<i>value</i></dt> 
<dd>Passes an option <i>option</i> with the value <i>value</i> to the selected rotator switcher. The available options depend on the rotator switcher used. <p>This option can be given multiple times to set multiple options.</p> </dd> 
<dt><b>-r</b> <i>resolution</i></dt> 
 
<dt><b>--texture-resolution</b> <i>resolution</i></dt> 
<dd>Changes the texture resolution. <i>resolution</i> must be a power of two. The default value is 256.</dd> 
<dt><b>-R</b> <i>resolution</i></dt> 
 
<dt><b>--shader-resolution</b> <i>resolution</i></dt> 
<dd>Changes the resolution used when rendering using shaders. <i>resolution</i> must be a power of two. The default is 1024.</dd> 
<dt><b>-z</b> <i>zoom</i></dt> 
 
<dt><b>--zoom</b> <i>zoom</i></dt> 
<dd>Zooms the textures. The default value is 100.</dd> 
<dt><b>-c</b> <i>path</i></dt> 
 
<dt><b>--cache-paths</b> <i>path</i></dt> 
<dd>Use a different path for cached textures. This option can be specified multiple times.</dd> 
<dt><b>-C</b></dt> 
 
<dt><b>--disable-cache</b></dt> 
<dd>Don't use any texture cache at all.</dd> 
<dt><b>--debug-show-planes</b></dt> 
<dd>Zooms out of the normal view so you can see how Dizzy creates the animation. A white border will also be drawn around the area that would have been shown had this option not been used.</dd>
</dl> <h2>TEXTURE SWITCHERS</h2> <h3>Simple</h3>
<p>A simple texture switcher. It just sets the new texture when it is told to do so. It takes no options.</p> <h3>Blend</h3>
<p>A texture switcher that crossfades between textures to generate a smooth transition. It takes one option:</p>
<dl> 
<dt><b>duration</b>=<i>duration</i></dt> 
<dd>Sets the duration of a blend to <i>duration</i> seconds. The value can be fractional (the decimal separator is always a period). The default value is 2. <p>Note that you have to add the time you specify here to the automode time, so if you want the transition to take two seconds and every image to stay for five seconds, you set the duration to 2 and automode to 7 (not 5).</p> </dd>
</dl> <h2>ROTATOR SWITCHERS</h2> <h3>Simple</h3>
<p>A simple switcher that just activates the new rotator without any transition.</p> <h2>KEYBOARD COMMANDS</h2>
<dl> 
<dt>Cursor left</dt> 
<dd>Select previous available texture.</dd> 
<dt>Cursor right</dt> 
<dd>Select next available texture.</dd> 
<dt>Cursor down</dt> 
<dd>Select previous available rotator function.</dd> 
<dt>Cursor up</dt> 
<dd>Select next available rotator function.</dd> 
<dt>Escape</dt> 
 
<dt>q</dt> 
<dd>Exit Dizzy.</dd>
</dl>

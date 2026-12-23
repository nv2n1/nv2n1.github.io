---

title: "xvidtune(1)"
name: "xvidtune"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xvidtune/"
description: "xvidtune – video mode tuner for Xorg"
---

<p>xvidtune – video mode tuner for Xorg</p> <h2>SYNOPSIS</h2>
<pre><code>xvidtune [ -show | -prev | -next |
    -unlock | -timeout sec ] [ -toolkitoption ...
  ]</code></pre><h2>DESCRIPTION</h2>
<p>Xvidtune is a client interface to the X server video mode extension (XFree86-VidModeExtension).</p>
<p>When given one of the non-toolkit options, xvidtune provides a command line interface to either print or switch the video mode.</p>
<p>Without any options (or with only toolkit options) it presents the user with various buttons and sliders that can be used to interactively adjust existing video modes. It will also print the settings in a format suitable for inclusion in an xorg.conf file.</p>
<p>Normally the Xorg X servers only allow changes to be made with the XFree86-VidModeExtension from clients connected via a local connection type.</p>
<p>Note: The original mode settings can be restored by pressing the `R' key, and this can be used to restore a stable screen in situations where the screen becomes unreadable.</p>
<p>The available buttons are:</p>

<pre><b>Left</b>
<b>Right</b>
<b>Up</b>
<b>Down</b></pre>
<p>Adjust the video mode so that the display will be moved in the appropriate direction.</p>

<pre><b>Wider</b>
<b>Narrower</b>
<b>Shorter</b>
<b>Taller</b></pre>
<p>Adjust the video mode so that the display size is altered appropriately.</p>
<dl> 
<dt><b>Quit</b></dt> 
<dd>Exit the program.</dd> 
<dt><b>Apply</b></dt> 
<dd>Adjust the current video mode to match the selected settings.</dd> 
<dt><b>Auto</b></dt> 
<dd>Cause the Up/Down/Right/Left, Wider/Narrower/Shorter/Taller, Restore, and the special S3 buttons to be applied immediately. This button can be toggled.</dd> 
<dt><b>Test</b></dt> 
<dd>Temporarily switch to the selected settings.</dd> 
<dt><b>Restore</b></dt> 
<dd>Return the settings to their original values.</dd> 
<dt><b>Fetch</b></dt> 
<dd>Query the server for its current settings.</dd> 
<dt><b>Show</b></dt> 
<dd>Print the currently selected settings to stdout in xorg.conf &quot;Modeline&quot; format. The primary selection is similarly set.</dd> 
<dt><b>Next</b></dt> 
<dd>Switch the Xserver to the next video mode.</dd> 
<dt><b>Prev</b></dt> 
<dd>Switch the Xserver to the previous video mode.</dd>
</dl>
<p>For some S3-based cards (964 and 968) the following are also available:</p>
<dl> 
<dt><b>InvertVCLK</b></dt> 
<dd>Change the VCLK invert/non-invert state.</dd> 
<dt><b>EarlySC</b></dt> 
<dd>Change the Early SC state. This affects screen wrapping.</dd>
</dl>

<pre><b>BlankDelay1</b>
<b>BlankDelay2</b></pre>
<p>Set the blank delay values. This affects screen wrapping. Acceptable values are in the range 0-7. The values may be incremented or decremented with the `+' and `-' buttons, or by pressing the `+' or `-' keys in the text field.</p>
<p>For S3-864/868 based cards <i>InvertVCLK</i> and <i>BlankDelay1</i> may be useful. For S3 Trio32/Trio64 cards only <i>InvertVCLK</i> is available. At the moment there are no default settings available for these chips in the video mode extension and thus this feature is disabled in xvidtune. It can be enabled by setting any of the optional S3 commands in the screen section of xorg.conf, e.g. using</p>
<p><b>blank_delay <i>&quot;∗&quot;</i> 0</b></p> <h2>OPTIONS</h2>
<p><i>xvidtune</i> accepts the standard X Toolkit command line options as well as the following:</p>
<dl> 
<dt><b>-show</b></dt> 
<dd>Print the current settings to stdout in xorg.conf &quot;Modeline&quot; format and exit.</dd> 
<dt><b>-prev</b></dt> 
<dd>Switch the Xserver to the previous video mode.</dd> 
<dt><b>-next</b></dt> 
<dd>Switch the Xserver to the next video mode.</dd> 
<dt><b>-unlock</b></dt> 
<dd>Normally, <i>xvidtune</i> will disable the switching of video modes via hot-keys while it is running. If for some reason the program did not exit cleanly and they are still disabled, the program can be re-run with this option to re-enable the mode switching key combinations.</dd> 
<dt><b>-timeout <i>sec</i></b></dt> 
<dd>Set testmode timeout in seconds.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xrandr/">xrandr</a></b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b>xorg.conf</b>(5).</p> <h2>AUTHORS</h2>
<p>Kaleb S. Keithley, X Consortium. <br/> Additions and modifications by Jon Tombs, David Dawes, and Joe Moss.</p> <h2>BUGS</h2>
<p>X Error handling, i.e. when the server does not allow xvidtune clients to write new modes, could be better.</p>

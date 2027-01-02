---
title: "xcowsay(6)"
name: "xcowsay"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xcowsay/"
description: "xcowsay – Display a cute cow and speech bubble."
---

<p>xcowsay – Display a cute cow and speech bubble.</p> <h2>SYNOPSIS</h2>
<pre><code>xcowsay [-h] [-t time] [-r speed] [-d] [-f font] [text]...</code></pre><h2>DESCRIPTION</h2>
<p>Display a cow with a speech bubble containing some text. If <i>text</i> is specified it will be displayed in the bubble. Otherwise the text will be read from the standard input and displayed when end of file is encountered.</p>
<p>The cow is displayed for either a fixed amount of time, or an amount of time calculated from the size of the text. Click on the cow to dismiss it immediately.</p>
<p>If <b>xcowsay</b> is started with <b>--daemon</b> it will fork away from the terminal and run in daemon mode. The daemon provides a DBus service <b>uk.me.doof.Cowsay</b> that responds to <b>ShowCow</b> requests. The daemon can queue up any number of requests and displays them in order.</p>
<p>When <b>xcowsay</b> starts it checks to see if a daemon is running, and if it is, sends a <b>ShowCow</b> request and returns immediately. Otherwise <b>xcowsay</b> will block until the cow has disappeared.</p> <h2>CONFIGURATION FILE</h2>
<p>xcowsay reads a configuration file on startup. The configuration file can be stored in the XDG compliant location <i>$XDG_CONFIG_HOME/xcowsayrc</i> (which will default to <i>$HOME/.config/xcowsayrc</i>) or in your home directory at <i>$HOME/.xcowsayrc</i>. If the <b>--config=</b><i>FILE</i> command line option is passed <i>FILE</i> will be processed after your personal configuration file.</p>
<p>The configuration file consists of 'option = value' pairs, one per line. The valid keys are given in the next section. For example, the following line sets display time to 10 seconds:</p>

<p>display_time = 10000</p>
<p>The character '#' begins a comment which lasts until the end of the line.</p>
<p>Values containing spaces should be enclosed in quotes. For example:</p>

<p>font = &quot;mono 28&quot;</p> <h2>OPTIONS</h2>
<p>Note that these options override any settings in the config file.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-t </b><i>time</i><b>, --time=</b><i>time</i></dt> 
<dd>Display the cow for <i>time</i> seconds. This overrides any value set for <i>reading_speed</i>. Setting <i>time</i> to zero displays the cow until it is clicked. The corresponding config file option is <i>display_time</i>. This can also be set to a fractional value like 0.5.</dd> 
<dt><b>-r </b><i>speed</i><b>, --reading-speed=</b><i>speed</i></dt> 
<dd>Number of milliseconds to display the cow for each word in the input text. This is clamped to a minimum of <i>min_display_time</i> and a maximum of <i>max_display_time</i>. The defaults are 1 second and 30 seconds respectively. The corresponding config file option is <i>reading_speed</i>.</dd> 
<dt><b>-f </b><i>font</i><b>, --font=</b><i>font</i></dt> 
<dd>Font for the speech bubble text. Accepts Pango font strings. The corresponding config file option is <i>font</i>.</dd> 
<dt><b>-d </b><i>file</i><b>, --dream=</b><i>file</i></dt> 
<dd>Display an image instead of text in the cow's bubble. The <i>dream_time</i> config file option sets the numer of milliseconds to display the image for. The default is 10 seconds.</dd> 
<dt><b>--think</b></dt> 
<dd>Display a thought bubble instead of a speech bubble.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run xcowsay in daemon mode if DBus support has been enabled. See the <b>DESCRIPTION</b> section above for more information.</dd> 
<dt><b>--cow-size=</b><i>size</i></dt> 
<dd>Size of the cow image. Current choices are <b>small</b>, <b>med</b>, or <b>large</b>. The corresponding config file option is <i>cow_size</i>.</dd> 
<dt><b>--image=</b><i>file</i></dt> 
<dd>Use a different image instead of the cow. The corresponding config file option is <i>alt_image</i>.</dd> 
<dt><b>--monitor=</b><i>N</i></dt> 
<dd>Make the cow appear on monitor N.</dd> 
<dt><b>--at=</b><i>X,Y</i></dt> 
<dd>Force that cow to appear at screen location (X,Y). The config file options are <i>at_x</i> and <i>at_y</i>.</dd> 
<dt><b>--bubble-at=</b><i>X,Y</i></dt> 
<dd>Change position of bubble relative to where it would normally appear. This is most useful when combined with the <i>alt_image</i> option to create your own characters. The config file options are <i>bubble_x</i> and <i>bubble_y</i>.</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Disable word wrapping when the bubble is too wide to fit on the screen. The config file option <i>wrap</i> can be set to <i>true</i> or <i>false</i> to set this explicitly.</dd> 
<dt><b>-l, --left</b></dt> 
<dd>Make the bubble appear on the left hand side of the cow. This is useful if you are using your own image.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print messages about what <b>xcowsay</b> is doing. Useful for finding out why the daemon fails.</dd> 
<dt><b>--release</b></dt> 
<dd>Close window on release event instead of press. The corresponding config file option is <i>close_event=button-release-event</i>.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Nick Gasson.</p> <h2>REPORTING BUGS</h2>
<p>Report all bugs to nick@nickg.me.uk The xcowsay home page is &lt;http://www.doof.me.uk/xcowsay&gt;</p> <h2>SEE ALSO</h2>
<p><b>cowsay</b>(6)</p>

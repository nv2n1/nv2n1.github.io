---
title: "jack_mixer(1)"
name: "jack_mixer"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_mixer/"
description: "jack_mixer – A graphical multi-channel audio mixer for JACK"
---

<p>jack_mixer - A graphical multi-channel audio mixer for JACK</p> <h2>SYNOPSIS</h2>
<pre><code>jack_mixer.py [-h] [-c FILE] [-d] [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>jack_mixer</b> command.</p>
<p><b>jack_mixer</b> is a multi-channel audio mixer application for the JACK Audio Connection Kit with a graphical user interface and has a look &amp; handling similar to hardware mixing desks.</p> <h2>OPTIONS</h2>
<p>Positional arguments:</p> <p>NAME set JACK client name</p><p>Optional arguments:</p> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b><i> FILE,<b></b></i><b><b> --config</b></b><i><b> FILE</b></i></dt> 
<dd>load mixer project configuration from FILE</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>enable debug logging messages</dd>
</dl>
<h2>GUI USAGE</h2>
<p>After starting <b>jack_mixer</b>, you need to create at least one input and one output channel via the respective entries in the &quot;Mixer&quot; menu (see section <b>MAIN MENU</b>).</p>
<p>Then connect your audio sources to the <b>jack_mixer's</b> JACK audio input ports (see section <b>JACK AUDIO AND MIDI PORTS</b>) using <b>jack_connect</b> or GUI tools like the QJackCtl's connections window, Catia, Carla, etc. Connect the monitor channel output port(s) or the output ports of the output channels to the input ports of your audio interface or any other JACK audio input ports.</p>
<p>Then adjust input and output channel volume levels and balance as required using the fader controls in each channel strip (see section <b>MOUSE BINDINGS</b> for ways to to control the faders and routing).</p> <h3>JACK AUDIO AND MIDI PORTS</h3> <ul> <li>For each input channel, <b>jack_mixer</b> will create one (if it is a mono channel) or two (stereo) JACK audio input ports. The input port(s) will be named like the input channel strip, if it is a mono channel, or with an &quot; L&quot; resp. &quot; R&quot; suffix, it it is a stereo channel.</li> <li>Optionally, for each input channel, it creates a direct, post-fader audio output port (mono) or pair of output ports (stereo). These are named the same as their input port(s) with &quot; Out&quot; resp. &quot; Out L&quot; / &quot;Out R&quot; appended.</li> <li>For each output channel it will create one (mono) or two (stereo) audio output ports.</li> <li>Additionally it will create one pair of audio monitor ports named &quot;Monitor L&quot; and &quot;Monitor R&quot;.</li> <li>If <b>jack_mixer</b> was compiled with JACK MIDI support, it will also create one MIDI input (&quot;midi in&quot;) and one MIDI output (&quot;midi out&quot;) port.</li>
</ul><h3>MAIN MENU</h3>
<p>Main Menu:</p>
<p>Use the <b>Mixer</b> menu to:</p> <ul> <li>Add an input or output channel.</li> <li>Add an output channel.</li> <li>Open a file with a preset mixer layout.</li> <li>Save the current mixer layout to an XML file.</li> <li>Exit <b>jack_mixer</b>.</li>
</ul><p>Use the <b>Edit</b> menu to:</p> <ul> <li>Change the properties of an input or output channel.</li> <li>Remove an input or output channel.</li> <li>Toggle all channel strips between wide and narrow view.</li> <li>Clear the current mixer layout, i.e. remove all input and output channels.</li> <li>Open the setting preferences dialog.</li>
</ul><p>Use the <b>Help</b> menu to show <b>jack_mixer's</b> about dialog.</p> <h3>MOUSE BINDINGS</h3>
<p>Main window:</p> <dl> 
<dt>•</dt> 
<dd>Left-click and drag the vertical divider line horizontally to set the size distribution of the left and right panels for the input and output channel strips. If a panel contains more channel strips than can be fit into its horizontal size, horizontal scrollbars will be available at the bottom of the panel.</dd>
</dl><p>Channel strip header:</p> <ul> <li>Double click the channel strip header to open the channel properties dialog.</li> <li>Ctrl+left-click the channel strip header to toggle the channel strip between wide and narrow view.</li> <li>Left-click and drag the channel strip header horizontally to re-order channel strips. This doesn't effect the order of the JACK output ports and input channels are always arranged on the left side of the main <b>jack_mixer</b> window and output chanels on the right side.</li>
</ul><p>Control groups (input channels):</p>
<p>Each input channel header has a control group for each output channel, which has the same background color and label as the corresponding output channel header.</p>
<p>Each output channel control group shows a pre/post-fader (&quot;P&quot;) and a mute (&quot;M&quot;) button and, optionally, a solo (&quot;S&quot;) button.</p> <ul> <li>Left-click the pre/post-fader (&quot;P&quot;) button to toggle the signal sent to the corresponding output channel between the post-fader (off) and pre-fader (on) signal of the input channel.</li> <li>Left-click the mono (&quot;M&quot;) button to mute the signal from the input channel going to the corresponding output channel.</li> <li>Left-click the solo (&quot;S&quot;) button to solo the input channel for the corresponding output channel. i.e. only the signal from this input channel (plus any other soloed channels) is going to this output channel.</li>
</ul><p>Volume read-out and peak-indicator:</p> <ul> <li>Left-click the volume level read-out to enter a value manually and press Enter to set it.</li> <li>Left/right-click the peak volume level read-out to reset the over-zero indication.</li> <li>Middle-click the peak volume level read-out to set the volume level to peak at 0 dB at the current signal input level.</li>
</ul><p>Volume meter:</p> <dl> 
<dt>•</dt> 
<dd>Left-click the pre-fader (&quot;PRE&quot;) button below the volume meter to switch the signal, which is metered, from post-fader (off) to pre-fader (on). <p><i>(not yet implemented)</i></p> </dd>
</dl><p>Volume slider:</p> <ul> <li>Left-click and drag vertically anywhere in the slider area to set the channel output volume level.</li> <li>Scroll the mouse wheel up or down over the slider area to increase or decrease the volume level.</li> <li>Right-click anywhere in the slider area to move the volume level slowly towards the click position.</li> <li>Double click to set the volume level to -inf.</li> <li>Ctrl+left-click to set the volume level to 0 dBFS.</li>
</ul><p>Balance slider:</p> <ul> <li>Left-click and drag horizontally anywhere in the slider area to set the balance between the left and right channel of the output signal.</li> <li>Scroll the mouse wheel up or down over the slider area to move the balance to right or left.</li> <li>Right-click anywhere in the slider area to move the balance slowly towards the click position.</li> <li>Double click to set the left/right balance to center.</li>
</ul><p>Channel buttons:</p> <ul> <li>Left-click the mono (&quot;M&quot;) button to mute signal from channel going to all output channels (including direct channel outs).</li> <li>Ctrl+left-click the mono (&quot;M&quot;) button for &quot;exclusive&quot; mute, i.e. the mute function will be activated on this input or output channel only and deactivated on all other input resp. output channels.</li> <li>Left-click the solo (&quot;S&quot;) button to solo an input channel, i.e. only the signal from this channel is going to all output channels (including the direct outputs of the channel). <p>The solo function is cumulative, i.e. you can activate solo on more than one input channel and the signals from all soloed channels will be going to each output channel.</p> <p>Output channels have no solo button.</p> </li> <li>Ctrl+left-click the solo (&quot;SM&quot;) button for &quot;exclusive&quot; solo, i.e. the solo function will be activated on this channel only and deactivated on all other input channels.</li> <li>Right-clicking the mute (&quot;M&quot;) button acts like left-clicking but also synchronizes the muted state on all output channel control groups of the channel with the main channel mute button. <p>Output channel control groups, where the mute function was already active before righ-clicking the mute button are unaffected, i.e. it will stay activated.</p> </li> <li>Right-clicking the solo (&quot;S&quot;) button acts like left-clicking but also synchronizes the soloed state on all output channel control groups of the channel with the main channel solo button. <p>Output channel control groups, where the solo function was already active before righ-clicking the solo button are unaffected, i.e. it will stay activated.</p> </li> <li>Left-click the monitor (&quot;MON&quot;) button, to toggle monitoring. If monitoring is on, the (post-fader) signal from the channel is sent to the &quot;Monitor L/R&quot; outputs. The monitor function is exclusive, i.e. activating monitoring on a channel, will turn off monitoring on any other channel.</li>
</ul><h2>COMPATIBILITY</h2>
<p><b>jack_mixer</b> is fully compatible with the New Session Manager (NSM) protocol and provides Level 1 (L1) support for the LADISH protocol. When running as an NSM client, the mixer layout and current state will be saved in the NSM session. When started as an L1 client by LADISH, the mixer layout and current state will be saved in the LADISH studio session or project (the first time LADISH requests <b>jack_mixer</b> to save a project, it will open a &quot;Save as&quot; dialog).</p> <h2>FILES</h2> <dl> 
<dt><b><b>&lt;XDG_CONFIG_HOME&gt;/jack_mixer/preferences.ini</b></b></dt> 
<dd>This file stores global settings for <b>jack_mixer</b>.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b><b>LANGUAGE</b>, <b>LC_ALL</b>, <b>LC_MESSAGES</b>, and <b>LANG</b></b></dt> 
<dd>The first of these environment variables set to a non-empty value is used to determine the language(s) for loading gettext translation files if the language is not set in the global settings. The value should be a colon separated list of language codes.</dd> 
<dt><b><b>LOCALEDIR</b></b></dt> 
<dd>With this environment variable, the base directory for the gettext translation files can be changed from the default set at compile time, which is usually <b>&lt;prefix&gt;/share/locale</b>.</dd> 
<dt><b><b>JACK_MIXER_DEBUG</b></b></dt> 
<dd>When this environment variable is set, the logging level in the Python layer is set to <b>DEBUG</b> unless it is overwritten by the <b>-d|--debug</b> command line switch.</dd> 
<dt><b><b>NSM_URL</b></b></dt> 
<dd>When this environment variable is set, <b>jack_mixer</b> will act as a New Session Manager (NSM) session client.</dd>
</dl><h2>SIGNALS</h2> <dl> 
<dt><b><b>SIGUSR1</b></b></dt> 
<dd>In accordance with Level 1 support of LADISH, <b>jack_mixer</b> saves the current mixer layout and state on receiving a <b>USR1</b> signal.</dd> 
<dt><b><b>SIGINT | SIGTERM</b></b></dt> 
<dd>When receiving an <b>INT</b> or <b>TERM</b> signal, <b>jack_mixer</b> will either exit the application immediately or, if enabled in the preferences, will show a confirmation dialog, allowing the user to either quit or cancel the action.</dd>
</dl><h2>SEE ALSO</h2> <ul> <li>Project homepage (&lt;https://rdio.space/jackmixer/&gt;)</li> <li>Source code repository on GitHub (&lt;https://github.com/jack-mixer/jack_mixer&gt;)</li> <li>JACK Audio Connection Kit (&lt;https://jackaudio.org/&gt;)</li> <li>New Session Manager (&lt;https://new-session-manager.jackaudio.org/&gt;)</li>
</ul><h2>Author</h2>
<p>Nedko Arnaudov &lt;nedko@arnaudov.name&gt; (original author), Frédéric Peters &lt;fpeters@0d.be&gt; (current maintainer).</p> <h2>Copyright</h2>
<p>GNU General Public License Version 2</p>

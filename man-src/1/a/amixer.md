---

title: "amixer(1)"
name: "amixer"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amixer/"
description: "amixer – command-line mixer for ALSA soundcard driver"
---

<p>amixer – command-line mixer for ALSA soundcard driver</p> <h2>SYNOPSIS</h2>
<pre><code>amixer [-option] [cmd]</code></pre><h2>DESCRIPTION</h2>
<p><b>amixer</b> allows command-line control of the mixer for the ALSA soundcard driver. <b>amixer</b> supports multiple soundcards.</p>
<p><b>amixer</b> with no arguments will display the current mixer settings for the default soundcard and device. This is a good way to see a list of the simple mixer controls you can use.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><i>help</i></dt> 
<dd>Shows syntax.  </dd> 
<dt><i>info</i></dt> 
<dd>Shows the information about a mixer device.  </dd> 
<dt><i>scontrols</i></dt> 
<dd>Shows a complete list of simple mixer controls.  </dd> 
<dt><i>scontents</i></dt> 
<dd>Shows a complete list of simple mixer controls with their contents.  </dd> 
<dt><i>set</i> or <i>sset</i> &lt;<i>SCONTROL</i>&gt; &lt;<i>PARAMETER</i>&gt; ...</dt> 
<dd>Sets the simple mixer control contents. The parameter can be the volume either as a percentage from 0% to 100% with <i>%</i> suffix, a dB gain with <i>dB</i> suffix (like -12.5dB), or an exact hardware value. The dB gain can be used only for the mixer elements with available dB information. When plus(+) or minus(-) letter is appended after volume value, the volume is incremented or decremented from the current value, respectively. <p>The parameters <i>cap, nocap, mute, unmute, toggle</i> are used to change capture (recording) and muting for the group specified.</p> <p>The optional modifiers can be put as extra parameters before the value to specify the stream direction or channels to apply. The modifiers <i>playback</i> and <i>capture</i> specify the stream, and the modifiers <i>front, frontleft, frontright, frontcenter, center,</i> <i>rear, rearright, rearleft, woofer</i> are used to specify channels to be changed.</p> <p>A simple mixer control must be specified. Only one device can be controlled at a time.</p>  </dd> 
<dt><i>get</i> or <i>sget</i> &lt;<i>SCONTROL</i>&gt;</dt> 
<dd>Shows the simple mixer control contents. <p>A simple mixer control must be specified. Only one device can be controlled at a time.</p>  </dd> 
<dt><i>controls</i></dt> 
<dd>Shows a complete list of card controls.  </dd> 
<dt><i>contents</i></dt> 
<dd>Shows a complete list of card controls with their contents.  </dd> 
<dt><i>cset</i> &lt;<i>CONTROL</i>&gt; &lt;<i>PARAMETER</i>&gt; ...</dt> 
<dd>Sets the card control contents. The identifier has these components: iface, name, index, device, subdevice, numid. The next argument specifies the value of control.  </dd> 
<dt><i>cget</i> &lt;<i>CONTROL</i>&gt;</dt> 
<dd>Shows the card control contents. The identifier has same syntax as for the <i>cset</i> command.  </dd>
</dl> <h2>ADVANCED COMMANDS</h2>
<dl> 
<dt><i>sevents</i></dt> 
<dd>Shows the events for the simple mixer controls.  </dd> 
<dt><i>events</i></dt> 
<dd>Shows the events for the mixer controls.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c</i> card</dt> 
<dd> <p>Select the card number to control. The device name created from this parameter has syntax 'hw:N' where N is specified card number.</p>  </dd> 
<dt><i>-D</i> device</dt> 
<dd> <p>Select the device name to control. The default control name is 'default'.</p>  </dd> 
<dt><i>-s</i> | <i>--stdin</i></dt> 
<dd> <p>Read from stdin and execute the command on each line sequentially. When this option is given, the command in command-line arguments is ignored.</p> <p>Only sset and cset are accepted. Other commands are ignored. The commands to unmatched ids are ignored without errors too.</p>  </dd> 
<dt><i>-h</i></dt> 
<dd>Help: show syntax.  </dd> 
<dt><i>-q</i></dt> 
<dd>Quiet mode. Do not show results of changes.  </dd> 
<dt><i>-R</i></dt> 
<dd>Use the raw value for evaluating the percentage representation. This is the default mode.  </dd> 
<dt><i>-M</i></dt> 
<dd>Use the mapped volume for evaluating the percentage representation like <b>alsamixer</b>, to be more natural for human ear.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>amixer -c 1 sset Line,0 80%,40% unmute cap</b></dt> 
<dd>will set the second soundcard's left line input volume to 80% and right line input to 40%, unmute it, and select it as a source for capture (recording).  </dd> 
<dt><b>amixer -c 1 -- sset Master playback -20dB</b></dt> 
<dd>will set the master volume of the second card to -20dB. If the master has multiple channels, all channels are set to the same value.  </dd> 
<dt><b>amixer -c 1 set PCM 2dB+</b></dt> 
<dd>will increase the PCM volume of the second card with 2dB. When both playback and capture volumes exist, this is applied to both volumes.  </dd> 
<dt><b>amixer -c 2 cset iface=MIXER,name='Line Playback Volume&quot;,index=1 40%</b></dt> 
<dd>will set the third soundcard's second line playback volume(s) to 40%  </dd> 
<dt><b>amixer -c 2 cset numid=34 40%</b></dt> 
<dd>will set the 34th soundcard element to 40%  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b></b> <b><a href="/docs/linux/man/1-alsamixer/">alsamixer</a>(1)</b> <b></b></p>
 <h2>BUGS</h2>
<p>None known.</p>
 <h2>AUTHOR</h2>
<p><b>amixer</b> is by Jaroslav Kysela &lt;perex@perex.cz&gt;. This document is by Paul Winkler &lt;zarmzarm@erols.com&gt; and Jaroslav Kysela &lt;perex@perex.cz&gt;.</p>

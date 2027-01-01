---
title: "snd_hda(4)"
name: "snd_hda"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_hda/"
description: "snd_hda – Intel High Definition Audio bridge device driver"
---

<p><code>snd_hda</code> – Intel High Definition Audio bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_hda</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_hda_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The High Definition (HD) Audio specification was developed by Intel as the logical successor of the old AC'97 specification and has several advantages, such as higher bandwidth which allows more channels and more detailed formats, support for several logical audio devices, and general purpose DMA channels.</p>
<p>The <code>snd_hda</code> driver includes HDA bus controller driver (hdac), HDA codec driver (hdacc) and HDA codecs audio functions bridge driver (hdaa) that allows the generic audio driver, sound(4), to be used with this hardware. Only audio functions are supported by <code>snd_hda</code>. Modem and other possible functions are not implemented.</p>
<p>The <code>snd_hda</code> driver supports hardware that conforms with revision 1.0 of the Intel High Definition Audio specification and tries to behave much like the Microsoft Universal Audio Architecture (UAA) draft (revision 0.7b) for handling audio devices.</p>
<p>According to HDA and UAA specifications, depending on the number of HDA buses and codecs present in system, their audio capabilities and BIOS provided configuration, the <code>snd_hda</code> driver often provides several PCM audio devices. For example, one device for main rear 7.1 output and inputs, one device for independent headset connectors at front and one device for SPDIF or HDMI audio input/output. The assignment of audio inputs and outputs may be tuned with device.hints(5) or <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). The driver's verbose boot messages provide a lot of information about the operation of the driver and present audio setup.</p>
<p>The default audio device may be tuned by setting the <var>hw.snd.default_unit</var> sysctl, as described in sound(4), or explicitly specified in application settings.</p> <h3>Boot-time Configuration</h3>
<p>The following variables are available at boot-time through the device.hints(5) file:</p> <dl> 
<dt><var>hint.hdac.%d.config</var></dt> 
<dd>Configures a range of possible controller options. Possible values are: “<code>64bit</code>”, “<code>dmapos</code>”, “<code>msi</code>”. An option prefixed with “<code>no</code>”, such as “<code>nomsi</code>”, will do the opposite and takes precedence. Options can be separated by whitespace and commas.</dd> 
<dt><var>hint.hdac.%d.msi</var></dt> 
<dd>Controls MSI (Message Signaled Interrupts) support.</dd> 
<dt><var>hint.hdac.%d.cad%d.nid%d.config</var></dt> 
<dd>Same as <var>hint.hdaa.%d.nid%d.config</var></dd> 
<dt><var>hint.hdaa.%d.config</var></dt> 
<dd>Configures a range of possible audio function options. Possible values are: “<code>eapdinv</code>”, “<code>ivref</code>”, “<code>ivref50</code>”, “<code>ivref80</code>”, “<code>ivref100</code>”, “<code>fixedrate</code>”, “<code>forcestereo</code>”, “<code>ovref</code>”, “<code>ovref50</code>”, “<code>ovref80</code>”, “<code>ovref100</code>”, “<code>senseinv</code>”, “<code>softpcmvol</code>”, and “<code>vref</code>”. An option prefixed with “<code>no</code>”, such as “<code>nofixedrate</code>”, will do the opposite and takes precedence. Options can be separated by whitespace and commas. <p>The “<code>eapdinv</code>” option inverts External Amplifier Power Down signal. The “<code>fixedrate</code>” denies all sampling rates except 48KHz. The “<code>forcestereo</code>” denies mono playback/recording. The “<code>senseinv</code>” option inverts jack sensing logic. The “<code>ivref</code><var>X</var>” and “<code>ovref</code><var>X</var>” options control the voltage used to power external microphones.</p> </dd> 
<dt><var>dev.hdaa.%d.init_clear</var></dt> 
<dd>Zero out the pin widget config setup by the system. Some systems seem to have unuseable audio devices if the pin widgit configuration is cleared. Set this value to 0 to accept the default configuration values setup by the BIOS.</dd> 
<dt><var>hint.hdaa.%d.gpio_config</var></dt> 
<dd>Overrides audio function GPIO pins configuration set by BIOS. May be specified as a set of space-separated “<var>num</var>=<var>value</var>” pairs, where <var>num</var> is GPIO line number, and <var>value</var> is one of: “<code>keep</code>”, “<code>set</code>”, “<code>clear</code>”, “<code>disable</code>” and “<code>input</code>”. <p>“<code>GPIO</code>s” are a codec's General Purpose I/O pins which system integrators sometimes use to control external muters, amplifiers and so on. If you have no sound, or sound volume is not adequate, you may have to experiment a bit with the GPIO setup to find the optimal setup for your system.</p> </dd> 
<dt><var>hint.hdaa.%d.nid%d.config</var></dt> 
<dd>Overrides audio function pin configuration set by BIOS. May be specified as a 32-bit hexadecimal value with a leading “0x”, or as a set of space-separated “<var>option</var>=<var>value</var>” pairs.</dd> 
<dt><var>hint.pcm.%d.rec.autosrc</var></dt> 
<dd>Controls automatic recording source feature: <dl> 
<dt>0</dt> 
<dd>disabled,</dd> 
<dt>1</dt> 
<dd>once on attach,</dd> 
<dt>2</dt> 
<dd>enabled.</dd> </dl> When enabled, driver will automatically set recording source of the mixer to connected input using jack presence detection statuses.</dd>
</dl> <p>Pin configuration is the UAA driver's main source of information about codec usage. This information is usually provided by the codec manufacturer and tuned by system integrators for specific system requirements. The <code>snd_hda</code> driver allows users to override it to fix integrator mistakes or to use the available codec in alternative ways (for example to get stereo output and 2 inputs instead of a single 5.1 output).</p>
<p>The following options are supported:</p> <dl> 
<dt><var>as</var></dt> 
<dd>Association number. Associations are used to group individual pins to form a complex multi-pin device. For example, to group 4 connectors for 7.1 input/output, or to treat several input connectors as sources for the same input device. Association numbers can be specified as numeric values from 0 to 15. A value of 0 means disabled pin. A value of 15 is a set of independent unassociated pins. Each association includes only pins of the same direction (in/out) and is detected atomically (all pins or none). A separate PCM audio device is created for every pair of input and output associations.</dd> 
<dt><var>seq</var></dt> 
<dd>Sequence number. A unique, per-association number used to order pins inside the particular association. Sequence numbers can be specified as numeric values from 0 to 15. <p>The sequence number 15 has a special meaning for output associations. Output pins with this number and device type “<var>Headphones</var>” will duplicate (with automatic mute if jack detection is supported) the first pin in that association.</p> <p>The sequence numbers 14 and 15 has a special meaning for input associations. Their presence in association defines it as multiplexed or mixed respectively. If none of them are present and there are more than one pin in association, the association will provide multichannel input.</p> <p>For multichannel input/output associations sequence numbers encode channel pairs positions: 0 - Front, 1 - Center/LFE, 2 - Back, 3 - Front Wide Center, 4 - Side. Standard combinations are: (0) - Stereo; (0, 2), (0, 4) - Quadro; (0, 1, 2), (0, 1, 4) - 5.1; (0, 1, 2, 4) - 7.1.</p> </dd> 
<dt><var>device</var></dt> 
<dd>Device type. Can be specified as a number from 0 to 15 or as a name: “<code>Line-out</code>”, “<code>Speaker</code>”, “<code>Headphones,</code>” “<code>CD</code>”, “<code>SPDIF-out</code>”, “<code>Digital-out</code>”, “<code>Modem-line</code>”, “<code>Modem-handset</code>”, “<code>Line-in</code>”, “<code>AUX</code>”, “<code>Mic</code>”, “<code>Telephony</code>”, “<code>SPDIF-in</code>”, “<code>Digital-in</code>”, “<code>Res.E</code>”, or “<code>Other</code>”. The device type also describes the pin direction (in/out). For example, “<code>CD</code>” always means an input pin, while “<code>Headphones</code>” always means an output.</dd> 
<dt><var>conn</var></dt> 
<dd>Connection type. Can be specified as a number from 0 to 3. The connection type can also be specified as one of the special names “<code>Jack</code>”, “<code>None</code>”, “<code>Fixed</code>”, or “<code>Both</code>”. Pins with a connection type of “<code>None</code>” are disabled.</dd> 
<dt><var>ctype</var></dt> 
<dd>Connector physical type. Can be specified as a number from 0 to 15. This is a reference only value. It is ignored by the <code>snd_hda</code> driver.</dd> 
<dt><var>color</var></dt> 
<dd>Connector color. Can be specified as a number from 0 to 15 or as one of the names “<code>Unknown</code>”, “<code>Black</code>”, “<code>Grey</code>”, “<code>Blue</code>”, “<code>Green</code>”, “<code>Red</code>”, “<code>Orange</code>”, “<code>Yellow</code>”, “<code>Purple</code>”, “<code>Pink</code>”, “<code>Res.A</code>”, “<code>Res.B</code>”, “<code>Res.C</code>”, “<code>Res.D</code>”, “<code>White</code>”, or “<code>Other</code>”. This is a reference only value. It is ignored by the <code>snd_hda</code> driver.</dd> 
<dt><var>loc</var></dt> 
<dd>Connector physical location. Can be specified as a number from 0 to 63. This is a reference only value. It is ignored by the <code>snd_hda</code> driver.</dd> 
<dt><var>misc</var></dt> 
<dd>Misc bits. Can be specified as a number from 0 to 15. Bit 0 has a special meaning. When set it means that jack detection is not implemented in hardware.</dd>
</dl> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available in addition to those available to all sound(4) devices:</p> <dl> 
<dt><var>dev.hdac.%d.pindump</var></dt> 
<dd>Setting this to a non-zero value dumps the current pin configuration, main capabilities and jack sense status of all audio functions on the controller to console and syslog.</dd> 
<dt><var>dev.hdac.%d.polling</var></dt> 
<dd>Enables polling mode. In this mode the driver operates by querying the device state on timer ticks using callout(9) instead of interrupts. Polling is disabled by default. Do not enable it unless you are facing weird interrupt problems or if the device cannot generate interrupts at all.</dd> 
<dt><var>dev.hdaa.%d.config</var></dt> 
<dd>Run-time equivalent of the <var>hint.hdaa.%d.config</var> tunable.</dd> 
<dt><var>dev.hdaa.%d.gpi_state</var></dt> 
<dd>Current state of GPI lines.</dd> 
<dt><var>dev.hdaa.%d.gpio_state</var></dt> 
<dd>Current state of GPIO lines.</dd> 
<dt><var>dev.hdaa.%d.gpio_config</var></dt> 
<dd>Run-time equivalent of the <var>hint.hdaa.%d.gpio.config</var> tunable.</dd> 
<dt><var>dev.hdaa.%d.gpo_state</var></dt> 
<dd>Current state of GPO lines.</dd> 
<dt><var>dev.hdaa.%d.nid%d_config</var></dt> 
<dd>Run-time equivalent of the <var>hint.hdaa.%d.nid%d.config</var> tunable.</dd> 
<dt><var>dev.hdaa.%d.nid%d_original</var></dt> 
<dd>Original pin configuration written by BIOS.</dd> 
<dt><var>dev.hdaa.%d.reconfig</var></dt> 
<dd>Setting this to a non-zero value makes driver to destroy existing pcm devices and process new pins configuration set via <var>dev.hdaa.%d.nid%d_config</var>.</dd> 
<dt><var>dev.pcm.%d.play.32bit</var>, <var>dev.pcm.%d.rec.32bit</var></dt> 
<dd>HDA controller uses 32bit representation for all samples of more then 16 bits. These variables allow to specify how many bits of these 32 should be used by CODEC. Depending on codec capabilities, possible values are 20, 24 and 32 bit. The default value is 24.</dd> 
<dt><var>dev.pcm.%d.rec.autosrc</var></dt> 
<dd>Run-time equivalent of the <var>hint.pcm.%d.rec.autosrc</var> tunable.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Taking HP Compaq DX2300 with Realtek ALC888 HDA codec for example. This system has two audio connectors on a front side, three audio connectors on a rear side and one internal speaker. According to verbose driver output and the codec datasheet, this codec has five stereo DACs and two stereo ADCs, all of them are routable to any codec pin (external connector). All codec pins are reversible (could be configured either as input or output).</p>
<p>So high codec uniformity and flexibility allow driver to configure it in many different ways, depending on requested pins usage described by pins configuration. The driver reports such default pin configuration when verbose messages enabled:</p> <pre>hdaa0: nid   0x    as seq device       conn  jack    loc        color   misc
hdaa0: 20 01014020 2  0  Line-out      Jack  1/8     Rear       Green   0
hdaa0: 21 99130110 1  0  Speaker       Fixed ATAPI   Onboard    Unknown 1
hdaa0: 22 411111f0 15 0  Speaker       None  1/8     Rear       Black   1 DISA
hdaa0: 23 411111f0 15 0  Speaker       None  1/8     Rear       Black   1 DISA
hdaa0: 24 01a19830 3  0  Mic           Jack  1/8     Rear       Pink    8
hdaa0: 25 02a1983f 3  15 Mic           Jack  1/8     Front      Pink    8
hdaa0: 26 01813031 3  1  Line-in       Jack  1/8     Rear       Blue    0
hdaa0: 27 0221401f 1  15 Headphones    Jack  1/8     Front      Green   0
hdaa0: 28 411111f0 15 0  Speaker       None  1/8     Rear       Black   1 DISA
hdaa0: 30 411111f0 15 0  Speaker       None  1/8     Rear       Black   1 DISA
hdaa0: 31 411111f0 15 0  Speaker       None  1/8     Rear       Black   1 DISA</pre> <p>Here we can see, that the nodes with ID (nid) 25 and 27 are front panel connectors (Jack, Front), nids 20, 24 and 26 are rear panel connectors (Jack, Rear) and nid 21 is a built-in speaker (Fixed, Onboard). Pins with nids 22, 23, 28, 30 and 31 will be disabled by driver due to &quot;None&quot; connectivity. So the pin count and description matches to connectors that we have.</p>
<p>Using association (as) and sequence (seq) fields values pins are grouped into 3 associations:</p> <pre>hdaa0: Association 0 (1) out:
hdaa0:   Pin nid=21 seq=0
hdaa0:   Pin nid=27 seq=15
hdaa0: Association 1 (2) out:
hdaa0:   Pin nid=20 seq=0
hdaa0: Association 2 (3) in:
hdaa0:   Pin nid=24 seq=0
hdaa0:   Pin nid=26 seq=1
hdaa0:   Pin nid=25 seq=15</pre> <p>Each pcm(4) device uses two associations: one for playback and one for recording. Associations processed and assigned to pcm(4) devices in increasing numerical order. In this case association #0 (1) will become <code>pcm0</code> device playback, using the internal speakers and <var>Headphones</var> jack with speaker automute on the headphones jack connection. Association #1 (2) will become <code>pcm1</code> playback, using the <var>Line-out</var> jack. Association #2 (3) will become <code>pcm0</code> recording, using the external microphones and the <var>Line-in</var> jack.</p>
<p>The <code>snd_hda</code> driver provides extensive verbose messages to diagnose its operation logic and describe its current codec configuration.</p>
<p>Using device.hints(5) it is possible to modify the configuration of the existing pins, allowing a broad range of different audio setups. Here are a few examples of some setups possible for this particular hardware:</p> <h3>Example 1</h3>
<p>Setting the device.hints(5) options</p> <pre>hint.hdac.0.cad0.nid20.config=&quot;as=1&quot;
hint.hdac.0.cad0.nid21.config=&quot;as=2&quot;</pre> <p>will swap line-out and speaker functions. So the <code>pcm0</code> device will play to the line-out and headphones jacks. Line-out will be muted on the headphones jack connection. Recording on <code>pcm0</code> will go from two external microphones and line-in jacks. <code>pcm1</code> playback will go to the internal speaker.</p> <h3>Example 2</h3>
<p>Setting the device.hints(5) options</p> <pre>hint.hdac.0.cad0.nid20.config=&quot;as=1 seq=15 device=Headphones&quot;
hint.hdac.0.cad0.nid27.config=&quot;as=2 seq=0&quot;
hint.hdac.0.cad0.nid25.config=&quot;as=4 seq=0&quot;</pre> <p>will split the headphones and one of the microphones to a separate device. The <code>pcm0</code> device will play to the internal speaker and to the line-out jack, with speaker automute on the line-out jack connection. Recording on <code>pcm0</code> will use input from one external microphone and the line-in jacks. The <code>pcm1</code> device will be completely dedicated to a headset (headphones and mic) connected to the front connectors.</p> <h3>Example 3</h3>
<p>Setting the device.hints(5) options</p> <pre>hint.hdac.0.cad0.nid20.config=&quot;as=1 seq=0&quot;
hint.hdac.0.cad0.nid26.config=&quot;as=2 seq=0&quot;
hint.hdac.0.cad0.nid27.config=&quot;as=3 seq=0&quot;
hint.hdac.0.cad0.nid25.config=&quot;as=4 seq=0&quot;
hint.hdac.0.cad0.nid24.config=&quot;as=5 seq=0 device=Line-out&quot;
hint.hdac.0.cad0.nid21.config=&quot;as=6 seq=0&quot;</pre> <p>will give 4 independent devices: <code>pcm0</code> (line-out and line-in), <code>pcm1</code> (headphones and mic), <code>pcm2</code> (additional line-out via retasked rear mic jack), and <code>pcm3</code> (internal speaker).</p> <h3>Example 4</h3>
<p>Setting the device.hints(5) options</p> <pre>hint.hdac.0.cad0.nid20.config=&quot;as=1 seq=0&quot;
hint.hdac.0.cad0.nid24.config=&quot;as=1 seq=1 device=Line-out&quot;
hint.hdac.0.cad0.nid26.config=&quot;as=1 seq=2 device=Line-out&quot;
hint.hdac.0.cad0.nid21.config=&quot;as=2 seq=0&quot;</pre> <p>will give 2 devices: <code>pcm0</code> for 5.1 playback via 3 rear connectors (line-out and retasked mic and line-in) and headset (headphones and mic) at front connectors. <code>pcm1</code> for internal speaker playback. On headphones connection rear connectors will be muted.</p> <h2>MIXER CONTROLS</h2>
<p>Depending on codec configuration, these controls and signal sources could be reported to sound(4):</p> <dl> 
<dt><var>vol</var></dt> 
<dd>overall output level (volume)</dd> 
<dt><var>rec</var></dt> 
<dd>overall recording level</dd> 
<dt><var>igain</var></dt> 
<dd>input-to-output monitoring loopback level</dd> 
<dt><var>ogain</var></dt> 
<dd>external amplifier control</dd> 
<dt><var>pcm</var></dt> 
<dd>PCM playback</dd> 
<dt><var>mix</var></dt> 
<dd>input mix</dd> 
<dt><var>mic</var></dt> 
<dd>first external or second internal microphone input</dd> 
<dt><var>monitor</var></dt> 
<dd>first internal or second external microphone input</dd> 
<dt><var>line</var>, <var>line1</var>, <var>line2</var>, <var>line3</var></dt> 
<dd>analog (line) inputs</dd> 
<dt><var>dig1</var>, <var>dig2</var>, <var>dig3</var></dt> 
<dd>digital (S/PDIF, HDMI or DisplayPort) inputs</dd> 
<dt><var>cd</var></dt> 
<dd>CD input</dd> 
<dt><var>speaker</var></dt> 
<dd>PC speaker input</dd> 
<dt><var>phin</var>, <var>phout</var>, <var>radio</var>, <var>video</var></dt> 
<dd>other random inputs</dd>
</dl> <p>Controls have different precision. Some could be just an on/off triggers. Most of controls use logarithmic scale.</p> <h2>HARDWARE</h2>
<p>The <code>snd_hda</code> driver supports controllers having PCI class 4 (multimedia) and subclass 3 (HDA), compatible with Intel HDA specification.</p>
<p>The <code>snd_hda</code> driver supports more than two hundred different controllers and CODECs. There is no sense to list all of them here, as in most cases specific CODEC configuration and wiring are more important then type of the CODEC itself.</p> <h2>SEE ALSO</h2>
<p>snd_ich(4), sound(4), device.hints(5), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>snd_hda</code> device driver first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>snd_hda</code> driver was written by Stephane E. Potvin &lt;<a href="mailto:sepotvin@videotron.ca">sepotvin@videotron.ca</a>&gt;, Ariff Abdullah &lt;<a href="mailto:ariff@FreeBSD.org">ariff@FreeBSD.org</a>&gt; and Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;. This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;, Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt; and Giorgos Keramidas &lt;<a href="mailto:keramida@FreeBSD.org">keramida@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Some Hardware/OEM vendors tend to screw up BIOS settings or use custom unusual CODEC wiring that create problems to the driver. This may result in missing pcm devices, or a state where the <code>snd_hda</code> driver seems to attach and work, but no sound is played. Some cases can be solved by tuning loader.conf variables. But before trying to fix problem that way, make sure that there really is a problem and that the PCM audio device in use really corresponds to the expected audio connector.</p>
<p>Some vendors use non-standardized General Purpose I/O (GPIO) pins of the codec to control external amplifiers. In some cases setting a combination of GPIO bits may be needed to make sound work on a specific device.</p>
<p>HDMI and DisplayPort audio may also require support from video driver.</p>

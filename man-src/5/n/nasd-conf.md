---
title: "nasd.conf(5)"
name: "nasd-conf"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nasd-conf/"
description: "nasd.conf – Configuration file for NAS servers."
---

<p>nasd.conf – Configuration file for NAS servers.</p> <h2>DESCRIPTION</h2>
<p><i>nasd.conf</i> Is a file that can be used to configure the behaiviour of the NAS server, including what devices it will attempt to use, the minimum &amp; maximum frequencies used, if the device should be used in 8bit or 16bit mode, what fragment size and number of fragments should be used (useful for tuning the server's latency) and if the server should be verbose when starting or output debugging information. Not all options are supported for all servers, see the <i>/etc/nas/nasd.conf.eg</i> file for information on what options are supported for which servers.</p> <h2>THE CONFIG FILE SYNTAX</h2>
<p>There are up to three section in the config file. The first section deals with global options, some of which just turn on verbose messages when parsing the config file, and setting debug messages on. The remaining two sections will, if present, adjust various parameters of the input and output devices, for those servers that understand them.</p>
<p><b>verbose</b> Sets a flag telling the server to report what it's trying to do with each setting in the config file. This option is <b>off</b> by default.</p>
<p><b>debug &lt;number&gt;</b> Sets the debug flag, which will provide a trace of the server's activities on stderr. Set &lt;number&gt; to <b>0</b> to disable debug messages, <b>99</b> for *alot* of debug messages. This option defaults to <b>0</b>.</p>
<p><b>ReleaseDevice YES | NO</b> Set to <b>YES</b> or <b>NO</b>. Defines whether the server should release the audio device when finished playing or recording a sound. This option defaults to <b>YES</b>. (voxware, hpux, sun)</p>
<p><b>KeepMixer YES | NO</b> Set to <b>YES</b> or <b>NO</b>. Defines whether the server should keep the mixer open when releasing the audio device. Without an open mixer device the server will always report the default gain and line mode and cannot change them either. This option defaults to <b>YES</b>. (voxware)</p>
<p><b>MixerInit YES | NO</b> Set to <b>YES</b> or <b>NO</b>. Defines whether the server will init the mixer device on startup. Later changes of gain or input mode will change the mixer settings. This option defaults to <b>NO</b>. (voxware)</p>
<p><b>ReInitMixer YES | NO</b> Set to <b>YES</b> or <b>NO</b>. Defines whether the server will re-init the mixer device on every audio device open. The mixer is re-initialized only if it is initialized at startup (see <b>MixerInit</b> option). This option defaults to <b>NO</b>. (voxware)</p>
<p><b>OutDevType EXT | INT</b> For HPUX servers, define to <b>EXT</b> to use the external output device (headphone/speakers) or <b>INT</b> for the internal output device (internal speaker). Defaults to <b>EXT</b>.</p>
<p><b>outputsection</b> Marks the beginning of the output section, which allows various parameters of the output device to be set up.</p>
<p><b>inputsection</b> Marks the beginning of the input section, which allows various parameters of the input device to be set up.</p>
<p><b>end</b> Marks the end of the input section or output section.</p>
<p><b>device &lt;devname&gt;</b> Specifies what device is used. An example is <b>device &quot;/dev/dsp&quot;</b>. With the voxware server you can use the empty string <b>&quot;&quot;</b> to disable the device.</p>
<p><b>mixer &lt;mixername&gt;</b> Specifies what mixer device is used. An example is <b>mixer &quot;/dev/mixer&quot;</b>. If &lt;mixername&gt; is set to the empty string <b>&quot;&quot;</b> no mixer is used in this section.</p>
<p><b>gain &lt;number&gt;</b> Specifies the default volume (<b>0</b>-<b>100</b>). The default is <b>50</b>.</p>
<p><b>gainscale &lt;number&gt;</b> This factor (expressed as a percentage) is applied to all volume-setting requests. This lets the server transparently limit the actual maximum volume that can be set by clients. The default is <b>100</b>.</p>
<p><b>maxrate &lt;number&gt;</b> The maximum number of samples per second that we'll drive the card at.</p>
<p><b>minrate &lt;number&gt;</b> The minimum number of samples per second that the card will be driven at.</p>
<p><b>maxfrags &lt;number&gt;</b> The maximum number of of kernel buffers that will be used for the device. the number is dynamically adjusted as the sampling frequency varies.</p>
<p><b>minfrags &lt;number&gt;</b> The minimum number of kernel buffers that will be used.</p>
<p><b>fragsize &lt;number&gt;</b> The size of each buffer - note that the size must be a power of 2.</p>
<p><b>wordsize &lt;number&gt;</b> The number of bits per sample. Allowable values are <b>8</b> and <b>16</b>.</p>
<p><b>numchans &lt;number&gt;</b> Used to decide if the card is run in stereo or mono mode. Allowable values are <b>1</b> or <b>2</b>.</p>

<p><b>forcerate no | yes</b> Forces the output rate to the current rate. The default is <b>no</b>.</p>
<p><b>autoOpen no | yes</b> Whether to open the device at init time (if <b>ReleaseDevice</b> = <b>no</b>). The default is <b>yes</b>.</p>
<p><b>readwrite no | yes</b> Whether or not to open the device read-write. The default is <b>no</b>. If set to <b>yes</b>, then the device will be opened read-write. There should be no need to set this to <b>yes</b>, but...</p> <h2>SEE ALSO</h2>
<p>nas(1), nasd(1), auinfo(1), auplay(1), auctl(1)</p> <h2>BUGS</h2>
<p>Absolutely none.</p> <h2>AUTHORS</h2>
<p>Stephen Hocking (sysseh@devetir.qld.gov.au), Jon Trulson (jon@radscan.com)</p>

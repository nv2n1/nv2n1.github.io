---
title: "libpipewire-module-parametric-equalizer(7)"
name: "libpipewire-module-parametric-equalizer"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-parametric-equalizer/"
description: "libpipewire-module-parametric-equalizer – Parametric-Equalizer"
---

<p>libpipewire-module-parametric-equalizer – Parametric-Equalizer</p> <h2>DESCRIPTION</h2>
<p>The parametric-equalizer module loads parametric equalizer configuration generated from the AutoEQ project or Squiglink.</p>

<p>Both the projects allow equalizing headphones or an in-ear monitor to a target curve. While these generate a file for parametric equalization for a given target, but this is not a format that can be directly given to filter chain module.</p>

<p>A popular example of the above being EQ'ing to the Harman target curve or EQ'ing one headphone/IEM to another.</p>

<p>For AutoEQ, see https://github.com/jaakkopasanen/AutoEq. For SquigLink, see https://squig.link/.</p>

<p>Parametric equalizer configuration generated from AutoEQ or Squiglink looks like below.</p>

<pre>Preamp: -6.8 dB
Filter 1: ON PK Fc 21 Hz Gain 6.7 dB Q 1.100
Filter 2: ON PK Fc 85 Hz Gain 6.9 dB Q 3.000
Filter 3: ON PK Fc 110 Hz Gain -2.6 dB Q 2.700
Filter 4: ON PK Fc 210 Hz Gain 5.9 dB Q 2.100
Filter 5: ON PK Fc 710 Hz Gain -1.0 dB Q 0.600
Filter 6: ON PK Fc 1600 Hz Gain 2.3 dB Q 2.700</pre>
<p>Fc, Gain and Q specify the frequency, gain and Q factor respectively. The fourth column can be one of PK, LSC or HSC specifying peaking, low shelf and high shelf filter respectively. More often than not only peaking filters are involved.</p>

<p>This module parses a configuration like above and loads the filter chain module with the above configuration translated to filter chain arguments.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-parametric-equalizer</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behaviour of this module</p>

<ul> <li>equalizer.filepath = &lt;str&gt; path of the file with parametric EQ</li> <li>equalizer.description = &lt;str&gt;: Name which will show up in</li> <li>audio.channels = &lt;int&gt;: Number of audio channels, default 2</li> <li>audio.position = &lt;str&gt;: Channel map, default &quot;[FL, FR]&quot;</li> <li>remote.name = &lt;str&gt;: environment with remote name, default &quot;pipewire-0&quot;</li> <li>capture.props = {}: properties passed to the input stream, default { media.class = &quot;Audio/Sink&quot;, node.name = &quot;effect_input.eq&lt;number of nodes&gt;&quot; }</li> <li>playback.props = {}: properties passed to the output stream, default { node.passive = true, node.name = &quot;effect_output.eq&lt;number of nodes&gt;&quot; }</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behaviour:</p>

<ul> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>remote.name</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-parametric-equalizer.conf
context.modules = [
{   name = libpipewire-module-parametric-equalizer
    args = {
        #remote.name = &quot;pipewire-0&quot;
        #equalizer.filepath = &quot;/a/b/EQ.txt&quot;
        #equalizer.description = &quot;Parametric EQ Sink&quot;
        #audio.channels = 2
        #audio.position = [FL, FR]
        #capture.props = {
        #  node.name = &quot;Parametric EQ input&quot;
        #}
        #playback.props = {
        #  node.name = &quot;Parametric EQ output&quot;
        #}
    }
}
]</pre>
<p><b>Since</b></p>
<p>1.0.6</p>

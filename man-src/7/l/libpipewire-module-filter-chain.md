---
title: "libpipewire-module-filter-chain(7)"
name: "libpipewire-module-filter-chain"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-filter-chain/"
description: "libpipewire-module-filter-chain – Filter-Chain"
---

<p>libpipewire-module-filter-chain – Filter-Chain</p> <h2>DESCRIPTION</h2>
<p>The filter-chain allows you to create an arbitrary processing graph from LADSPA, LV2, sofa, ffmpeg and builtin filters.</p>

<p>This filter can be made into a virtual sink/source or between any 2 nodes in the graph.</p>

<p>The filter chain is built with 2 streams, a capture stream providing the input to the filter chain and a playback stream sending out the filtered stream to the next nodes in the graph.</p>

<p>Because both ends of the filter-chain are built with streams, the session manager can manage the configuration and connection with the sinks and sources automatically.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-filter-chain</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>node.description: a human readable name for the filter chain</li> <li>filter.graph = []: a description of the filter graph to run, see below</li> <li>capture.props = {}: properties to be passed to the input stream</li> <li>playback.props = {}: properties to be passed to the output stream</li>
</ul> <h2>FILTER GRAPH DESCRIPTION</h2>
<p>The general structure of the graph description is as follows:</p>

<pre> filter.graph = {
     nodes = [
         {
             type = &lt;ladspa | lv2 | builtin | sofa&gt;
             name = &lt;name&gt;
             plugin = &lt;plugin&gt;
             label = &lt;label&gt;
             config = {
                 &lt;configkey&gt; = &lt;value&gt; ...
             }
             control = {
                 &lt;controlname|controlindex&gt; = &lt;value&gt; ...
             }
         }
         ...
     ]
     links = [
         { output = &lt;portname&gt; input = &lt;portname&gt; }
         ...
     ]
     inputs = [ &lt;portname&gt; ... ]
     outputs = [ &lt;portname&gt; ... ]
     capture.volumes = [
         { control = &lt;portname&gt;  min = &lt;value&gt;  max = &lt;value&gt;  scale = &lt;scale&gt; } ...
     ]
     playback.volumes = [
         { control = &lt;portname&gt;  min = &lt;value&gt;  max = &lt;value&gt;  scale = &lt;scale&gt; } ...
     ]
}</pre> <h3>Nodes</h3>
<p>Nodes describe the processing filters in the graph. Use a tool like lv2ls or listplugins to get a list of available plugins, labels and the port names.</p>

<ul> <li>type is one of ladspa, lv2, builtin, sofa, ebur128 of ffmpeg.</li> <li>name is the name for this node, you might need this later to refer to this node and its ports when setting controls or making links.</li> <li>plugin is the type specific plugin name.</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>For LADSPA plugins it will append .so to find the shared object with that name in the LADSPA plugin path.</dd> 
<dt> •</dt> 
<dd>For LV2, this is the plugin URI obtained with lv2ls.</dd> 
<dt> •</dt> 
<dd>For builtin, sofa and ebur128 this is ignored</dd> 
<dt> •</dt> 
<dd>For ffmpeg this should be filtergraph</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>label is the type specific filter inside the plugin.</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>For LADSPA this is the label</dd> 
<dt> •</dt> 
<dd>For LV2 this is unused</dd> 
<dt> •</dt> 
<dd>For builtin, sofa and ebur128 this is the name of the filter to use</dd> 
<dt> •</dt> 
<dd>For ffmpeg this is an FFMpeg filtergraph description</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>config contains a filter specific configuration section. Some plugins need this. (convolver, sofa, delay, ...)</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd>For lv2, the config can contain a set of state key/value pairs. If the lv2 plugin supports the LV2_STATE__interface, these values will be provided for the given keys.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>control contains the initial values for the control ports of the filter. normally these are given with the port name but it is also possible to give the control index as the key.</dd>
</dl>
<p>Some examples ladspa and lv2 plugins:</p>

<pre>filter.graph = {
    nodes = [
        {
            # an example ladspa plugin
            type = ladspa
            name = pitch
            plugin = &quot;ladspa-rubberband&quot;
            label = &quot;rubberband-r3-pitchshifter-mono&quot;
            control = {
                # controls are using the ladspa port names as seen in analyseplugin
                &quot;Semitones&quot; = -3
            }
        }
        {
            # an example lv2 plugin
            type = lv2
            name = pitch
            plugin = &quot;http://breakfastquay.com/rdf/lv2-rubberband#mono&quot;
            control = {
                # controls are using the lv2 symbol as seen with lv2info
                &quot;semitones&quot; = -3
            }
        }
        {
            # an example lv2 plugin with a state
            type = lv2
            name = neural
            plugin = &quot;http://aidadsp.cc/plugins/aidadsp-bundle/rt-neural-generic&quot;
            control = {
                # use the port symbols as seen with lv2info
                PRESENCE = 1.0
            }
            config = {
                # the config contains state keys and values
                &quot;http://aidadsp.cc/plugins/aidadsp-bundle/rt-neural-generic#json&quot; =
                    &quot;/usr/lib64/lv2/rt-neural-generic.lv2/models/deer ink studios/tw40_blues_solo_deerinkstudios.json&quot;
            }
        }
    }
    ...
}</pre> <h3>Links</h3>
<p>Links can be made between ports of nodes. The portname is given as &lt;node_name&gt;:&lt;port_name&gt;.</p>

<p>You can tee the output of filters to multiple other filters. You need to use a mixer if you want the output of multiple filters to go into one filter input port.</p>

<p>links can be omitted when the graph has just 1 filter.</p>
 <h3>Inputs and Outputs</h3>
<p>These are the entry and exit ports into the graph definition. Their number defines the number of channels used by the filter-chain.</p>

<p>The &lt;portname&gt; can be null when a channel is to be ignored.</p>

<p>Each input/output in the graph can only be linked to one filter input/output. You need to use the copy builtin filter if the stream signal needs to be routed to multiple filters. You need to use the mixer builtin plugin if multiple graph outputs need to go to one output stream.</p>

<p>inputs and outputs can be omitted, in which case the filter-chain will use all inputs from the first filter and all outputs from the last filter node. The graph will then be duplicated as many times to match the number of input/output channels of the streams.</p>

<p>If the graph has no inputs and the capture channels is set as 0, only the playback stream will be created. Likewise, if there are no outputs and the playback channels is 0, there will be no capture stream created.</p>
 <h3>Volumes</h3>
<p>Normally the volume of the sink/source is handled by the stream software volume. With the capture.volumes and playback.volumes properties this can be handled by a control port in the graph instead. Use capture.volumes for the volume of the input of the filter (when for example used as a sink). Use playback,volumes for the volume of the output of the filter (when for example used as a source).</p>

<p>The min and max values (defaults 0.0 and 1.0) respectively can be used to scale and translate the volume min and max values.</p>

<p>Normally the control values are linear and it is assumed that the plugin does not perform any scaling to the values. This can be changed with the scale property. By default this is linear but it can be set to cubic when the control applies a cubic transformation.</p>
 <h2>BUILTIN FILTERS</h2>
<p>There are some useful builtin filters available. The type should be builtin and you select the specific builtin filter with the label of the filter node.</p>
 <h3>Mixer</h3>
<p>Use the mixer plugin if you have multiple input signals that need to be mixed together.</p>

<p>The mixer plugin has up to 8 input ports labeled &quot;In 1&quot; to &quot;In 8&quot; and each with a gain control labeled &quot;Gain 1&quot; to &quot;Gain 8&quot;. There is an output port labeled &quot;Out&quot;. Unused input ports will be ignored and not cause overhead.</p>
 <h3>Copy</h3>
<p>Use the copy plugin if you need to copy a stream input signal to multiple filters.</p>

<p>It has one input port &quot;In&quot; and one output port &quot;Out&quot;.</p>
 <h3>Biquads</h3>
<p>Biquads can be used to do all kinds of filtering. They are also used when creating equalizers.</p>

<p>All biquad filters have an input port &quot;In&quot; and an output port &quot;Out&quot;. They have a &quot;Freq&quot;, &quot;Q&quot; and &quot;Gain&quot; control. Their meaning depends on the particular biquad that is used. The biquads also have &quot;b0&quot;, &quot;b1&quot;, &quot;b2&quot;, &quot;a0&quot;, &quot;a1&quot; and &quot;a2&quot; ports that are read-only except for the bq_raw biquad, which can configure default values depending on the graph rate and change those at runtime.</p>

<p>We refer to https://arachnoid.com/BiQuadDesigner/index.html for an explanation of the controls.</p>

<p>The following labels can be used:</p>

<ul> <li>bq_lowpass a lowpass filter.</li> <li>bq_highpass a highpass filter.</li> <li>bq_bandpass a bandpass filter.</li> <li>bq_lowshelf a low shelf filter.</li> <li>bq_highshelf a high shelf filter.</li> <li>bq_peaking a peaking filter.</li> <li>bq_notch a notch filter.</li> <li>bq_allpass an allpass filter.</li> <li>bq_raw a raw biquad filter. You need a config section to specify coefficients per sample rate. The coefficients of the sample rate closest to the graph rate are selected:</li>
</ul>

<pre>filter.graph = {
    nodes = [
        {
            type   = builtin
            name   = ...
            label  = bq_raw
            config = {
                coefficients = [
                    { rate =  44100, b0=.., b1=.., b2=.., a0=.., a1=.., a2=.. },
                    { rate =  48000, b0=.., b1=.., b2=.., a0=.., a1=.., a2=.. },
                    { rate = 192000, b0=.., b1=.., b2=.., a0=.., a1=.., a2=.. }
                ]
            }
            ...
        }
    }
    ...
}</pre> <h3>Parametric EQ</h3>
<p>The parametric EQ chains a number of biquads together. It is more efficient than specifying a number of chained biquads and it can also load configuration from a file.</p>

<p>The parametric EQ supports multichannel processing and has 8 input and 8 output ports that don't all need to be connected. The ports are named In 1 to In 8 and Out 1 to Out 8.</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = builtin
            name   = ...
            label  = param_eq
            config = {
                filename = &quot;...&quot;
                #filename1 = &quot;...&quot;, filename2 = &quot;...&quot;, ...
                filters = [
                    { type = ..., freq = ..., gain = ..., q = ... },
                    { type = ..., freq = ..., gain = ..., q = ... },
                    ....
                ]
                #filters1 = [ ... ], filters2 = [ ... ], ...
            }
            ...
        }
    }
    ...
}</pre>
<p>Either a filename or a filters array can be specified. The configuration will be used for all channels. Alternatively filenameX or filtersX where X is the channel number (between 1 and 8) can be used to load a channel specific configuration.</p>

<p>The filename must point to a parametric equalizer configuration generated from the AutoEQ project or Squiglink. Both the projects allow equalizing headphones or an in-ear monitor to a target curve.</p>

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

<p>The filters (or channel specific filtersX where X is the channel between 1 and 8) can contain an array of filter specification object with the following keys:</p>

<p>type specifies the filter type, choose one from the available biquad labels. freq is the frequency passed to the biquad. gain is the gain passed to the biquad. q is the Q passed to the biquad.</p>

<p>This makes it possible to also use the param eq without a file and with all the available biquads.</p>
 <h3>Convolver</h3>
<p>The convolver can be used to apply an impulse response to a signal. It is usually used for reverbs or virtual surround. The convolver is implemented with a fast FFT implementation.</p>

<p>The convolver has an input port &quot;In&quot; and an output port &quot;Out&quot;. It requires a config section in the node declaration in this format:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = builtin
            name   = ...
            label  = convolver
            config = {
                blocksize = ...
                tailsize = ...
                gain = ...
                delay = ...
                filename = ...
                offset = ...
                length = ...
                channel = ...
                resample_quality = ...
                latency = ...
            }
            ...
        }
    }
    ...
}</pre>
<ul> <li>blocksize specifies the size of the blocks to use in the FFT. It is a value between 64 and 256. When not specified, this value is computed automatically from the number of samples in the file.</li> <li>tailsize specifies the size of the tail blocks to use in the FFT.</li> <li>gain the overall gain to apply to the IR file.</li> <li>delay The extra delay to add to the IR. A float number will be interpreted as seconds, and integer as samples. Using the delay in seconds is independent of the graph and IR rate and is recommended.</li> <li>filename The IR to load or create. Possible values are:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>/hilbert creates a hilbert function that can be used to phase shift the signal by +/-90 degrees. The length will be used as the number of coefficients. The default latency if the length/2.</dd> 
<dt> •</dt> 
<dd>/dirac creates a Dirac function that can be used as gain. The default latency is 0.</dd> 
<dt> •</dt> 
<dd>A filename to load as the IR. This needs to be a file format supported by sndfile or be an inline IR with &quot;/ir:&lt;rate&gt;,&lt;value1&gt;,&lt;value2&gt;&quot;. The default latency of file IRs is 0.</dd> 
<dt> •</dt> 
<dd>[ filename, ... ] an array of filenames. The file with the closest samplerate match with the graph samplerate will be used.</dd>
</dl>
<ul> <li>offset The sample offset in the file as the start of the IR.</li> <li>length The number of samples to use as the IR.</li> <li>channel The channel to use from the file as the IR.</li> <li>resample_quality The resample quality in case the IR does not match the graph samplerate.</li> <li>latency The extra latency in seconds to report. When left unspecified (or &lt; 0.0) the default IR latency will be used, the the filename argument.</li>
</ul> <h3>Delay</h3>
<p>The delay can be used to delay a signal in time. With the Feedback and Feedforward controls it can also be used as a comb and an allpass filter.</p>

<p>The delay has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Delay (s)&quot; control port and a &quot;Feedback&quot; and &quot;Feedforward&quot; port. It requires a config section in the node declaration in this format:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = builtin
            name   = ...
            label  = delay
            config = {
                &quot;max-delay&quot; = ...
                &quot;latency&quot; = ...
            }
            control = {
                &quot;Delay (s)&quot; = ...
                &quot;Feedback&quot; = ...
                &quot;Feedforward&quot; = ...
            }
            ...
        }
    }
    ...
}</pre>
<ul> <li>max-delay the maximum delay in seconds. The &quot;Delay (s)&quot; parameter will be clamped to this value.</li> <li>latency the latency in seconds. This is 0 by default but in some cases the delay can be used to introduce latency with this option.</li>
</ul>
<p>With the &quot;Feedback&quot; port one can create a comb filter. With the &quot;Feedback&quot; port and &quot;Feedforward&quot; port set to A and -A respectively, one can create an allpass filter. These settings can be used to create custom reverb units.</p>
 <h3>Invert</h3>
<p>The invert plugin can be used to invert the phase of the signal.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;.</p>
 <h3>Clamp</h3>
<p>The clamp plugin can be used to clamp samples between min and max values.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Control&quot; and &quot;Notify&quot; port for the control values.</p>

<p>The final result is clamped to the &quot;Min&quot; and &quot;Max&quot; control values.</p>
 <h3>Linear</h3>
<p>The linear plugin can be used to apply a linear transformation on samples or control values.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Control&quot; and &quot;Notify&quot; port for the control values.</p>

<p>The control value &quot;Mult&quot; and &quot;Add&quot; are used to configure the linear transform. Each sample or control value will be calculated as: new = old * Mult + Add.</p>
 <h3>Reciprocal</h3>
<p>The recip plugin can be used to calculate the reciprocal (1/x) of samples or control values.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Control&quot; and &quot;Notify&quot; port for the control values.</p>
 <h3>Abs</h3>
<p>The abs plugin can be used to calculate the absolute value of samples.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;.</p>
 <h3>Sqrt</h3>
<p>The sqrt plugin can be used to calculate the square root of samples.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;.</p>
 <h3>Exp</h3>
<p>The exp plugin can be used to calculate the exponential (base^x) of samples or control values.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Control&quot; and &quot;Notify&quot; port for the control values.</p>

<p>The control value &quot;Base&quot; is used to calculate base ^ x for each sample.</p>
 <h3>Log</h3>
<p>The log plugin can be used to calculate the logarithm of samples or control values.</p>

<p>It has an input port &quot;In&quot; and an output port &quot;Out&quot;. It also has a &quot;Control&quot; and &quot;Notify&quot; port for the control values.</p>

<p>The control value &quot;Base&quot;, &quot;M1&quot; and &quot;M2&quot; are used to calculate out = M2 * log2f(fabsf(in * M1)) / log2f(Base) for each sample.</p>
 <h3>Multiply</h3>
<p>The mult plugin can be used to multiply samples together.</p>

<p>It has 8 input ports named &quot;In 1&quot; to &quot;In 8&quot; and an output port &quot;Out&quot;.</p>

<p>All input ports samples are multiplied together into the output. Unused input ports will be ignored and not cause overhead.</p>
 <h3>Sine</h3>
<p>The sine plugin generates a sine wave.</p>

<p>It has an output port &quot;Out&quot; and also a control output port &quot;notify&quot;.</p>

<p>&quot;Freq&quot;, &quot;Ampl&quot;, &quot;Offset&quot; and &quot;Phase&quot; can be used to control the sine wave frequency, amplitude, offset and phase.</p>
 <h3>Max</h3>
<p>Use the max plugin if you need to select the max value of a number of input ports.</p>

<p>It has 8 input ports named &quot;In 1&quot; to &quot;In 8&quot; and one output port &quot;Out&quot;.</p>

<p>All input ports samples are checked to find the maximum value per sample. Unused input ports will be ignored and not cause overhead.</p>
 <h3>dcblock</h3>
<p>Use the dcblock plugin implements a DC blocker.</p>

<p>It has 8 input ports &quot;In 1&quot; to &quot;In 8&quot; and corresponding output ports &quot;Out 1&quot; to &quot;Out 8&quot;. Not all ports need to be connected.</p>

<p>It also has 1 control input port &quot;R&quot; that controls the DC block R factor.</p>
 <h3>Ramp</h3>
<p>Use the ramp plugin creates a linear ramp from Start to Stop.</p>

<p>It has 3 input control ports &quot;Start&quot;, &quot;Stop&quot; and &quot;Duration (s)&quot;. It also has one output port &quot;Out&quot;. A linear ramp will be created from &quot;Start&quot; to &quot;Stop&quot; for a duration given by the &quot;Duration (s)&quot; control in (fractional) seconds. The current value will be stored in the output notify port &quot;Current&quot;.</p>

<p>The ramp output can, for example, be used as input for the mult plugin to create a volume ramp up or down. For more a more coarse volume ramp, the &quot;Current&quot; value can be used in the linear plugin.</p>
 <h3>Debug</h3>
<p>The debug plugin can be used to debug the audio and control data of other plugins.</p>

<p>It has an &quot;In&quot; input port and an &quot;Out&quot; output data ports. The data from &quot;In&quot; will be copied to &quot;Out&quot; and the data will be dumped into the INFO log.</p>

<p>There is also a &quot;Control&quot; input port and an &quot;Notify&quot; output control ports. The control from &quot;Control&quot; will be copied to &quot;Notify&quot; and the control value will be dumped into the INFO log.</p>
 <h3>Zeroramp</h3>
<p>The zeroramp plugin can be used to detect unnatural silence parts in the audio stream and ramp the volume down or up when entering or leaving the silent area respectively. This can be used to avoid loud pops and clicks that occur when the sample values suddenly drop to zero or jump from zero to a large value caused by a pause, resume or an error of the stream. It only detect areas where the sample values are absolute zero values, such as those inserted when pausing a stream.</p>

<p>It has an &quot;In&quot; input port and an &quot;Out&quot; output data ports.</p>

<p>There are also &quot;Gap (s)&quot; and an &quot;Duration (s)&quot; input control ports. &quot;Gap (s)&quot; determines how long the silence gap is in seconds (default 0.000666) and &quot;Duration (s)&quot; determines how long the fade-in and fade-out should last (default 0.000666).</p>
 <h3>Noisegate</h3>
<p>The noisegate plugin can be used to remove low volume noise.</p>

<p>It has an &quot;In&quot; input port and an &quot;Out&quot; output data ports. Normally the input data is passed directly to the output.</p>

<p>The &quot;Level&quot; control port can be used to control the measured volume of the &quot;In&quot; port. When not connected, a simple volume algorithm on the &quot;In&quot; port will be used.</p>

<p>If the volume drops below &quot;Close threshold&quot;, the noisegate will ramp down the volume to zero for a duration of &quot;Release (s)&quot; seconds. When the volume is above &quot;Open threshold&quot;, the noisegate will ramp up the volume to 1 for a duration of &quot;Attack (s)&quot; seconds. The noise gate stays open for at least &quot;Hold (s)&quot; seconds before it can close again.</p>
 <h3>Busy</h3>
<p>The busy plugin has no input or output ports and it can be used to keep the CPU or graph busy for the given percent of time.</p>

<p>The node requires a config section with extra configuration:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = builtin
            name   = ...
            label  = busy
            config = {
                wait-percent = 0.0
                cpu-percent = 50.0
            }
            ...
        }
    }
    ...
}</pre>
<ul> <li>wait-percent the percentage of time to wait. This keeps the graph busy but not the CPU. Default 0.0</li> <li>cpu-percent the percentage of time to keep the CPU busy. This keeps both the graph and CPU busy. Default 0.0</li>
</ul> <h3>Null</h3>
<p>The null plugin has one data input &quot;In&quot; and one control input &quot;Control&quot; that simply discards the data.</p>
 <h2>SOFA FILTERS</h2>
<p>There is an optional sofa type available (when compiled with libmysofa).</p>
 <h3>Spatializer</h3>
<p>The spatializer can be used to place the sound in a 3D space.</p>

<p>The spatializer has an input port &quot;In&quot; and a stereo pair of output ports called &quot;Out L&quot; and &quot;Out R&quot;. It requires a config section in the node declaration in this format:</p>

<p>The control can be changed at runtime to move the sounds around in the 3D space.</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = sofa
            name   = ...
            label  = spatializer
            config = {
                blocksize = ...
                tailsize = ...
                filename = ...
                gain = ...
                latency = ...
                normalize = ...
            }
            control = {
                &quot;Azimuth&quot; = ...
                &quot;Elevation&quot; = ...
                &quot;Radius&quot; = ...
            }
            ...
        }
    }
    ...
}</pre>
<ul> <li>blocksize specifies the size of the blocks to use in the FFT. It is a value between 64 and 256. When not specified, this value is computed automatically from the number of samples in the file.</li> <li>tailsize specifies the size of the tail blocks to use in the FFT.</li> <li>filename The SOFA file to load. SOFA files usually end in the .sofa extension and contain the HRTF for the various spatial positions.</li> <li>gain the overall gain to apply to the IR file, default 1.0.</li> <li>latency the latency introduced by the filter, default 0</li> <li>normalize automatically normalize the loudness of the IR, default false</li> <li>Azimuth controls the azimuth, this is the direction the sound is coming from in degrees between 0 and 360. 0 is straight ahead. 90 is left, 180 behind, 270 right.</li> <li>Elevation controls the elevation, this is how high/low the signal is in degrees between -90 and 90. 0 is straight in front, 90 is directly above and -90 directly below.</li> <li>Radius controls how far away the signal is as a value between 0 and 100. default is 1.0.</li>
</ul> <h2>EBUR128 FILTERS</h2>
<p>There is an optional EBU R128 plugin available (when compiled with libebur128) selected with the ebur128 type. Filters in the plugin can be selected with the label field.</p>
 <h3>ebur128</h3>
<p>The ebur128 filter can be used to measure the loudness of a signal.</p>

<p>It has 7 input ports &quot;In FL&quot;, &quot;In FR&quot;, &quot;In FC&quot;, &quot;In UNUSED&quot;, &quot;In SL&quot;, &quot;In SR&quot; and &quot;In DUAL MONO&quot;, corresponding to the different input channels for EBUR128. Not all ports need to be connected for this filter.</p>

<p>The input signal is passed unmodified on the &quot;Out FL&quot;, &quot;Out FR&quot;, &quot;Out FC&quot;, &quot;Out UNUSED&quot;, &quot;Out SL&quot;, &quot;Out SR&quot; and &quot;Out DUAL MONO&quot; output ports.</p>

<p>There are 7 output control ports that contain the measured loudness information and that can be used to control the processing of the audio. Some of these ports contain values in LUFS, or &quot;Loudness Units relative to Full Scale&quot;. These are negative values, closer to 0 is louder. You can use the lufs2gain plugin to convert this value to a gain to adjust a volume (See below).</p>

<p>&quot;Momentary LUFS&quot; contains the momentary loudness measurement with a 400ms window and 75% overlap. It works mostly like an R.M.S. meter.</p>

<p>&quot;Shortterm LUFS&quot; contains the shortterm loudness in LUFS over a 3 second window.</p>

<p>&quot;Global LUFS&quot; contains the global integrated loudness in LUFS over the max-history window. &quot;Window LUFS&quot; contains the global integrated loudness in LUFS over the max-window window.</p>

<p>&quot;Range LU&quot; contains the loudness range (LRA) in LU units.</p>

<p>&quot;Peak&quot; contains the peak loudness.</p>

<p>&quot;True Peak&quot; contains the true peak loudness oversampling the signal. This can more accurately reflect the peak compared to &quot;Peak&quot;.</p>

<p>The node also has an optional config section with extra configuration:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = ebur128
            name   = ...
            label  = ebur128
            config = {
                max-history = ...
                max-window = ...
                use-histogram = ...
            }
            ...
        }
    }
    ...
}</pre>
<ul> <li>max-history the maximum history to keep in (float) seconds. Default to 10.0</li> <li>max-window the maximum window to keep in (float) seconds. Default to 0.0 You will need to set this to some value to get &quot;Window LUFS&quot; output control values.</li> <li>use-histogram uses the histogram algorithm to calculate loudness. Defaults to false.</li>
</ul> <h3>lufs2gain</h3>
<p>The lufs2gain filter can be used to convert LUFS control values to gain. It needs a target LUFS control input to drive the conversion.</p>

<p>It has 2 input control ports &quot;LUFS&quot; and &quot;Target LUFS&quot; and will produce 1 output control value &quot;Gain&quot;. This gain can be used as input for the builtin linear filter, for example, to adust the gain.</p>
 <h2>FFMPEG</h2>
<p>There is an optional FFmpeg filter available (when compiled with libavfilter) that can be selected with the ffmpeg type. Use the plugin field to select the plugin to use.</p>
 <h3>Filtergraph</h3>
<p>The filtergraph FFmpeg plugin is selected with the filtergraph plugin field in the node.</p>

<p>The filtergraph filter allows you to specify an set of audio filters using the FFmpeg filtergraph syntax (https://ffmpeg.org/ffmpeg-filters.html).</p>

<p>The label field should be used to describe the filtergraph in use.</p>

<p>FFmpeg filtergraph input and output ports can have multiple channels. The filter-chain can split those into individual ports to use as input and output ports. For this, the ports in the filtergraph need to have a specific name convention, either &lt;port-name&gt;<b>_</b>&lt;channel-name&gt;<b> or </b>&lt;port-name&gt;<b>_</b>&lt;channel-layout&gt;<b>.</b></p>

<p>When a single channel is specified, the port can be referenced in inputs and outputs sections with &lt;name&gt;:&lt;port-name&gt;<b>_</b>&lt;channel-name&gt;<b>. When a channel-layout is specified, each port name gets a </b><b>_</b>&lt;number&gt;<b> appended, starting from 0 and counting up for each channel in the layout.</b></p>

<p>The filtergraph plugin will automatically add format converters when the input port channel-layout, format or graph sample-rates don't match.</p>

<p>Note that the FFmpeg filtergraph is not Real-time safe because it might do allocations from the processing thread. It is advised to run the filter-chain streams in async mode (node.async = true) to avoid interrupting the other RT threads.</p>

<p>Some examples:</p>

<p>The stereo ports are split into their channels with the _0 and _1 suffixes.</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = ffmpeg
            plugin = filtergraph
            name   = filter
            label = &quot;[in_stereo]loudnorm=I=-18:TP=-3:LRA=4[out_stereo]&quot;
        }
    }
    inputs = [ &quot;filter:in_stereo_0&quot; &quot;filter:in_stereo_1&quot; ]
    outputs = [ &quot;filter:out_stereo_0&quot; &quot;filter:out_stereo_1&quot; ]
    ...
}</pre>
<p>It is possible to have multiple input and output ports for the filtergraphs. In the next example, the ports have a single channel name and so don't have the _0 suffix to identify them. This can be simplified by removing the amerge and channelsplit filters and using the _stereo suffix on port names to let PipeWire do the splitting and merging more efficiently.</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = ffmpeg
            plugin = filtergraph
            name   = filter
            label = &quot;[in_FL][in_FR]amerge,extrastereo,channelsplit[out_FL][out_FR]&quot;
        }
    }
    inputs = [ &quot;filter:in_FL&quot; &quot;filter:in_FR&quot; ]
    outputs = [ &quot;filter:out_FL&quot; &quot;filter:out_FR&quot; ]
    ...
}</pre>
<p>Here is a last example of a surround sound upmixer:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = ffmpeg
            plugin = filtergraph
            name   = filter
            label = &quot;[in_stereo]surround[out_5.1]&quot;
        }
    }
    inputs = [ &quot;filter:in_FL&quot; &quot;filter:in_FR&quot; ]
    outputs = [ &quot;filter:out_5.1_0&quot; &quot;filter:out_5.1_1&quot; &quot;filter:out_5.1_2&quot;
                &quot;filter:out_5.1_3&quot; &quot;filter:out_5.1_4&quot; &quot;filter:out_5.1_5&quot; ]
    ...
}</pre> <h2>ONNX FILTERS</h2>
<p>There is an optional ONNX filter available (when compiled with libonnxruntime) that can be selected with the onnx type. Use the label field to select the model to use and how to map the tensors to ports.</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = onnx
            name   = onnx
            label = {
                filename = &quot;...&quot;
                blocksize = 512
                input-tensors = {
                    &quot;&lt;name&gt;&quot; = {
                        dimensions = [ ... ]
                        #retain = 64
                        data = &quot;port:...&quot;|&quot;tensor:...&quot;|&quot;param:...&quot;|&quot;control:...&quot;
                    }
                    ...
                }
                output-tensors = {
                    &quot;&lt;name&gt;&quot; = {
                        dimensions = [ ... ]
                        #retain = 64
                        data = &quot;port:...&quot;|&quot;tensor:...&quot;|&quot;param:...&quot;|&quot;control:...&quot;
                    }
                    ...
                }
            }
        }
    }
    ...
}</pre>
<p>The label must contain an object with the configuration of the plugin.</p>

<ul> <li>filename the ONNX model to load. It must point to an existing onnx file.</li> <li>blocksize the number of samples to give to the model. This depends on the model and the input/output tensor sizes.</li> <li>input-tensors an object of input tensors of the model and how they should be used. Unlisted tensors will not be used.</li> <li>output-tensors an object of output tensors of the model and how they should be used. Unlisted tensors will not be used.</li>
</ul>
<p>The input-tensors and output-tensors configuration must contain an object with keys named after the tensors in the model and the value must be an object with the the following keys:</p>

<ul> <li>dimensions and array of dimensions of the tensors.</li> <li>retain an optional key for input tensors. This will prepend the last retain samples from the previous block to the input tensor. The size of the tensor should therefore at least be blocksize + retain samples large.</li> <li>data where the data for the tensor is comming from. There are different options based on the value of this file, selected with a prefix:</li>
</ul>
<dl> 
<dt> •</dt> 
<dd>port:&lt;portname&gt; a new input/output port is created on the plugin with the name &lt;portname&gt; and the data for the tensor will be obtained or copied from/to the port data.</dd> 
<dt> •</dt> 
<dd>tensor:&lt;tensorname&gt; the data of this tensor is copied from the given &lt;tensorname&gt;. You can use this to copy output state info to the input state, for example.</dd> 
<dt> •</dt> 
<dd>param:&lt;paramname&gt; the data of this tensor is obtained from a parameter with &lt;paramname&gt;. Currently only rate is a valid paramname, which has the value of the filter samplerate.</dd> 
<dt> •</dt> 
<dd>control:&lt;portname&gt; a new input/output control port is created and the tensor data will be obtained/copied from/to the control data.</dd>
</dl>
<p>Here is an example of the silero VAD model:</p>

<pre>filter.graph = {
    nodes = [
        {
            type   = onnx
            name = onnx
            label = {
                filename = &quot;/home/wim/src/silero-vad/src/silero_vad/data/silero_vad.onnx&quot;
                blocksize = 512
                input-tensors = {
                    &quot;input&quot; = {
                        dimensions = [ 1, 576 ]
                        retain = 64
                        data = &quot;port:input&quot;
                    }
                    &quot;state&quot; = {
                        dimensions = [ 2, 1, 128 ]
                        data = &quot;tensor:stateN&quot;
                    }
                    &quot;sr&quot; = {
                        dimensions = [ 1 ]
                        data = &quot;param:rate&quot;
                    }
                }
                output-tensors = {
                    &quot;output&quot; = {
                        dimensions = [ 1, 1 ]
                        data = &quot;control:speech&quot;
                    }
                    &quot;stateN&quot; = {
                        dimensions = [ 2, 1, 128 ]
                    }
                }
            }
        }
        ...
   ]
   ....
}</pre> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior. Most options can be added to the global configuration or the individual streams:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>node.latency</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.link.group</b></li> <li><b>node.virtual</b></li> <li><b>node.name</b> : See notes below. If not specified, defaults to 'filter-chain-PID-MODULEID'.</li>
</ul>
<p>Stream only properties:</p>

<ul> <li><b>media.class</b></li> <li><b>node.name</b> : if not given per stream, the global node.name will be prefixed with 'input.' and 'output.' to generate a capture and playback stream node.name respectively.</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A VIRTUAL SOURCE</h2>
<p>This example uses the rnnoise LADSPA plugin to create a new virtual source.</p>

<p>Run with pipewire -c filter-chain.conf. The configuration can also be put under pipewire.conf.d/ to run it inside the PipeWire server.</p>

<pre># ~/.config/pipewire/filter-chain.conf.d/my-filter-chain-1.conf
context.modules = [
{   name = libpipewire-module-filter-chain
    args = {
        node.description =  &quot;Noise Canceling source&quot;
        media.name =  &quot;Noise Canceling source&quot;
        filter.graph = {
            nodes = [
                {
                    type = ladspa
                    name = rnnoise
                    plugin = ladspa/librnnoise_ladspa
                    label = noise_suppressor_stereo
                    control = {
                        &quot;VAD Threshold (%)&quot; 50.0
                    }
                }
            ]
        }
        capture.props = {
            node.name =  &quot;capture.rnnoise_source&quot;
            node.passive = true
        }
        playback.props = {
            node.name =  &quot;rnnoise_source&quot;
            media.class = Audio/Source
        }
    }
}
]</pre> <h2>EXAMPLE CONFIGURATION OF A DOLBY SURROUND ENCODER VIRTUAL SINK</h2>
<p>This example uses the ladpsa surround encoder to encode a 5.1 signal to a stereo Dolby Surround signal.</p>

<pre># ~/.config/pipewire/filter-chain.conf.d/my-filter-chain-2.conf
context.modules = [
{   name = libpipewire-module-filter-chain
    args = {
        node.description = &quot;Dolby Surround Sink&quot;
        media.name       = &quot;Dolby Surround Sink&quot;
        filter.graph = {
            nodes = [
                {
                    type  = builtin
                    name  = mixer
                    label = mixer
                    control = { &quot;Gain 1&quot; = 0.5 &quot;Gain 2&quot; = 0.5 }
                }
                {
                    type   = ladspa
                    name   = enc
                    plugin = surround_encoder_1401
                    label  = surroundEncoder
                }
            ]
            links = [
                { output = &quot;mixer:Out&quot; input = &quot;enc:S&quot; }
            ]
            inputs  = [ &quot;enc:L&quot; &quot;enc:R&quot; &quot;enc:C&quot; null &quot;mixer:In 1&quot; &quot;mixer:In 2&quot; ]
            outputs = [ &quot;enc:Lt&quot; &quot;enc:Rt&quot; ]
        }
        capture.props = {
            node.name      = &quot;effect_input.dolby_surround&quot;
            media.class    = Audio/Sink
            audio.channels = 6
            audio.position = [ FL FR FC LFE SL SR ]
        }
        playback.props = {
            node.name      = &quot;effect_output.dolby_surround&quot;
            node.passive   = true
            audio.channels = 2
            audio.position = [ FL FR ]
        }
    }
}
]</pre>

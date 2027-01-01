---

title: "aoss(1)"
name: "aoss"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aoss/"
description: "aoss – Wrapper script to facilitate use of the ALSA OSS compatibility library."
---

<p>aoss – Wrapper script to facilitate use of the ALSA OSS compatibility library.</p> <h2>SYNOPSIS</h2>
<pre><code>aoss osscommand [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>aoss</b> is a simple wrapper script which facilitates the use of the ALSA OSS compatibility library. It just sets the appropriate LD_PRELOAD path and then runs the command.</p>
<p>This is useful in cases where routing settings (which can be made in your .asoundrc file) need to be applied to commands that use the OSS API.</p>
<p>Examples of asoundrc configuration:</p>
<p>pcm.dsp0 { 	type plug 	slave.pcm &quot;hw:0,0&quot; }</p>
<p>or</p>
<p>pcm.dsp0 { 	type plug 	slave.pcm &quot;dmix&quot; }</p>
<p>In the above configuration examples, the pcm.dsp0 definition is used to wrap calls do /dev/dsp0. You can also wrap usage of /dev/dsp1, /dev/dsp2, etc. by defining pcm.dsp1, pcm.dsp2, etc..</p>
<p>The PCM name to open can be given explicitly via <b>ALSA_OSS_PCM_DEVICE</b> environment variable, too. This overrides the default <b>dsp0</b>, etc.</p>
<p>Note on mmap: aoss mmap support might be buggy. Your results may vary when trying to use an application that uses mmap'ing to access the OSS device files.</p>

 <h3>Arguments</h3>
<dl> 
<dt><i>osscommand</i></dt> 
<dd>A command that uses the OSS API</dd> 
<dt><i>arguments</i></dt> 
<dd>The appropriate arguments and options for the OSS command.</dd>
</dl> <h2>AUTHORS</h2>
<p>The OSS compatibility library is by Abramo Bagnara &lt;abramo@alsa-project.org&gt;. The aoss script and this document are by James Tappin &lt;james@xena.uklinux.net&gt;.</p>

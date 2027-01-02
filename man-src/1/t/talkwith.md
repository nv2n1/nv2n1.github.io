---
title: "talkwith(1)"
name: "talkwith"
section: "1"
letter: "t"
url: "/docs/linux/man/1-talkwith/"
description: "talkwith – script to easily switch speakup speech synthesizer"
---

<p>talkwith – script to easily switch speakup speech synthesizer</p> <h2>SYNOPSIS</h2>
<pre><code>talkwith synth daemon [options ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>talkwith</b> is a script which makes switching speech synthesizers in speakup very simple.</p>
<p>The options are as follows:</p>
<p><i>synth</i> - any synthesizer supported by speakup</p>
<p><i>daemon</i> - for the 'soft' synthesizer, this should be either spd for speechd-up, or espeakup to run espeakup. For the other synthesizers, this is ignored.</p>
<p><i>options</i> - for a software synthesizer, the rest of the command line is passed on to the daemon; otherwise it is ignored.</p>
<p>Talkwith does not install or remove modules, so make sure any required driver modules are installed or built into the kernel before running talkwith.</p>
 <h2>AUTHOR</h2>
<p>Charles Hallenbeck, chuckh@.ftml.net</p>
<p>This manual page was written by Samuel Thibault &lt;samuel.thibault@ens-lyon.org&gt;, It is distributed under the GPLv2 or any other version.</p>

---

title: "pasuspender(1)"
name: "pasuspender"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pasuspender/"
description: "pasuspender – Temporarily suspend PulseAudio"
---

<p>pasuspender – Temporarily suspend PulseAudio</p> <h2>SYNOPSIS</h2>
<p>pasuspender [options] -- PROGRAM [ARGUMENTS ...]</p><p>pasuspender --help</p><p>pasuspender --version</p><h2>DESCRIPTION</h2>
<p><i>pasuspender</i> is a tool that can be used to tell a local PulseAudio sound server to temporarily suspend access to the audio devices, to allow other applications access them directly. <i>pasuspender</i> will suspend access to the audio devices, fork a child process, and when the child process terminates, resume access again.</p>
<p>Make sure to include <b>--</b> in your <i>pasuspender</i> command line before passing the subprocess command line (as shown above). Otherwise <i>pasuspender</i> itself might end up interpreting the command line switches and options you intended to pass to the subprocess.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-s | --server=</b><i>SERVER</i></dt> 
<dd>Specify the sound server to connect to.</dd>
</dl> <h2>AUTHORS</h2>
<p>The PulseAudio Developers &lt;pulseaudio-discuss (at) lists (dot) freedesktop (dot) org&gt;; PulseAudio is available from <b>http://pulseaudio.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pulseaudio/">pulseaudio</a>(1)</b>, <b><a href="/docs/linux/man/1-padsp/">padsp</a>(1)</b>, <b><a href="/docs/linux/man/1-pacmd/">pacmd</a>(1)</b>, <b><a href="/docs/linux/man/1-pactl/">pactl</a>(1)</b></p>

---

title: "sndfile-info(1)"
name: "sndfile-info"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-info/"
description: "sndfile-info – display information about sound files"
---

<p><code>sndfile-info</code> – display information about sound files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-info</code></td> <td>[<code>--broadcast</code>] [<code>--cart</code>] [<code>--channel-map</code>] [<code>--instrument</code>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-info</code> displays basic information about sound files such as format, number of channels, samplerate, and length. The following options are recognized:</p>

<dl> 
<dt><code>--broadcast</code></dt> 
<dd>Display broadcast (BWF) info.</dd> 
<dt><code>--cart</code></dt> 
<dd>Display the cart chunk of a WAV (or related) file.</dd> 
<dt><code>--channel-map</code></dt> 
<dd>Display channel map.</dd> 
<dt><code>--instrument</code></dt> 
<dd>Display instrument info: a base note, gain, velocity, key, and loop points.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;.</p>

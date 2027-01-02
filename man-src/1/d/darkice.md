---
title: "darkice(1)"
name: "darkice"
section: "1"
letter: "d"
url: "/docs/linux/man/1-darkice/"
description: "darkice – an icecast / shoutcast live audio streamer"
---

<p>darkice – an icecast / shoutcast live audio streamer</p> <h2>SYNOPSIS</h2>
<pre><code>darkice [options] -c config.file</code></pre><h2>DESCRIPTION</h2>
<p>DarkIce as a live audio streamer. It records audio from an audio interface (e.g. sound card), encodes it and sends it to a streaming server.</p>
<p>DarkIce can record from:</p>
<p> <br/> * OSS audio devices <br/> * ALSA audio devices <br/> * Solaris audio interface <br/> * Jack sources <br/> * PulseAudio sources</p>
<p>DarkIce can encode in the following formats:</p>
<p> <br/> * mp3 - using the lame library <br/> * mp2 - using the twolame library <br/> * Ogg Vorbis <br/> * Ogg Opus <br/> * Ogg FLAC <br/> * AAC - using the faac library <br/> * AAC HEv2 - using the libaacplus (3GPP reference code)</p>
<p>DarkIce can send the encoded stream to the following streaming servers:</p>
<p> <br/> * ShoutCast <br/> * IceCast 1.3.x and 2.x <br/> * Darwin Streaming Server</p>
<p>Darkice runs on the following operating systems:</p>
<p> <br/> * FreeBSD <br/> * Linux on intel and PowerPC <br/> * MacOS X <br/> * NetBSD / OpenBSD <br/> * SUN Solaris</p>
<p><b>DarkIce</b> uses <small>POSIX</small> real-time scheduling to keep up with sound card input. <small>POSIX</small> real-time scheduling is only available if the program is run as root. Therefore it is recommended that <b>DarkIce</b> is run as root.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>config.file</i></dt> 
<dd>Specifies what configuration file to use. If not specified, /etc/darkice.cfg will be used.  </dd> 
<dt><b>-v </b><i>n</i></dt> 
<dd>Sets the verbosity level, between 0 and 10. 0 is silent, 10 is loud. Defaults to 1.  </dd> 
<dt><b>-h </b></dt> 
<dd>Prints the help page and exits.   </dd>
</dl> <h2>NOTES</h2>
<p>When using the FLAC encoder with an icecast streamer, make sure to increase the <i>&lt;queue-size&gt;</i> setting.</p>

 <h2>BUGS</h2>
<p>Lots of bugs.</p>

 <h2>SEE ALSO</h2>
<p>darkice.cfg(5), <a href="/docs/linux/man/1-icecast/">icecast</a>(1)</p>

 <h2>AUTHOR</h2>
<p>Akos Maroy <i>&lt;darkeye@tyrell.hu&gt;</i></p>

 <h2>ACKNOWLEDGEMENTS</h2>
<p>Developed with contributions by</p>
<p> <br/> Jim Crilly, &lt;JCrilly@MSA.com&gt; <br/> aNa|0Gue, &lt;analogue@glop.org&gt; <br/> Robin P. Blanchard, &lt;Robin_Blanchard@gactr.uga.edu&gt; <br/> Tom Gray, &lt;tomg@future-i.com&gt; <br/> Michael Smith, &lt;msmith@labyrinth.net.au&gt; <br/> Julius O. Smith, &lt;jos@ccrma.stanford.edu&gt; <br/> the OSALP team, http://osalp.sourceforge.net <br/> Kristjan G. Bjarnason &lt;kgb@gangverk.is&gt; <br/> Nicu Pavel &lt;npavel@ituner.com&gt; <br/> Kai Krakow &lt;kai@kaishome.de&gt; <br/> Atsuhiko Yamanaka &lt;ymnk@jcraft.com&gt; <br/> Ricardo Galli &lt;gallir@uib.es&gt; <br/> John Hay &lt;jhay@icomtek.csir.co.za&gt; <br/> Christian Forster &lt;forster@like.e-technik.uni-erlangen.de&gt; <br/> John Deeny &lt;taqueso@dilapidated.org&gt; <br/> Robert Lunnon &lt;bobl@optushome.com.au&gt; <br/> Enrico Ardizzoni &lt;craken@users.sourceforge.net&gt; <br/> Deti Fliegl &lt;deti@fliegl.de&gt; <br/> Nicholas J. Humfrey &lt;njh@ecs.soton.ac.uk&gt; <br/> Joel Ebel &lt;jbebel@ncsu.edu&gt; <br/> &lt;jochen2@users.sourceforge.net&gt; <br/> Alexander Vlasov &lt;zulu@galaradio.com&gt; <br/> Mariusz Mazur &lt;mmazur@kernel.pl&gt; <br/> dsk &lt;derrick@csociety.org&gt; <br/> Clyde Stubbs &lt;clyde@htsoft.com&gt; <br/> Jens Maurer &lt;Jens.Maurer@gmx.net&gt; <br/> Elod Horvath &lt;elod@itfais.com&gt; <br/> Pierre Souchay &lt;pierre@souchay.net&gt; <br/> Daniel Hazelbaker &lt;daniel@highdesertchurch.com&gt; <br/> Alessandro Beretta &lt;alessandro.baretta@radiomaria.org&gt; <br/> Roland Hermans &lt;roland.hermans@omroepvenray.nl&gt; <br/> Rafael Diniz &lt;rafael@riseup.net&gt;</p>
 <h2>LINKS</h2>
<p>Project homepage: <i>http://www.darkice.org/</i></p>
<p><b>IceCast</b> homepage: <i>http://www.icecast.org/</i></p>
<p><b>ShoutCast</b> homepage: <i>http://www.shoutcast.com/</i></p>
<p><b>Darwin Streaming Server</b> homepage: <i>http://developer.apple.com/darwin/projects/streaming/</i></p>
<p><b>Lame</b> homepage: <i>http://www.mp3dev.org/mp3/</i></p>
<p><b>TwoLame</b> homepage: <i>http://www.twolame.org/</i></p>
<p><b>Ogg Vorbis</b> homepage: <i>http://www.xiph.org/ogg/vorbis/</i></p>
<p><b>Ogg Opus</b> homepage <i>http://www.opus-codec.org/</i></p>
<p><b>faac</b> homepage: <i>http://www.audiocoding.com/</i></p>
<p><b>libaacplus</b> homepage: <i>http://tipok.org.ua/node/17</i></p>
<p><b>DarkSnow</b> GTK front-end: <i>http://darksnow.radiolivre.org/index.en.html</i> written by Rafael Diniz</p>

---

title: "exfalso(1)"
name: "exfalso"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exfalso/"
description: "exfalso – audio tag editor"
---

<p>exfalso – audio tag editor</p> <h2>SYNOPSIS</h2>
<pre><code>exfalso [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p>Ex Falso displays and edits audio metadata tags. Supported formats include MP3, Ogg Vorbis, FLAC, Musepack (MPC), WavPack, and MOD/XM/IT.</p>
<p>This manual page is only a short reference for Ex Falso. Complete documentation is available at <i>https://quodlibet.readthedocs.io/en/latest/guide/</i>.</p> <h2>OPTIONS</h2>
<p>Ex Falso may be given a directory to open on the command line.</p> <h2>TIED TAGS</h2>
<p>Many places in Ex Falso allow you to use &quot;tied tags&quot;. Tied tags are two tag names joined together with a &quot;~&quot; like &quot;title~version&quot; or &quot;album~part&quot;. Tied tags result in &quot;nice&quot; displays even when one of the tags is missing; for example, &quot;title~version&quot; will result in Title - Version when a version tag is present, but only Title when one isn't. You can tie any number of tags together.</p> <h2>RENAMING FILES</h2>
<p>Ex Falso allows you to rename files based on their tags. In some cases you may wish to alter the filename depending on whether some tags are present or missing, in addition to their values. A common pattern might be</p>
<p><b>&lt;tracknumber&gt;. &lt;title~version&gt;</b></p>
<p>You can use a '|' to only text when a tag is present:</p>
<p><b>&lt;tracknumber|&lt;tracknumber&gt;. &gt;&lt;title~version&gt;</b></p>
<p>You can also specify literal text to use if the tag is missing by adding another '|':</p>
<p><b>&lt;album|&lt;album&gt;|No Album&gt; - &lt;title&gt;</b></p>
<p>See <i>https://quodlibet.readthedocs.io/en/latest/guide/renaming_files.html</i>.</p> <h2>BUGS</h2>
<p>See <i>https://github.com/quodlibet/quodlibet/issues</i> for a list of all currently open bugs and feature requests.</p> <h2>AUTHORS</h2>
<p>Joe Wreschnig and Michael Urman are the primary authors of Ex Falso.</p> <h2>SEE ALSO</h2>
<pre><i>https://quodlibet.readthedocs.io/en/latest/guide/</i>,
<i>https://quodlibet.readthedocs.io/en/latest/guide/faq.html</i></pre>

---

title: "oggz-sort(1)"
name: "oggz-sort"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-sort/"
description: "oggz-sort – Sort the pages of an Ogg file in order of presentation time."
---

<p>oggz-sort – Sort the pages of an Ogg file in order of presentation time.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-sort [-o filename | --output filename ] filename</p><p>oggz-sort [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-sort</b> sorts an Ogg file, interleaving pages in order of presentation time. It correctly interprets the granulepos timestamps of Ogg CELT, CMML, Dirac, FLAC, Kate, Opus, PCM, Speex, Theora, Vorbis and VP8 bitstreams. Run <b>oggz-known-codecs</b><b>(1)</b> for a full list of codecs known by the installed version of oggz.</p>

<p>Some encoders produce files with incorrect page ordering; for example, some audio and video pages may occur out of order. Although these files are usually playable, it can be difficult to accurately seek or scrub on them, increasing the likelihood of glitches during playback. Players may also need to use more memory in order to buffer the audio and video data for synchronized playback, which can be a problem when the files are viewed on low-memory devices.</p>

<p>Some older Ogg encoders also produce pages which incorrectly have granulepos timestamps recorded that shouldn't be: pages which have no completed packets must have a granulepos of -1. <b>oggz-sort</b> will correct such granulepos during the process of sorting.</p>

<p>The tool <b>oggz-validate</b> can be used to check the relative ordering of packets in a file, and also to detect incorrect granulepos on pages with no completed packets. If either of these errors are reported, or use <b>oggz-sort</b> to fix the problem.</p>
 <h2>Options</h2>
<p><b>oggz-sort</b> accepts the following options:</p>
 <h3>Miscellaneous options</h3>
<dl> 
<dt>-o <b>filename</b>, --output <b>filename</b></dt> 
<dd>Write output to the specified <b>filename</b> instead of printing it to standard output.  </dd> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Correct the page ordering in broken.ogv:</p>

<p>oggz sort -o fixed.ogv broken.ogv</p>
 <h2>AUTHOR</h2>
<p>Conrad Parker January 25, 2008;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Annodex Association</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-validate</b><b>(1)</b>, <b>oggz-merge</b><b>(1)</b>, <b>oggz-dump</b><b>(1)</b>, <b>oggz-diff</b><b>(1)</b>, <b>hogg</b><b>(1)</b></p>

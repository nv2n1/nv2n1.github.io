---

title: "bchunk(1)"
name: "bchunk"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bchunk/"
description: "bchunk – CD image format conversion from bin/cue to iso/cdr"
---

<p>bchunk – CD image format conversion from bin/cue to iso/cdr</p> <h2>SYNOPSIS</h2>
<pre><code>bchunk [-v] [-p] [-r] [-w] [-s] &lt;image.bin&gt; &lt;image.cue&gt; &lt;basename&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>bchunk</b> converts a CD image in a &quot;.bin / .cue&quot; format (sometimes &quot;.raw / .cue&quot;) to a set of .iso and .cdr tracks.</p>
<p>The bin/cue format is used by some non-Unix cd-writing software, but is not supported on most other cd-writing programs.</p>
<p>image.bin is the raw cd image file. image.cue is the track index file containing track types and offsets. basename is used for the beginning part of the created track files.</p>
<p>The produced .iso track contains an ISO file system, which can be mounted through a loop device on Linux systems, or written on a CD-R using cdrecord. The .cdr tracks are in the native CD audio format. They can be either written on a CD-R using cdrecord ‐audio, or converted to WAV (or any other sound format for that matter) using sox.</p>
<p>The output type depends on the input type (data is just copied). If the input is in ISO format, the output will be. On the other hand, if the input is raw audio data, the output will be CDR or WAV (the latter if ‐w is given).</p>
<p>It is advisable to edit the .cue file to either MODE2/2352/2048 or MODE2/2352/2324 depending on whether an ISO filesystem or a VCD is desired, respectively. The format itself does not contain this feature and in an ambiguous case it can only guess.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Makes binchunker print some more unnecessary messages, which should not be of interest for anyone.</dd> 
<dt><b>-w</b></dt> 
<dd>Makes binchunker write audio tracks in WAV format.</dd> 
<dt><b>-s</b></dt> 
<dd>Makes binchunker swap byte order in the samples of audio tracks.</dd> 
<dt><b>-p</b></dt> 
<dd>Makes binchunker go into PSX mode and truncate MODE2/2352 tracks to 2336 bytes at offset 0 instead of normal 2048 bytes at offset 24. Use this option if input is in PSX mode.</dd> 
<dt><b>-r</b></dt> 
<dd>Makes binchunker output MODE2/2352 tracks in raw format, from offset 0 for 2352 bytes. Good for MPEG/VCD. Use this option if input is in raw format.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>image.bin</b></dt> 
<dd>Raw CD image file</dd> 
<dt><b>image.cue</b></dt> 
<dd>TOC (Track index, Table Of Contents) file</dd> 
<dt><b>*.iso</b></dt> 
<dd>Tracks in ISO9660 CD filesystem format. Can be either written on a CD-R using cdrecord, or mounted (on Linux platforms at least) through a loop device ('mount track.iso /mnt/cdrom ‐o loop=/dev/loop0,blocksize=1024').</dd> 
<dt><b>*.cdr</b></dt> 
<dd>Audio tracks in native CD audio format. They can be either written on a CD-R using 'cdrecord ‐audio', or converted to WAV (or any other sound format for that matter) using sox ('sox track.cdr track.wav').</dd> 
<dt><b>*.wav</b></dt> 
<dd>Audio tracks in WAV format.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cdrecord</b>(1), <b>mkisofs</b>(8), <b><a href="/docs/linux/man/1-sox/">sox</a></b>(1), <b><a href="/docs/linux/man/1-cdrdao/">cdrdao</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Heikki Hannikainen &lt;hessu@hes.iki.fi&gt; <br/> Bob Marietta &lt;marietrg@SLU.EDU&gt; <br/> Colas Nahaboo &lt;Colas@Nahaboo.com&gt; <br/> Godmar Back &lt;gback@cs.utah.edu&gt; <br/> Matthew Green &lt;mrg@eterna.com.au&gt;</p>

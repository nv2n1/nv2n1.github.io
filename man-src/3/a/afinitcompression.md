---
title: "afinitcompression(3)"
name: "afinitcompression"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afinitcompression/"
description: "afInitCompression – initialize compression for a track in an audio file setup"
---

<p>afInitCompression – initialize compression for a track in an audio file setup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
void afInitCompression(AFfilesetup setup, int track, int compression);</code></pre><h2>PARAMETERS</h2>
<p>setup is a valid file setup returned by <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3).</p>
<p>track specifies a track within the audio file setup. track is always AF_DEFAULT_TRACK for all currently supported file formats.</p>
<p>compression is an identifier specifying the compression type (such as AF_COMPRESSION_G711_ULAW) to be used for audio data in the track.</p> <h2>DESCRIPTION</h2>
<p>Given an AFfilesetup structure created with <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3) and a track identified by track (AF_DEFAULT_TRACK for all currently supported file formats), afInitCompression initializes the track to the specified compression.</p>
<p>The following compression types are currently supported:</p>
<p>AF_COMPRESSION_NONE</p>
<p>no compression</p>
<p>AF_COMPRESSION_G711_ULAW</p>
<p>CCITT G.711 mu-law encoding</p>
<p>AF_COMPRESSION_G711_ALAW</p>
<p>CCITT G.711 A-law encoding</p>
<p>AF_COMPRESSION_IMA</p>
<p>IMA ADPCM encoding</p>
<p>AF_COMPRESSION_MS_ADPCM</p>
<p>MS ADPCM encoding</p>
<p>AF_COMPRESSION_FLAC</p>
<p>FLAC</p>
<p>AF_COMPRESSION_ALAC</p>
<p>Apple Lossless Audio Codec</p> <h2>ERRORS</h2>
<p>afInitCompression can produce the following errors:</p>
<p>AF_BAD_FILESETUP</p> <p>setup represents an invalid file setup.</p> <p>AF_BAD_TRACKID</p> <p>track represents an invalid track identifier.</p> <p>AF_BAD_COMPTYPE</p> <p>compression represents an invalid compression type.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3), <b><a href="/docs/linux/man/3-afinitsampleformat/">afInitSampleFormat</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>

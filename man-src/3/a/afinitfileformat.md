---
title: "afinitfileformat(3)"
name: "afinitfileformat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afinitfileformat/"
description: "afInitFileFormat – initialize file format of an audio file setup"
---

<p>afInitFileFormat – initialize file format of an audio file setup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
void afInitFileFormat(AFfilesetup setup, int fileFormat);</code></pre><h2>PARAMETERS</h2>
<p>setup is a valid file setup created by <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3).</p>
<p>fileFormat is an integer constant specifying a file format.</p> <h2>DESCRIPTION</h2>
<p>Given an AFfilesetup structure created with <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3), afInitFileFormat initializes the file format to that specified by fileFormat.</p>
<p>The following file formats are currently supported:</p>
<p>AF_FILE_RAWDATA</p>
<p>raw audio data</p>
<p>AF_FILE_AIFF</p>
<p>Audio Interchange File Format</p>
<p>AF_FILE_AIFFC</p>
<p>Audio Interchange File Format AIFF-C</p>
<p>AF_FILE_NEXTSND</p>
<p>NeXT .snd/Sun .au</p>
<p>AF_FILE_WAVE</p>
<p>Microsoft RIFF WAVE</p>
<p>AF_FILE_BICSF</p>
<p>Berkeley/IRCAM/CARL Sound File</p>
<p>AF_FILE_AVR</p>
<p>Audio Visual Research</p>
<p>AF_FILE_IFF_8SVX</p>
<p>Amiga IFF/8SVX</p>
<p>AF_FILE_SAMPLEVISION</p>
<p>Sample Vision</p>
<p>AF_FILE_VOC</p>
<p>Creative Voice File</p>
<p>AF_FILE_NIST_SPHERE</p>
<p>NIST SPHERE</p>
<p>AF_FILE_CAF</p>
<p>Core Audio Format</p> <h2>ERRORS</h2>
<p>afInitFileFormat can produce the following errors:</p>
<p>AF_BAD_FILESETUP</p> <p>setup represents an invalid file setup.</p> <p>AF_BAD_FILEFMT</p> <p>fileFormat represents an unknown file format.</p> <p>AF_BAD_NOT_IMPLEMENTED</p> <p>fileFormat represents a file format which is not currently implemented.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>

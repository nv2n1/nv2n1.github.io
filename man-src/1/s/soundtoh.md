---
title: "soundtoh(1)"
name: "soundtoh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-soundtoh/"
description: "soundtoh – convert a sound file to a C language header file"
---

<p>soundtoh – convert a sound file to a C language header file</p> <h2>SYNOPSIS</h2>
<pre><code>soundtoh filename</code></pre><h2>DESCRIPTION</h2>
<p>The <i>soundtoh</i> program will convert a sound file in a format supported by the Network Audio System library into a header file suitable for use with the #include C pre-processor directive. The resulting output is directed to the standard output. The output will look something like:</p>
<pre>/* bark */
#define barkDataFormat	AuFormatULAW8
#define barkSampleRate	8000
#define  barkNumTracks	1
#define barkNumSamples \
    (sizeof(barkSamples) / sizeof(barkSamples[0]) / barkNumTracks)
static char *barkComment = &quot;terrier bark&quot;;
static unsigned char barkSamples[] =
{
    0x57, 0x52, 0x51, 0x55, 0x5d, 0x72, 0xe5, 0xdc, 
    0xdc, 0xe2, 0xed, 0x76, 0x61, 0x5b, 0x59, 0x5e,
                       .
                       .
                       .
    0x66, 0xf0, 0xde, 0xe0, 0xf1, 0x6d, 0x67, 0x6a, 
    0x77, 0xee, 0xe5, 0xe6, 0xf1, 0x71, 0x6b, 
};
</pre>
<p>16-bit samples will be converted appropriately depending upon the endianess of the host machine.</p> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>

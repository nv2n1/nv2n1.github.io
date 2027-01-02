---
title: "AuSoundCreateFileFromBucket(3)"
name: "ausoundcreatefilefrombucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundcreatefilefrombucket/"
description: "AuSoundCreateFileFromBucket"
---

<h2><b>Name</b></h2>
<p><b>AuSoundCreateFileFromBucket</b> - copy the data from a bucket into a file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;
AuBool AuSoundCreateFileFromBucket(server, filename, file_format, bucket, status)
AuServer *server;
char *filename;
int file_format;
AuBucketID bucket;
AuStatus *status;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>filename</i></dt> 
<dd>Specifies the name of the file to use.</dd> 
<dt><i>file format</i></dt> 
<dd>Specifies the format of the file. Currently, the following file formats are supported: <b>SoundFileFormatSnd</b>, <b>SoundFileFormatVoc</b>, <b>SoundFileFormatWave</b>, <b>SoundFileFormatAiff</b>, <b>SoundFileFormatSvx</b>.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the bucket to get the audio data from.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundCreateFileFromBucket</b> creates a file using the audio data from <i>bucket</i> and returns <b>AuTrue</b> if successfull or <b>AuFalse</b> if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadBucket</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundCreateDataFromBucket</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>

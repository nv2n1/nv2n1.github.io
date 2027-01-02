---
title: "mc-encode(1)"
name: "mc-encode"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mc-encode/"
description: "mc-encode – use the Media::Convert library to transcode a file from one format to another"
---

<p>mc-encode – use the Media::Convert library to transcode a file from one format to another</p> <h2>SYNOPSIS</h2>
<pre><code>mc-encode --input input.mkv --output output.webm --profile webm --multipass</code></pre><h2>OPTIONS</h2> <h3><b>--input</b>=FILE</h3>
<p>Use &quot;FILE&quot; as the input file to read video data from. Passed unmodified to <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1)'s &quot;-i&quot; parameter. No default; required.</p> <h3><b>--output</b>=FILE</h3>
<p>Use &quot;FILE&quot; as the output file to write the transcoded video to. Passed unmodified to <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1) as the output file name. Default: the base name (with whatever comes after the final dot, if anything, removed) of the input file, supplemented with the default extension for the used profile.</p> <h3><b>--acopy</b></h3>
<p>Enable the &quot;acopy&quot; option to the Media::Convert::Pipe being used, which tells ffmpeg that it should not transcode the audio but just copy it from one container to another, unmodified.</p> <h3><b>--vcopy</b></h3>
<p>Enable the &quot;vcopy&quot; option to the Media::Convert::Pipe being used, which has the same effect to video that &quot;--acopy&quot; has to audio.</p> <h3><b>--multipass</b></h3>
<p>Enable a 2-pass transcode.</p> <h3><b>--profile</b></h3>
<p>Select the profile to be used.</p>

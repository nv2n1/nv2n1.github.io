---
title: "ambix-interleave(1)"
name: "ambix-interleave"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ambix-interleave/"
description: "ambix-interleave – AMBIsonics eXchange utility"
---

<p>ambix-interleave – AMBIsonics eXchange utility</p> <h2>SYNOPSIS</h2>
<pre><code>ambix-interleave -o outfile [options] infile1...</code></pre><h2>DESCRIPTION</h2>
<p>Merges several audio files into an ambix file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help</dd> 
<dt><b>-o</b>, <b>--output</b></dt> 
<dd>output filename</dd> 
<dt><b>-O</b>, <b>--order</b></dt> 
<dd>force ambisonics order (default: autodetect)</dd> 
<dt><b>-X</b>, <b>--matrix</b></dt> 
<dd>specify adaptor matrix file or a predefined matrix ('FuMa', 'n3d|sid', 'n3d' or 'sid')</dd> 
<dt><b>-b</b>, <b>--blocksize</b></dt> 
<dd>blocksize for copying (default: 1024)</dd>
</dl>
<p>In it's simplest form, you pass it a number of input files, the accumulated channels of which form a full 3d ambisonics set (channel #0 becomes the W-channel,...). The ambisonics order is calculated from the number of channels using N=(O+1)^2.</p>
<p>If you specify the 'order', then all extranous channels will be stored as 'extra' channels.</p>
<p>You can also write extended ambix files, by specifying an adaptor matrix (either a soundfile, where the channels are read as rows and the frames as columns, or by specifying one of the standard matrices), in which case the columns of the matrix define the number of (reduced) ambisonics channels read from the input and the rows of the matrix must form a full 3d ambisonics set. Input channels exceeding the number of matrix columns are stored as 'extra' channels.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: https://git.iem.at/ambisonics/libambix</p>
<p>Home page: http://ambisonics.iem.at/xchange/format</p>

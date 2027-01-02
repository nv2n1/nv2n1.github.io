---
title: "bones-info(1)"
name: "bones-info"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bones-info/"
description: "bones-info – display information about a Nethack bones file"
---

<p>bones-info – display information about a Nethack bones file</p> <h2>SYNOPSIS</h2>
<pre><code>bones-info [-a | --auto] [-b | --big-endian] [--debug] [--help] [-x | --hexadecimal] [-l | --little-endian] [-v | --verbose] [--version] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>bones-info</b> displays information about a Nethack bones file. By default it shows what byte sex it used to read the file and the 4 version numbers which constitute the feature set and platform for the Nethack binary which generated it.</p> <h2>ENDIANNESS (aka BYTE SEX)</h2>
<p>Normally <b>bones-info</b> reads the bones file in little endian order, regardless of the byte sex of the current system, mostly because it was originally written to help with diagnosing problems with hearse and that's the most useful behavior for that purpose. You can use the <b>--auto</b>, <b>--big-endian</b>, and <b>--little-endian</b> switches to change this.</p>
<p><b>--auto</b> is particularly useful (and appropriate) when using <b>--verbose</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--auto</b></dt> 
<dd>Try to guess the right byte sex (little endian or big endian) for each input file. If there doesn't seem to be a right choice, <b>bones-info</b> will output a warning, set a non-zero exit status, and move on to the next file.</dd> 
<dt><b>-b</b>, <b>--big-endian</b></dt> 
<dd>Read the bones files in big endian order, such as is used by Macs. See also &quot;--auto&quot;.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn debugging on.</dd> 
<dt><b>--help</b></dt> 
<dd>Show the usage message and die.</dd> 
<dt><b>-x</b>, <b>--hexadecimal</b></dt> 
<dd>Output numbers in hexadecimal form.</dd> 
<dt><b>-l</b>, <b>--little-endian</b></dt> 
<dd>Read the bones files in little endian order, such as is used by Intel hardware. This is the default, I include it so that you don't have to check what the default is if you know you want it a certain way.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Output more info about the bones file. This tries to decode the 4 version numbers. Its useful when you want to see what the differences are between two sets of version numbers. You'd normally want to use <b>--auto</b> when you use <b>--verbose</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Output the values as used by the hearse server:</p>

<pre> $ bones-info *
 bonD0.0     sex=l v1=1        v2=2          v3=3          v4=4
 bonD0.4.gz  sex=l v1=50593792 v2=10357958   v3=555422078  v4=2759955912
 bonD0.8.Z   sex=l v1=1027     v2=3322682880 v3=2115050273 v4=3365241252
 bonD0.19    sex=l v1=50528512 v2=10357830   v3=555409789  v4=2558629316
 bonM0.1     sex=l v1=50593792 v2=404622406  v3=555417981  v4=2759955916
 bonM0.T     sex=l v1=50593792 v2=1969222    v3=555417981  v4=2759955912
</pre>
<p>Output the real values as seen on the system which wrote the file (by guessing the byte sex of the file):</p>

<pre> $ bones-info --auto *
 bones-info: can't intuit byte sex of bonD0.0
 bonD0.4.gz  sex=l v1=50593792 v2=10357958   v3=555422078  v4=2759955912
 bonD0.8.Z   sex=b v1=50593792 v2=1969350    v3=555422078  v4=2759955912
 bonD0.19    sex=l v1=50528512 v2=10357830   v3=555409789  v4=2558629316
 bonM0.1     sex=l v1=50593792 v2=404622406  v3=555417981  v4=2759955916
 bonM0.T     sex=l v1=50593792 v2=1969222    v3=555417981  v4=2759955912
 zsh: exit 1     bones-info --auto *
</pre>
<p>Decode the version numbers:</p>

<pre> $ bones-info --auto --verbose bonD0.4.gz bonD0.8.Z
 bonD0.4.gz: 18389 bytes
        read as: little endian
    incarnation: 50593792   (3.4.0.0)
    feature_set: 10357958   (REINCARNATION SINKS KOPS MAIL TOURIST STEED
                             TEXTCOLOR INSURANCE ELBERETH EXP_ON_BOTL
                             TIMED_DELAY)
   entity_count: 555422078  (33 artifacts, 433 objects, 382 monsters)
   struct_sizes: 2759955912 (164 flag, 64 obj, 101 monst, 456 you)
 bonD0.8.Z: 22296 bytes
        read as: big endian
    incarnation: 50593792   (3.4.0.0)
    feature_set: 1969350    (REINCARNATION SINKS KOPS MAIL TOURIST STEED
                             TEXTCOLOR INSURANCE ELBERETH EXP_ON_BOTL)
   entity_count: 555422078  (33 artifacts, 433 objects, 382 monsters)
   struct_sizes: 2759955912 (164 flag, 64 obj, 101 monst, 456 you)
 $ _
</pre> <h2>BUGS</h2>
<p>Unsigned longs are assumed to be 4 bytes.</p>
<p>The --auto byte sex detection isn't robust.</p>
<p>It'd be nice to be provide --verbose output for bones files from older versions.</p> <h2>AVAILABILITY</h2>
<p>This program is distributed with the Unix Hearse client. The code is licensed under the GNU GPL. Check http://www.argon.org/~roderick/hearse/ for updated versions.</p> <h2>AUTHOR</h2>
<p>Roderick Schertler &lt;roderick@argon.org&gt;</p>

---

title: "mp4track(1)"
name: "mp4track"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp4track/"
description: "mp4track – manual page for mp4track – MP4v2 2.0.0"
---

<p> mp4track &#8211; manual page for mp4track &#8211; MP4v2 2.0.0</p>
<h2>SYNOPSIS</h2>
<p> <code>mp4track</code> [<i>OPTION</i>]&#8230; [<i>PARAMETERS</i>]&#8230; <i>ACTION file</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> For each mp4 file specified, perform the specified ACTION. An action must be specified. Some options are not applicable to some actions. </p>
<p> ACTIONS</p>
<dl>
<dt><code>--list</code></dt>
<dd> list all tracks in mp4</dd>
<dt><code>--enabled</code> BOOL</dt>
<dd> set trak.tkhd.flags (enabled bit)</dd>
<dt><code>--inmovie</code> BOOL</dt>
<dd> set trak.tkhd.flags (inMovie bit)</dd>
<dt><code>--inpreview</code> BOOL</dt>
<dd> set trak.tkhd.flags (inPreview bit)</dd>
<dt><code>--layer</code> NUM</dt>
<dd> set trak.tkhd.layer</dd>
<dt><code>--altgroup</code> NUM</dt>
<dd> set trak.tkhd.alternate_group</dd>
<dt><code>--volume</code> FLOAT</dt>
<dd> set trak.tkhd.volume</dd>
<dt><code>--width</code> FLOAT</dt>
<dd> set trak.tkhd.width</dd>
<dt><code>--height</code> FLOAT</dt>
<dd> set trak.tkhd.height</dd>
<dt><code>--language</code> CODE</dt>
<dd> set trak.mdia.mdhd.language</dd>
<dt><code>--hdlrname</code> STR</dt>
<dd> set trak.mdia.hdlr.name</dd>
<dt><code>--udtaname</code> STR</dt>
<dd> set trak.udta.name.value</dd>
<dt><code>--udtaname-remove</code></dt>
<dd> remove trak.udta.name atom</dd>
<dt><code>--colr-list</code></dt>
<dd> list all colr-boxes in mp4</dd>
<dt><code>--colr-add</code></dt>
<dd> add colr-box to a video track</dd>
<dt><code>--colr-set</code></dt>
<dd> set colr-box parms</dd>
<dt><code>--colr-remove</code></dt>
<dd> remove colr-box from track</dd>
<dt><code>--pasp-list</code></dt>
<dd> list all pasp-boxes in mp4</dd>
<dt><code>--pasp-add</code></dt>
<dd> add pasp-box to a video track</dd>
<dt><code>--pasp-set</code></dt>
<dd> set pasp-box parms</dd>
<dt><code>--pasp-remove</code></dt>
<dd> remove pasp-box from track</dd></dl>
<p> PARAMETERS</p>
<dl>
<dt><code>--track-any</code></dt>
<dd> act on any/all tracks</dd>
<dt><code>--track-index</code> IDX</dt>
<dd> act on track index IDX</dd>
<dt><code>--track-id</code> ID</dt>
<dd> act on track id ID</dd>
<dt><code>--colr-parms</code> CSV</dt>
<dd> where CSV is IDX1,IDX2,IDX3</dd>
<dt><code>--colr-parm-hd</code></dt>
<dd> equivalent to <code>--colr-parms</code>=<i>1</i>,1,1</dd>
<dt><code>--colr-parm-sd</code></dt>
<dd> equivalent to <code>--colr-parms</code>=<i>6</i>,1,6</dd>
<dt><code>--pasp-parms</code> CSV</dt>
<dd> where CSV is hSPACING,vSPACING</dd></dl>
<p> OPTIONS</p>
<dl>
<dt><code>-z</code>, <code>--optimize</code></dt>
<dd> optimize mp4 file after modification</dd>
<dt><code>-y</code>, <code>--dryrun</code></dt>
<dd> do not actually create or modify any files</dd>
<dt><code>-k</code>, <code>--keepgoing</code></dt>
<dd> continue batch processing even after errors</dd>
<dt><code>-o</code>, <code>--overwrite</code></dt>
<dd> overwrite existing files when creating</dd>
<dt><code>-f</code>, <code>--force</code></dt>
<dd> force overwrite even if file is read-only</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> equivalent to <code>--verbose</code> 0</dd>
<dt><code>-d</code>, <code>--debug</code> NUM</dt>
<dd> increase debug or long-option to set NUM</dd>
<dt><code>-v</code>, <code>--verbose</code> NUM</dt>
<dd> increase verbosity or long-option to set NUM</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> print brief help or long-option for extended help</dd>
<dt><code>--version</code></dt>
<dd> print version information and exit</dd></dl>
<p> DEBUG LEVELS (for raw mp4 file I/O)</p>
<dl>
<dt>0</dt>
<dd> supressed</dd>
<dt>1</dt>
<dd> add warnings and errors (default)</dd>
<dt>2</dt>
<dd> add table details</dd>
<dt>3</dt>
<dd> add implicits</dd>
<dt>4</dt>
<dd> everything</dd></dl>
<p> VERBOSE LEVELS</p>
<dl>
<dt>0</dt>
<dd> warnings and errors</dd>
<dt>1</dt>
<dd> normal informative messages (default)</dd>
<dt>2</dt>
<dd> more informative messages</dd>
<dt>3</dt>
<dd> everything </dd>
</dl>

---
title: "sayonara(1)"
name: "sayonara"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sayonara/"
description: "sayonara – advanced but lightweight audio player and library manager"
---

<p>sayonara – advanced but lightweight audio player and library manager</p> <h2>SYNOPSIS</h2>
<pre><code>sayonara [filelist] [--multi-instances]</code></pre><h2>DESCRIPTION</h2>
<p>Sayonara is a small, clear and fast audio player for Linux written in C++, supported by the Qt framework. It uses Gstreamer as audio backend.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--multi-instances</dt> 
<dd>Allows starting more than one instance of sayonara</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SAYONARA_LIB_DIR</dt> 
<dd>Specify a different directory where to search for library plugins. Default is INSTALL_PREFIX/lib(32|64)?/sayonara, e.g. /usr/lib/sayonara or /usr/local/lib64/sayonara</dd> 
<dt>SAYONARA_SHARE_DIR</dt> 
<dd>Specify a different directory where to search for the translations directory. Default is INSTALL_PREFIX/share/sayonara, e.g. /usr/share/sayonara</dd> 
<dt>SAYONARA_ENGINE_BROADCAST</dt> 
<dd>By specifying OFF as value, the pipeline will be created without the broadcasting part.</dd> 
<dt>SAYONARA_ENGINE_PITCH</dt> 
<dd>By specifying OFF as value, the pipeline will be created without speed/pitch functionality.</dd> 
<dt>SAYONARA_ENGINE_STREAM_RECORDER</dt> 
<dd>By specifying OFF as value, the pipeline will be created without stream recording functionality.</dd> 
<dt>SAYONARA_ENGINE_VISUALIZER</dt> 
<dd>By specifying OFF as value, the pipeline will be created without level/spectrum functionality.</dd>
</dl> <h2>BUGS</h2>
<p>Please file in new bug reports at https://gitlab.com/luciocarreras/sayonara-player</p> <h2>AUTHOR</h2>
<p>Michael Lugmair (sayonara-player@posteo.org)</p>

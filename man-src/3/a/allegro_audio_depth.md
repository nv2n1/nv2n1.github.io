---
title: "ALLEGRO_AUDIO_DEPTH(3)"
name: "allegro_audio_depth"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_audio_depth/"
description: "ALLEGRO_AUDIO_DEPTH – Allegro 5 API"
---

<p>ALLEGRO_AUDIO_DEPTH – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
enum ALLEGRO_AUDIO_DEPTH
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sample depth and type as well as signedness. Mixers only use 32-bit signed float (-1..+1), or 16-bit signed integers. Signedness is determined by an “unsigned” bit-flag applied to the depth value.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_INT8</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_INT16</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_INT24</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_FLOAT32</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_UNSIGNED</dd>
</dl>
<p>For convenience:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_UINT8</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_UINT16</dd> 
<dt>•</dt> 
<dd>ALLEGRO_AUDIO_DEPTH_UINT24</dd>
</dl>

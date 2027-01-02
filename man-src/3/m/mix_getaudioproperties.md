---
title: "MIX_GetAudioProperties(3)"
name: "mix_getaudioproperties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_getaudioproperties/"
description: "MIX_GetAudioProperties – Get the properties associated with a MIX_Audio."
---

<p>MIX_GetAudioProperties – Get the properties associated with a <b>MIX_Audio</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
SDL_PropertiesID MIX_GetAudioProperties(MIX_Audio *audio);</code></pre><h2>DESCRIPTION</h2>
<p>SDL_mixer offers some properties of its own, but this can also be a convenient place to store app-specific data.</p>
<p>A SDL_PropertiesID is created the first time this function is called for a given <b>MIX_Audio</b>, if necessary.</p>
<p>The following read-only properties are provided by SDL_mixer:</p>
<p>• <b>MIX_PROP_METADATA_TITLE_STRING</b>: the audio's title (&quot;Smells Like Teen Spirit&quot;).</p>
<p>• <b>MIX_PROP_METADATA_ARTIST_STRING</b>: the audio's artist name (&quot;Nirvana&quot;).</p>
<p>• <b>MIX_PROP_METADATA_ALBUM_STRING</b>: the audio's album name (&quot;Nevermind&quot;).</p>
<p>• <b>MIX_PROP_METADATA_COPYRIGHT_STRING</b>: the audio's copyright info (&quot;Copyright (c) 1991&quot;)</p>
<p>• <b>MIX_PROP_METADATA_TRACK_NUMBER</b>: the audio's track number on the album (1)</p>
<p>• <b>MIX_PROP_METADATA_TOTAL_TRACKS_NUMBER</b>: the total tracks on the album (13)</p>
<p>• <b>MIX_PROP_METADATA_YEAR_NUMBER</b>: the year the audio was released (1991)</p>
<p>• <b>MIX_PROP_METADATA_DURATION_FRAMES_NUMBER</b>: The sample frames worth of PCM data that comprise this audio. It might be off by a little if the decoder only knows the duration as a unit of time.</p>
<p>• <b>MIX_PROP_METADATA_DURATION_INFINITE_BOOLEAN</b>: if true, audio never runs out of sound to generate. This isn't necessarily always known to SDL_mixer, though.</p>
<p>Other properties, documented with <b>MIX_LoadAudioWithProperties</b>(), may also be present.</p>
<p>Note that the metadata properties are whatever SDL_mixer finds in things like ID3 tags, and they often have very little standardized formatting, may be missing, and can be completely wrong if the original data is untrustworthy (like an MP3 from a P2P file sharing service).</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>audio</i></dt> 
<dd>the audio to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns a valid property ID on success or 0 on failure; call SDL_GetError() for more information.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_mixer 3.0.0.</p>

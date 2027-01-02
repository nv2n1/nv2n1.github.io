---
title: "MIX_Group(3)"
name: "mix_group"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mix_group/"
description: "MIX_Group – An opaque object that represents a grouping of tracks."
---

<p>MIX_Group – An opaque object that represents a grouping of tracks.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_mixer/SDL_mixer.h&gt;
typedef struct MIX_Group MIX_Group;</code></pre><h2>DESCRIPTION</h2>
<p>SDL_mixer offers callbacks at various stages of the mixing pipeline to allow apps to view and manipulate data as it is transformed. Sometimes it is useful to hook in at a point where several tracks--but not all tracks-- have been mixed. For example, when a game is in some options menu, perhaps adjusting game audio but not UI sounds could be useful.</p>
<p>SDL_mixer allows you to assign several tracks to a group, and receive a callback when that group has finished mixing, with a buffer of just that group's mixed audio, before it mixes into the final output.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_mixer 3.0.0.</p>

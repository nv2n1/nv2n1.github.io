---
title: "al_set_sample_instance_channel_matrix(3)"
name: "al_set_sample_instance_channel_matrix"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample_instance_channel_matrix/"
description: "al_set_sample_instance_channel_matrix – Allegro 5 API"
---

<p>al_set_sample_instance_channel_matrix – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample_instance_channel_matrix(ALLEGRO_SAMPLE_INSTANCE *spl, const float *matrix)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the matrix used to mix the channels coming from this instance into the mixer it is attached to. Normally Allegro derives the values of this matrix from the gain and pan settings, as well as the channel configurations of this instance and the mixer it is attached to, but this allows you override that default value. Note that if you do set gain or pan of this instance or the mixer it is attached to, you’ll need to call this function again.</p>
<p>The matrix has mixer channel rows and sample channel columns, and is row major. For example, if you have a stereo sample instance and want to mix it to a 5.1 mixer you could use this code:</p>
<dl> 
 
<dd> <pre>float matrix[] = {
    0.5, 0.0, /* Half left to front left */
    0.0, 0.5, /* Half right to front right */
    0.5, 0.0, /* Half left to rear left */
    0.0, 0.5, /* Half right to rear right */
    0.1, 0.1, /* Mix left and right for center */
    0.1, 0.1, /* Mix left and right for center */
};
al_set_sample_instance_channel_matrix(instance, matrix);
    </pre> </dd>
</dl>
<p>Returns true on success, false on failure (e.g. if this is not attached to a mixer).</p> <h2>SINCE</h2>
<p>5.2.3</p> <p><i>[Unstable API]:</i> New API.</p>

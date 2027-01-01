---
title: "al_set_sample(3)"
name: "al_set_sample"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_sample/"
description: "al_set_sample – Allegro 5 API"
---

<p>al_set_sample – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_set_sample(ALLEGRO_SAMPLE_INSTANCE *spl, ALLEGRO_SAMPLE *data)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Change the sample data that a sample instance plays. This can be quite an involved process.</p>
<p>First, the sample is stopped if it is not already.</p>
<p>Next, if data is NULL, the sample is detached from its parent (if any).</p>
<p>If data is not NULL, the sample may be detached and reattached to its parent (if any). This is not necessary if the old sample data and new sample data have the same frequency, depth and channel configuration. Reattaching may not always succeed.</p>
<p>On success, the sample remains stopped. The playback position and loop end points are reset to their default values. The loop mode remains unchanged.</p>
<p>Returns true on success, false on failure. On failure, the sample will be stopped and detached from its parent.</p> <h2>SEE ALSO</h2>
<p>al_get_sample(3alleg5)</p>

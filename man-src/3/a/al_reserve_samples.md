---
title: "al_reserve_samples(3)"
name: "al_reserve_samples"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_reserve_samples/"
description: "al_reserve_samples – Allegro 5 API"
---

<p>al_reserve_samples – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_reserve_samples(int reserve_samples)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Reserves a number of sample instances, attaching them to the default mixer. If no default mixer is set when this function is called, then it will create one and attach it to the default voice. If no default voice has been set, it, too, will be created.</p>
<p>If you call this function a second time with a smaller number of samples, then the excess internal sample instances will be destroyed causing some sounds to stop and some instances returned by al_lock_sample_id(3alleg5) to be invalidated.</p>
<p>This diagram illustrates the structures that are set up:</p>
<dl> 
 
<dd> <pre>                                      sample instance 1
                                    / sample instance 2
default voice &lt;-- default mixer &lt;---         .
                                    \        .
                                      sample instance N
    </pre> </dd>
</dl>
<p>Returns true on success, false on error. al_install_audio(3alleg5) must have been called first.</p> <h2>SEE ALSO</h2>
<p>al_set_default_mixer(3alleg5), al_play_sample(3alleg5)</p>

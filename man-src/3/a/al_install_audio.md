---
title: "al_install_audio(3)"
name: "al_install_audio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_install_audio/"
description: "al_install_audio – Allegro 5 API"
---

<p>al_install_audio – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_audio.h&gt;
bool al_install_audio(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Install the audio subsystem.</p>
<p>Returns true on success, false on failure.</p> <p>Note: most users will call al_reserve_samples(3alleg5) and al_init_acodec_addon(3alleg5) after this.</p> <h2>SEE ALSO</h2>
<p>al_reserve_samples(3alleg5), al_uninstall_audio(3alleg5), al_is_audio_installed(3alleg5), al_init_acodec_addon(3alleg5)</p>

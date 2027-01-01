---
title: "al_android_set_apk_file_interface(3)"
name: "al_android_set_apk_file_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_android_set_apk_file_interface/"
description: "al_android_set_apk_file_interface – Allegro 5 API"
---

<p>al_android_set_apk_file_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_android.h&gt;
void al_android_set_apk_file_interface(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function will set up a custom ALLEGRO_FILE_INTERFACE(3alleg5) that makes all future calls of al_fopen(3alleg5) read from the applicatons’s APK file.</p> <p><i>Note:</i> Currently, access to the APK file after calling this function is read only.</p> <h2>SINCE</h2>
<p>5.1.2</p>

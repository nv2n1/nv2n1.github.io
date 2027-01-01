---
title: "al_android_set_apk_fs_interface(3)"
name: "al_android_set_apk_fs_interface"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_android_set_apk_fs_interface/"
description: "al_android_set_apk_fs_interface – Allegro 5 API"
---

<p>al_android_set_apk_fs_interface – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_android.h&gt;
void al_android_set_apk_fs_interface(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function will set up a custom ALLEGRO_FS_INTERFACE(3alleg5) which allows working within the APK filesystem. The filesystem root is your assets directory and there is read-only access to all files within.</p> <p><i>Note:</i> Some things like querying file size or attributes are not supported by this. You can always use the PhysFS addon to open the APK file (it is just a regular .zip file) and get more complete information.</p> <h2>SINCE</h2>
<p>5.1.13</p>

---
title: "al_android_get_activity(3)"
name: "al_android_get_activity"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_android_get_activity/"
description: "al_android_get_activity – Allegro 5 API"
---

<p>al_android_get_activity – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_android.h&gt;
jobject al_android_get_activity(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the Java Android activity used by Allegro. This is the same object created by Android from the class you specify in your manifest and either an instance of AllegroActivity or a derived class.</p> <h2>SINCE</h2>
<p>5.2.2</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p>

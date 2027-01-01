---
title: "al_open_video_f(3)"
name: "al_open_video_f"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_video_f/"
description: "al_open_video_f – Allegro 5 API"
---

<p>al_open_video_f – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
ALLEGRO_VIDEO* al_open_video_f(ALLEGRO_FILE *fp, const char *ident)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a video file from an existing ALLEGRO_FILE* using the Allegro file interface system. This allows videos to be loaded from custom sources such as memory streams, virtual file systems, archives, or any other source supported by a custom ALLEGRO_FILE_INTERFACE.</p>
<p><b>Parameters:</b></p>
<dl> 
<dt>•</dt> 
<dd>file: A pointer to an ALLEGRO_FILE object. Ownership of this file is transferred to the video object; the file will be closed automatically when al_close_video is called.</dd>
</dl>
<p><b>Returns:</b> A pointer to a new ALLEGRO_VIDEO object if successful, or NULL on failure.</p>
<p><b>Remarks:</b></p>
<dl> 
<dt>•</dt> 
<dd>The function does <b>not</b> require the file to be seeked or rewound; it reads from the current position.</dd> 
<dt>•</dt> 
<dd>After calling al_open_video_f, you must not manually close the ALLEGRO_FILE; call al_close_video to free all associated resources.</dd> 
<dt>•</dt> 
<dd>This function mirrors the behavior of other _f variants in the Allegro API, enabling video streaming from custom file systems.</dd>
</dl>
<p><b>Example:</b></p>
<dl> 
 
<dd> <pre>ALLEGRO_FILE *f = al_fopen(&quot;video.ogv&quot;, &quot;rb&quot;);
if (f) {
    ALLEGRO_VIDEO *vid = al_open_video_f(f);
    if (vid) {
        float fps = al_get_video_fps(vid);
        // ... use the video ...
        al_close_video(vid); // also closes f
    }
}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_open_video(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.11</p>

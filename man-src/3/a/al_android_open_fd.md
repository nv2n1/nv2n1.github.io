---
title: "al_android_open_fd(3)"
name: "al_android_open_fd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_android_open_fd/"
description: "al_android_open_fd – Allegro 5 API"
---

<p>al_android_open_fd – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_android.h&gt;
int al_android_open_fd(const char *uri, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Opens a file descriptor to access data under a Universal Resource Identifier (URI). This function accepts content:// and file:// URI schemes. You are responsible for closing the returned file descriptor.</p>
<p>The file mode can be &quot;r&quot;, &quot;w&quot;, &quot;rw&quot;, &quot;wt&quot;, &quot;wa&quot; or &quot;rwt&quot;. The exact implementation of these modes differ depending on the underlying content provider. For example, &quot;w&quot; may or may not truncate.</p>
<p>Returns a file descriptor on success or a negative value on an error. On an error, the Allegro errno is set.</p> <p><i>Note:</i> Remember to add to your manifest file the relevant permissions to your app.</p> <p>Example:</p>
<dl> 
 
<dd> <pre>const char *content_uri = &quot;content://...&quot;;
int fd = al_android_open_fd(content_uri, &quot;r&quot;);
if (fd &gt;= 0) {
    ALLEGRO_FILE *f = al_fopen_fd(fd, &quot;r&quot;);
    if (f != NULL) {
        do_something_with(f);
        al_fclose(f);
    }
    else {
        handle_error(al_get_errno());
        close(fd);
    }
}
else {
    handle_error(al_get_errno());
}
    </pre> </dd>
</dl> <h2>SINCE</h2>
<p>5.2.10</p> <h2>SEE ALSO</h2>
<p>al_fopen_fd(3alleg5), al_get_errno(3alleg5)</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p>

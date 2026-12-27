---
title: "SDL_StorageInterface(3)"
name: "sdl_storageinterface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdl_storageinterface/"
description: "SDL_StorageInterface – Function interface for SDL_Storage."
---

<p>SDL_StorageInterface – Function interface for <b>SDL_Storage</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3/SDL_storage.h&gt;
typedef struct SDL_StorageInterface
{
    /* The version of this interface */
    Uint32 version;
    /* Called when the storage is closed */
    bool (SDLCALL *close)(void *userdata);
    /* Optional, returns whether the storage is currently ready for access */
    bool (SDLCALL *ready)(void *userdata);
    /* Enumerate a directory, optional for write-only storage */
    bool (SDLCALL *enumerate)(void *userdata, const char *path, SDL_EnumerateDirectoryCallback callback, void *callback_userdata);
    /* Get path information, optional for write-only storage */
    bool (SDLCALL *info)(void *userdata, const char *path, SDL_PathInfo *info);
    /* Read a file from storage, optional for write-only storage */
    bool (SDLCALL *read_file)(void *userdata, const char *path, void *destination, Uint64 length);
    /* Write a file to storage, optional for read-only storage */
    bool (SDLCALL *write_file)(void *userdata, const char *path, const void *source, Uint64 length);
    /* Create a directory, optional for read-only storage */
    bool (SDLCALL *mkdir)(void *userdata, const char *path);
    /* Remove a file or empty directory, optional for read-only storage */
    bool (SDLCALL *remove)(void *userdata, const char *path);
    /* Rename a path, optional for read-only storage */
    bool (SDLCALL *rename)(void *userdata, const char *oldpath, const char *newpath);
    /* Copy a file, optional for read-only storage */
    bool (SDLCALL *copy)(void *userdata, const char *oldpath, const char *newpath);
    /* Get the space remaining, optional for read-only storage */
    Uint64 (SDLCALL *space_remaining)(void *userdata);
} SDL_StorageInterface;</code></pre><h2>DESCRIPTION</h2>
<p>Apps that want to supply a custom implementation of <b>SDL_Storage</b> will fill in all the functions in this struct, and then pass it to <b>SDL_OpenStorage</b> to create a custom <b>SDL_Storage</b> object.</p>
<p>It is not usually necessary to do this; SDL provides standard implementations for many things you might expect to do with an <b>SDL_Storage</b>.</p>
<p>This structure should be initialized using <b>SDL_INIT_INTERFACE</b>()</p>
 <h2>AVAILABILITY</h2>
<p>This struct is available since SDL 3.2.0.</p>
 <h2>SEE ALSO</h2>
<p><b>SDL_INIT_INTERFACE</b>(3)</p>

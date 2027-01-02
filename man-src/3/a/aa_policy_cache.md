---
title: "aa_policy_cache(3)"
name: "aa_policy_cache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aa_policy_cache/"
description: "aa_policy_cache – an opaque object representing an AppArmor policy cache"
---

<p>aa_policy_cache – an opaque object representing an AppArmor policy cache</p>
<p>aa_policy_cache_new - create a new aa_policy_cache object from a path</p>
<p>aa_policy_cache_ref - increments the ref count of an aa_policy_cache object</p>
<p>aa_policy_cache_unref - decrements the ref count and frees the aa_policy_cache object when 0</p>
<p>aa_policy_cache_remove - removes all policy cache files under a path</p>
<p>aa_policy_cache_replace_all - performs a kernel policy replacement of all cached policies</p>
<p>aa_policy_cache_dir_path - returns the path to the aa_policy_cache directory</p>
<p>aa_policy_cache_dir_path_preview - returns a preview of the path to the aa_policy_cache directory without an existing aa_policy_cache object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
typedef struct aa_policy_cache aa_policy_cache;
int aa_policy_cache_new(aa_policy_cache **policy_cache, aa_features *kernel_features, int dirfd, const char *path, uint16_t max_caches);
int aa_policy_cache_add_ro_dir(aa_policy_cache *policy_cache, int dirfd, const char *path);
aa_policy_cache *aa_policy_cache_ref(aa_policy_cache *policy_cache);
void aa_policy_cache_unref(aa_policy_cache *policy_cache);
int aa_policy_cache_remove(int dirfd, const char *path);
int aa_policy_cache_replace_all(aa_policy_cache *policy_cache, aa_kernel_interface *kernel_interface);
char *aa_policy_cache_dir_path(aa_policy_cache *policy_cache, int level);
char *aa_policy_cache_dir_path_preview(aa_features *kernel_features, int dirfd, const char *path);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The <i>aa_policy_cache</i> object contains information about a set of AppArmor policy cache files. The policy cache files are the binary representation of a human-readable AppArmor profile. The binary representation is the form that is loaded into the kernel.</p>
<p>The <b>aa_policy_cache_new()</b> function creates an <i>aa_policy_cache</i> object based upon a directory file descriptor and path. See the <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) man page for examples of <i>dirfd</i> and <i>path</i>. The <i>path</i> must point to a directory and it will be used as the basis for the location of policy cache files. See <i>aa_policy_cache_dir_path</i> to find out which directory will be used to store the binary policy cache files. If additional overlay cache directories are used (see <i>aa_policy_cache_add_ro_dir</i>) the directory specified in <i>aa_policy_cache_new</i> is the first directory searched and is the writable overlay. If <i>kernel_features</i> is NULL, then the features of the current kernel are used. When specifying a valid <i>kernel_features</i> object, it must be compatible with the features of the kernel of interest. The value of <i>max_caches</i> should be equal to the number of caches that should be allowed before old caches are automatically reaped. The definition of what is considered to be an old cache is private to libapparmor. Specifying 0 means that no new caches should be created and only existing, valid caches may be used. Specifying UINT16_MAX means that a new cache may be created and that the reaping of old caches is disabled. The allocated <i>aa_policy_cache</i> object must be freed using <b>aa_policy_cache_unref()</b>.</p>
<p>The <b>aa_policy_cache_add_ro_dir()</b> function adds an existing cache directory to the policy cache, as a readonly layer under the primary directory the cache was created with. When the cache is searched for an existing cache file the primary directory will be searched and then the readonly directories in the order that they were added to the policy cache. This allows the policy cache to be seeded with precompiled policy that can be updated by overlaying the read only cache file with one written to the primary cache dir.</p>
<p><b>aa_policy_cache_ref()</b> increments the reference count on the <i>policy_cache</i> object.</p>
<p><b>aa_policy_cache_unref()</b> decrements the reference count on the <i>policy_cache</i> object and releases all corresponding resources when the reference count reaches zero.</p>
<p>The <b>aa_policy_cache_remove()</b> function deletes all of the policy cache files based upon a directory file descriptor and path. The <i>path</i> must point to a directory. See the <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) man page for examples of <i>dirfd</i> and <i>path</i>.</p>
<p>The <b>aa_policy_cache_replace_all()</b> function can be used to perform a policy replacement of all of the cache policies in the cache directory represented by the <i>policy_cache</i> object. If <i>kernel_interface</i> is NULL, then the current kernel interface is used. When specifying a valid <i>kernel_interface</i> object, it must be the interface of the currently running kernel.</p>
<p>The <b>aa_policy_cache_dir_path()</b> function provides the path to the cache directory for a <i>policy_cache</i> object at <i>level</i> in the policy cache overlay of cache directories. A <i>level</i> of 0 will always be present and is the first directory to search in an overlay of cache directories, and will also be the writable cache directory layer. Binary policy cache files will be located in the directory returned by this function.</p>
<p>The <b>aa_policy_cache_dir_levels()</b> function provides access to the number of directories that are being overlaid to create the policy cache.</p> <h2>RETURN VALUE</h2>
<p>The <b>aa_policy_cache_new()</b> function returns 0 on success and <i>*policy_cache</i> will point to an <i>aa_policy_cache</i> object that must be freed by <b>aa_policy_cache_unref()</b>. -1 is returned on error, with errno set appropriately, and <i>*policy_cache</i> will be set to NULL.</p>
<p><b>aa_policy_cache_ref()</b> returns the value of <i>policy_cache</i>.</p>
<p><b>aa_policy_cache_remove()</b> and <b>aa_policy_cache_replace_all()</b> return 0 on success. -1 is returned on error, with errno set appropriately.</p>
<p><b>aa_policy_cache_dir_path()</b> returns a path string which must be freed by the caller. NULL is returned on error, with errno set appropriately.</p>
<p><b>aa_policy_cache_dir_levels()</b> returns a number indicating the number of directory levels there are associated with the <i>policy_cache</i>.</p>
<p><b>aa_policy_cache_dir_path_preview()</b> is the same as <b>aa_policy_cache_dir_path()</b> except that it doesn't require an existing <i>aa_policy_cache</i> object. This is useful if the calling program cannot create an <i>aa_policy_cache</i> object due to lack of privileges needed to create the cache directory.</p> <h2>ERRORS</h2>
<p>The errno value will be set according to the underlying error in the <i>aa_policy_cache</i> family of functions that return -1 or NULL on error.</p> <h2>NOTES</h2>
<p>All aa_policy_cache functions described above, except for the <b>aa_policy_cache_dir_path()</b> function was added in libapparmor version 2.13. All the other aa_policy_cache functions described above are present in libapparmor version 2.10.</p>
<p><b>aa_policy_cache_unref()</b> saves the value of errno when called and restores errno before exiting in libapparmor version 2.12 and newer.</p> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b>aa_features</b>(3), <b>aa_kernel_interface</b>(3), <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) and &lt;https://wiki.apparmor.net&gt;.</p>

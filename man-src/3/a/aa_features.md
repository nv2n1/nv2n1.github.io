---
title: "aa_features(3)"
name: "aa_features"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aa_features/"
description: "aa_features – an opaque object representing a set of AppArmor kernel features"
---

<p>aa_features – an opaque object representing a set of AppArmor kernel features</p>
<p>aa_features_new - create a new aa_features object based on a path</p>
<p>aa_features_new_from_string - create a new aa_features object based on a string</p>
<p>aa_features_new_from_kernel - create a new aa_features object based on the current kernel</p>
<p>aa_features_ref - increments the ref count of an aa_features object</p>
<p>aa_features_unref - decrements the ref count and frees the aa_features object when 0</p>
<p>aa_features_write_to_fd - write a string representation of an aa_features object to a file descriptor</p>
<p>aa_features_write_to_file - write a string representation of an aa_features object to a file</p>
<p>aa_features_is_equal - equality test for two aa_features objects</p>
<p>aa_features_supports - provides aa_features object support status</p>
<p>aa_features_id - provides unique identifier for an aa_features object</p>
<p>aa_features_value - the value associated with a given feature.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/apparmor.h&gt;
typedef struct aa_features aa_features;
int aa_features_new(aa_features **features, int dirfd, const char *path);
int aa_features_new_from_file(aa_features **features, int file);
int aa_features_new_from_string(aa_features **features, const char *string, size_t size);
int aa_features_new_from_kernel(aa_features **features);
aa_features *aa_features_ref(aa_features *features);
void aa_features_unref(aa_features *features);
int aa_features_write_to_fd(aa_features *features, int fd);
int aa_features_write_to_file(aa_features *features, int dirfd, const char *path);
bool aa_features_is_equal(aa_features *features1, aa_features *features2);
bool aa_features_supports(aa_features *features, const char *str);
char *aa_features_id(aa_features *features);
char *aa_features_value(aa_features *features, const char *str, size_t *len);</code></pre><p>Link with -lapparmor when compiling.</p><h2>DESCRIPTION</h2>
<p>The <i>aa_features</i> object contains information about the AppArmor features supported by a kernel. The feature support information is based upon the files AppArmor represents in securityfs, which is typically found at /sys/kernel/security/apparmor/features/. That information may be parsed and turned into a string or flat file in order to represent a set of features of a kernel that is not currently running.</p>
<p>The <b>aa_features_new()</b> function creates an <i>aa_features</i> object based upon a directory file descriptor and path. The <i>path</i> can point to a file or directory. See the <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) man page for examples of <i>dirfd</i> and <i>path</i>. The allocated <i>features</i> object must be freed using <b>aa_features_unref()</b>.</p>
<p>The <b>aa_features_new_from_file()</b> function is similar except that it accepts an open file as the argument. The allocated <i>features</i> object must be freed using <b>aa_features_unref()</b>.</p>
<p>The <b>aa_features_new_from_string()</b> function is similar except that it accepts a NUL-terminated string representation of the AppArmor features as the <i>string</i> argument. The length of the features string, not counting the NUL-terminator, must be specified as the <i>size</i> argument. The allocated <i>features</i> object must be freed using <b>aa_features_unref()</b>.</p>
<p>The <b>aa_features_new_from_kernel()</b> function creates an <i>aa_features</i> object from the current running kernel. The allocated <i>features</i> object must be freed using <b>aa_features_unref()</b>.</p>
<p><b>aa_features_ref()</b> increments the reference count on the <i>features</i> object.</p>
<p><b>aa_features_unref()</b> decrements the reference count on the <i>features</i> object and releases all corresponding resources when the reference count reaches zero.</p>
<p>The <b>aa_features_write_to_fd()</b> function writes a string representation of the <i>features</i> object to the file descriptor specified by the <i>fd</i>.</p>
<p>The <b>aa_features_write_to_file()</b> function writes a string representation of the <i>features</i> object to the file specified by the <i>dirfd</i> and <i>path</i> combination.</p>
<p><b>aa_features_is_equal()</b> can be used to detect if the <i>features1</i> and <i>features2</i> objects are equal. The definition of equality is private to libapparmor and may be changed in ways that do not break backward compatibility.</p>
<p>The <b>aa_features_supports()</b> function can be used to query the <i>features</i> object to determine if a feature is supported. The <i>str</i> argument should be equal to the path, relative to the &quot;apparmor/features/&quot; directory of securityfs, of the feature to query. For example, to test if policy version 6 is supported, <i>str</i> would be &quot;policy/versions/v6&quot;.</p>
<p>The <b>aa_features_id()</b> function returns a string representation of an identifier that can be used to uniquely identify an <i>aa_features</i> object. The mechanism for generating the string representation is internal to libapparmor and subject to change but an example implementation is applying a hash function to the features string.</p> <h2>RETURN VALUE</h2>
<p>The <b>aa_features_new()</b> family of functions return 0 on success and <i>*features</i> will point to an <i>aa_features</i> object that must be freed by <b>aa_features_unref()</b>. -1 is returned on error, with errno set appropriately, and <i>*features</i> will be set to NULL.</p>
<p><b>aa_features_ref()</b> returns the value of <i>features</i>.</p>
<p><b>aa_features_write_to_file()</b> returns 0 on success. -1 is returned on error, with errno set appropriately.</p>
<p><b>aa_features_is_equal()</b> returns true if <i>features1</i> and <i>features2</i> are equal and false if they are not equal.</p>
<p><b>aa_features_supports()</b> returns true if the feature represented by <i>str</i> is supported and false if it is not supported.</p>
<p><b>aa_features_id()</b> returns a string identifying <i>features</i> which must be freed by the caller. NULL is returned on error, with errno set appropriately.</p>
<p><b>aa_features_value()</b> returns a null terminated string with is associated length which must be freed by the caller. NULL is returned on error, with errno set to ENOENT if the feature was not found, ENODIR if the specified feature does not resolve to a leaf feature.</p> <h2>ERRORS</h2>
<p>The errno value will be set according to the underlying error in the <i>aa_features</i> family of functions that return -1 or NULL on error.</p> <h2>NOTES</h2>
<p>The <b>aa_features_id()</b> function can be found in libapparmor version 2.13. All the other aa_feature functions described above are present in libapparmor version 2.10.</p>
<p><b>aa_features_unref()</b> saves the value of errno when called and restores errno before exiting in libapparmor version 2.12 and newer.</p> <h2>BUGS</h2>
<p>None known. If you find any, please report them at &lt;https://gitlab.com/apparmor/apparmor/-/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), <b><a href="/docs/linux/man/1-aa-features-abi/">aa-features-abi</a></b>(1) and &lt;https://wiki.apparmor.net&gt;.</p>

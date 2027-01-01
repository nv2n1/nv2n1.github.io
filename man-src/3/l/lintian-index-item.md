---
title: "Lintian::Index::Item(3)"
name: "lintian-index-item"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-index-item/"
description: "Lintian::Index::Item – Lintian representation of a path entry in a package"
---

<p>Lintian::Index::Item – Lintian representation of a path entry in a package</p> <h2>SYNOPSIS</h2>
<pre><code>    my ($name, $type, $dir) = ('lintian', 'source', '/path/to/entry');</code></pre><h2>INSTANCE METHODS</h2>
<dl> 
<dt>init_from_tar_output</dt> 
 
<dt>get_quoted_filename</dt> 
 
<dt>unescape_c_style</dt> 
 
<dt>bytes_match(REGEX)</dt> 
<dd>Returns the matched string if REGEX matches the file's byte contents, or $EMPTY otherwise.</dd> 
<dt>mentions_in_operation(REGEX)</dt> 
<dd>Returns the matched string if REGEX matches in a file location that is likely an operation (vs text), or $EMPTY otherwise.</dd> 
<dt>magic(COUNT)</dt> 
<dd>Returns the specified COUNT of magic bytes for the file.</dd> 
<dt>&quot;hashbang&quot;</dt> 
<dd>Returns the &quot;hashbang&quot; for the file if it is a script.</dd> 
<dt>interpreter_with_options</dt> 
<dd>Returns the interpreter requested by a script with options after stripping &quot;env&quot;.</dd> 
<dt>interpreter</dt> 
<dd>Returns the interpreter requested by a script but strips &quot;env&quot;.</dd> 
<dt>&quot;calls_env&quot;</dt> 
<dd>Returns true if file is a script that calls &quot;env&quot;.</dd> 
<dt>&quot;is_shell_script&quot;</dt> 
<dd>Returns true if file is a script requesting a recognized shell interpreter.</dd> 
<dt>is_elf</dt> 
<dd>Returns true if file is an ELF executable, and false otherwise.</dd> 
<dt>is_script</dt> 
<dd>Returns true if file is a script and false otherwise.</dd> 
<dt>is_maintainer_script</dt> 
<dd>Returns true if file is a maintainer script and false otherwise.</dd> 
<dt>identity</dt> 
<dd>Returns the owner and group of the path, separated by a slash. <p>NB: If only numerical owner information is available in the package, this may return a numerical owner (except uid 0 is always mapped to &quot;root&quot;)</p> </dd> 
<dt>operm</dt> 
<dd>Returns the file permissions of this object in octal (e.g. 0644). <p>NB: This is only well defined for file entries that are subject to permissions (e.g. files). Particularly, the value is not well defined for symlinks.</p> </dd> 
<dt>octal_permissions</dt> 
 
<dt>children</dt> 
<dd>Returns a list of children (as Lintian::File::Path objects) of this entry. The list and its contents should not be modified. <p>Only returns direct children of this directory. The entries are sorted by name.</p> <p>NB: Returns the empty list for non-dir entries.</p> </dd> 
<dt>descendants</dt> 
<dd>Returns a list of children (as Lintian::File::Path objects) of this entry. The list and its contents should not be modified. <p>Descends recursively into subdirectories and return the descendants in breadth-first order. Children of a given directory will be sorted by name.</p> <p>NB: Returns the empty list for non-dir entries.</p> </dd> 
<dt>timestamp</dt> 
<dd>Returns a Unix timestamp for the given path. This is a number of seconds since the start of Unix epoch in UTC.</dd> 
<dt>child(BASENAME)</dt> 
<dd>Returns the child named BASENAME if it is a child of this directory. Otherwise, this method returns &quot;undef&quot;. <p>Even for directories, BASENAME should not end with a slash.</p> <p>When invoked on non-dirs, this method always returns &quot;undef&quot;.</p> <p>Example:</p>  <pre>  $dir_entry-&gt;child('foo') =&gt; $entry OR undef
    </pre> </dd> 
<dt>is_symlink</dt> 
<dd>Returns a truth value if this entry is a symlink.</dd> 
<dt>is_hardlink</dt> 
<dd>Returns a truth value if this entry is a hardlink to a regular file. <p>NB: The target of a hardlink is always a regular file (and not a dir etc.).</p> </dd> 
<dt>is_dir</dt> 
<dd>Returns a truth value if this entry is a dir. <p>NB: Unlike the &quot;-d $dir&quot; operator this will never return true for symlinks, even if the symlink points to a dir.</p> </dd> 
<dt>is_file</dt> 
<dd>Returns a truth value if this entry is a regular file (or a hardlink to one). <p>NB: Unlike the &quot;-f $file&quot; operator this will never return true for symlinks, even if the symlink points to a file (or hardlink).</p> </dd> 
<dt>is_regular_file</dt> 
<dd>Returns a truth value if this entry is a regular file. <p>This is eqv. to $path-&gt;is_file and not $path-&gt;is_hardlink.</p> <p>NB: Unlike the &quot;-f $file&quot; operator this will never return true for symlinks, even if the symlink points to a file.</p> </dd> 
<dt>link_normalized</dt> 
<dd>Returns the target of the link normalized against it's directory name. If the link cannot be normalized or normalized path might escape the package root, this method returns &quot;undef&quot;. <p>NB: This method will return the empty string for links pointing to the root dir of the package.</p> <p>Only available on &quot;links&quot; (i.e. symlinks or hardlinks). On non-links this will croak.</p> <p><i>Symlinks only</i>: If you want the symlink target as a Lintian::File::Path object, use the resolve_path method with no arguments instead.</p> </dd> 
<dt>is_readable</dt> 
<dd>Returns a truth value if the permission bits of this entry have at least one bit denoting readability set (bitmask 0444).</dd> 
<dt>is_writable</dt> 
<dd>Returns a truth value if the permission bits of this entry have at least one bit denoting writability set (bitmask 0222).</dd> 
<dt>is_executable</dt> 
<dd>Returns a truth value if the permission bits of this entry have at least one bit denoting executability set (bitmask 0111).</dd> 
<dt>all_bits_set</dt> 
 
<dt>is_setuid</dt> 
 
<dt>is_setgid</dt> 
 
<dt>unpacked_path</dt> 
<dd>Returns the path to this object on the file system, which must be a regular file, a hardlink or a directory. <p>This method may fail if:</p> </dd>
</dl> <ul> <li>The object is neither a directory or a file-like object (e.g. a named pipe).</li> <li>If the object is dangling symlink or the path traverses a symlink outside the package root.</li>
</ul> <p>To test if this is safe to call, if the target is (supposed) to be a:</p>
<ul> <li>file or hardlink then test with &quot;is_open_ok&quot;.</li> <li>dir then assert resolve_path returns a defined entry, for which &quot;is_dir&quot; returns a truth value.</li>
</ul> 
<dl> 
<dt>is_open_ok</dt> 
<dd>Returns a truth value if it is safe to attempt open a read handle to the underlying file object. <p>Returns a truth value if the path may be opened.</p> </dd> 
<dt>follow</dt> 
<dd>Return dereferenced link if applicable</dd> 
<dt>resolve_path([PATH])</dt> 
<dd>Resolve PATH relative to this path entry. <p>If PATH starts with a slash and the file hierarchy has a well-defined root directory, then PATH will instead be resolved relatively to the root dir. If the file hierarchy does not have a well-defined root dir (e.g. for source packages), this method will return &quot;undef&quot;.</p> <p>If PATH is omitted, then the entry is resolved and the target is returned if it is valid. Except for symlinks, all entries always resolve to themselves. NB: hardlinks also resolve as themselves.</p> <p>It is an error to attempt to resolve a PATH against a non-directory and non-symlink entry - as such resolution would always fail (i.e. foo/../bar is an invalid path unless foo is a directory or a symlink to a dir).</p> <p>The resolution takes symlinks into account and following them provided that the target path is valid (and can be followed safely). If the path is invalid or circular (symlinks), escapes the root directory or follows an unsafe symlink, the method returns &quot;undef&quot;. Otherwise, it returns the path entry that denotes the target path.</p> <p>If PATH contains at least one path segment and ends with a slash, then the resolved path will end in a directory (or fail). Otherwise, the resolved PATH can end in any entry <i>except</i> a symlink.</p> <p>Examples:</p>  <pre>  $symlink_entry-&gt;resolve_path =&gt; $nonsymlink_entry OR undef
  $x-&gt;resolve_path =&gt; $x
  For directory or symlink entries (dol), you can also resolve a path:
  $dol_entry-&gt;resolve_path('some/../where') =&gt; $nonsymlink_entry OR undef
  # Note the trailing slash
  $dol_entry-&gt;resolve_path('some/../where/') =&gt; $dir_entry OR undef
    </pre> </dd> 
<dt>name</dt> 
<dd>Returns the name of the file (relative to the package root). <p>NB: It will never have any leading &quot;./&quot; (or &quot;/&quot;) in it.</p> </dd> 
<dt>basename</dt> 
<dd>Returns the &quot;filename&quot; part of the name, similar <b><a href="/docs/linux/man/1-basename/">basename</a></b>(1) or File::Basename::basename (without passing a suffix to strip in either case). <p>NB: Returns the empty string for the &quot;root&quot; dir.</p> </dd> 
<dt>dirname</dt> 
<dd>Returns the &quot;directory&quot; part of the name, similar to <b><a href="/docs/linux/man/1-dirname/">dirname</a></b>(1) or File::Basename::dirname. The dirname will end with a trailing slash (except the &quot;root&quot; dir - see below). <p>NB: Returns the empty string for the &quot;root&quot; dir.</p> </dd> 
<dt>link</dt> 
<dd>If this is a link (i.e. is_symlink or is_hardlink returns a truth value), this method returns the target of the link. <p>If this is not a link, then this returns undef.</p> <p>If the path is a symlink this method can be used to determine if the symlink is relative or absolute. This is <i>not</i> true for hardlinks, where the link target is always relative to the root.</p> <p>NB: Even for symlinks, a leading &quot;./&quot; will be stripped.</p> </dd> 
<dt>normalized</dt> 
 
<dt>faux</dt> 
<dd>Returns a truth value if this entry absent in the package. This can happen if a package does not include all intermediate directories.</dd> 
<dt>size</dt> 
<dd>Returns the size of the path in bytes. <p>NB: Only regular files can have a non-zero file size.</p> </dd> 
<dt>date</dt> 
<dd>Return the modification date as YYYY-MM-DD.</dd> 
<dt>time</dt> 
 
<dt>perm</dt> 
 
<dt>path_info</dt> 
 
<dt>owner</dt> 
<dd>Returns the owner of the path entry as a username. <p>NB: If only numerical owner information is available in the package, this may return a numerical owner (except uid 0 is always mapped to &quot;root&quot;)</p> </dd> 
<dt>group</dt> 
<dd>Returns the group of the path entry as a username. <p>NB: If only numerical owner information is available in the package, this may return a numerical group (except gid 0 is always mapped to &quot;root&quot;)</p> </dd> 
<dt>uid</dt> 
<dd>Returns the uid of the owner of the path entry. <p>NB: If the uid is not available, 0 will be returned. This usually happens if the numerical data is not collected (e.g. in source packages)</p> </dd> 
<dt>gid</dt> 
<dd>Returns the gid of the owner of the path entry. <p>NB: If the gid is not available, 0 will be returned. This usually happens if the numerical data is not collected (e.g. in source packages)</p> </dd> 
<dt>file_type</dt> 
<dd>Return the data from <b><a href="/docs/linux/man/1-file/">file</a></b>(1) if it has been collected. <p>Note this is only defined for files as Lintian only runs <b><a href="/docs/linux/man/1-file/">file</a></b>(1) on files.</p> </dd> 
<dt>java_info</dt> 
 
<dt>strings</dt> 
 
<dt>&quot;basedir&quot;</dt> 
 
<dt>index</dt> 
 
<dt>parent_dir</dt> 
 
<dt>child_table</dt> 
 
<dt>sorted_children</dt> 
<dd>Returns the parent directory entry of this entry as a Lintian::File::Path. <p>NB: Returns &quot;undef&quot; for the &quot;root&quot; dir.</p> </dd> 
<dt>&quot;childnames&quot;</dt> 
 
<dt>parent_dir</dt> 
<dd>Return the parent dir entry of this the path entry.</dd> 
<dt>dereferenced</dt> 
 
<dt>elf</dt> 
 
<dt>elf_by_member</dt> 
 
<dt>pointer</dt> 
 
<dt>bytes</dt> 
<dd>Returns verbatim file contents as a scalar.</dd> 
<dt>is_valid_utf8</dt> 
<dd>Boolean true if file contents are valid UTF-8.</dd> 
<dt>decoded_utf8</dt> 
<dd>Returns a decoded, wide-character string if file contents are valid UTF-8.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>

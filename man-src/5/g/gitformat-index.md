---
title: "gitformat-index(5)"
name: "gitformat-index"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gitformat-index/"
description: "gitformat-index – Git index format"
---

<p>gitformat-index – Git index format</p> <h2>SYNOPSIS</h2>
<pre><code>$GIT_DIR/index</code></pre><h2>DESCRIPTION</h2>
<p>Git index format</p> <h2>THE GIT INDEX FILE HAS THE FOLLOWING FORMAT</h2> <pre>All binary numbers are in network byte order.
In a repository using the traditional SHA-1, checksums and object IDs
(object names) mentioned below are all computed using SHA-1.  Similarly,
in SHA-256 repositories, these values are computed using SHA-256.
Version 2 is described here unless stated otherwise.</pre> 
<p>•A 12-byte header consisting of</p> <pre>4-byte signature:
  The signature is { 'D', 'I', 'R', 'C' } (stands for &quot;dircache&quot;)</pre>  <pre>4-byte version number:
  The current supported versions are 2, 3 and 4.</pre>  <pre>32-bit number of index entries.</pre> 
<p>•A number of sorted index entries (see below).</p>

<p>•Extensions</p> <pre>Extensions are identified by signature. Optional extensions can
be ignored if Git does not understand them.</pre>  <pre>4-byte extension signature. If the first byte is 'A'..'Z' the
extension is optional and can be ignored.</pre>  <pre>32-bit size of the extension</pre>  <pre>Extension data</pre> 
<p>•Hash checksum over the content of the index file before this checksum.</p> <h2>INDEX ENTRY</h2> <pre>Index entries are sorted in ascending order on the name field,
interpreted as a string of unsigned bytes (i.e. memcmp() order, no
localization, no special casing of directory separator '/'). Entries
with the same name are sorted by their stage field.</pre>  <pre>An index entry typically represents a file. However, if sparse-checkout
is enabled in cone mode (`core.sparseCheckoutCone` is enabled) and the
`extensions.sparseIndex` extension is enabled, then the index may
contain entries for directories outside of the sparse-checkout definition.
These entries have mode `040000`, include the `SKIP_WORKTREE` bit, and
the path ends in a directory separator.</pre>  <pre>32-bit ctime seconds, the last time a file's metadata changed
  this is stat(2) data</pre>  <pre>32-bit ctime nanosecond fractions
  this is stat(2) data</pre>  <pre>32-bit mtime seconds, the last time a file's data changed
  this is stat(2) data</pre>  <pre>32-bit mtime nanosecond fractions
  this is stat(2) data</pre>  <pre>32-bit dev
  this is stat(2) data</pre>  <pre>32-bit ino
  this is stat(2) data</pre>  <pre>32-bit mode, split into (high to low bits)</pre>  <pre>16-bit unused, must be zero</pre>  <pre>4-bit object type
  valid values in binary are 1000 (regular file), 1010 (symbolic link)
  and 1110 (gitlink)</pre>  <pre>3-bit unused, must be zero</pre>  <pre>9-bit unix permission. Only 0755 and 0644 are valid for regular files.
Symbolic links and gitlinks have value 0 in this field.</pre>  <pre>32-bit uid
  this is stat(2) data</pre>  <pre>32-bit gid
  this is stat(2) data</pre>  <pre>32-bit file size
  This is the on-disk size from stat(2), truncated to 32-bit.</pre>  <pre>Object name for the represented object</pre>  <pre>A 16-bit 'flags' field split into (high to low bits)</pre>  <pre>1-bit assume-valid flag</pre>  <pre>1-bit extended flag (must be zero in version 2)</pre>  <pre>2-bit stage (during merge)</pre>  <pre>12-bit name length if the length is less than 0xFFF; otherwise 0xFFF
is stored in this field.</pre>  <pre>(Version 3 or later) A 16-bit field, only applicable if the
&quot;extended flag&quot; above is 1, split into (high to low bits).</pre>  <pre>1-bit reserved for future</pre>  <pre>1-bit skip-worktree flag (used by sparse checkout)</pre>  <pre>1-bit intent-to-add flag (used by &quot;git add -N&quot;)</pre>  <pre>13-bit unused, must be zero</pre>  <pre>Entry path name (variable length) relative to top level directory
  (without leading slash). '/' is used as path separator. The special
  path components &quot;.&quot;, &quot;..&quot; and &quot;.git&quot; (without quotes) are disallowed.
  Trailing slash is also disallowed.</pre>  <pre>The exact encoding is undefined, but the '.' and '/' characters
are encoded in 7-bit ASCII and the encoding cannot contain a NUL
byte (iow, this is a UNIX pathname).</pre>  <pre>(Version 4) In version 4, the entry path name is prefix-compressed
  relative to the path name for the previous entry (the very first
  entry is encoded as if the path name for the previous entry is an
  empty string).  At the beginning of an entry, an integer N in the
  variable width encoding (the same encoding as the offset is encoded
  for OFS_DELTA pack entries; see linkgit:gitformat-pack[5]) is stored, followed
  by a NUL-terminated string S.  Removing N bytes from the end of the
  path name for the previous entry, and replacing it with the string S
  yields the path name for this entry.</pre>  <pre>1-8 nul bytes as necessary to pad the entry to a multiple of eight bytes
while keeping the name NUL-terminated.</pre>  <pre>(Version 4) In version 4, the padding after the pathname does not
exist.</pre>  <pre>Interpretation of index entries in split index mode is completely
different. See below for details.</pre> <h2>EXTENSIONS</h2> <h3>Cache tree</h3> <pre>Since the index does not record entries for directories, the cache
entries cannot describe tree objects that already exist in the object
database for regions of the index that are unchanged from an existing
commit. The cache tree extension stores a recursive tree structure that
describes the trees that already exist and completely match sections of
the cache entries. This speeds up tree object generation from the index
for a new commit by only computing the trees that are &quot;new&quot; to that
commit. It also assists when comparing the index to another tree, such
as `HEAD^{tree}`, since sections of the index can be skipped when a tree
comparison demonstrates equality.</pre>  <pre>The recursive tree structure uses nodes that store a number of cache
entries, a list of subnodes, and an object ID (OID). The OID references
the existing tree for that node, if it is known to exist. The subnodes
correspond to subdirectories that themselves have cache tree nodes. The
number of cache entries corresponds to the number of cache entries in
the index that describe paths within that tree's directory.</pre>  <pre>The extension tracks the full directory structure in the cache tree
extension, but this is generally smaller than the full cache entry list.</pre>  <pre>When a path is updated in index, Git invalidates all nodes of the
recursive cache tree corresponding to the parent directories of that
path. We store these tree nodes as being &quot;invalid&quot; by using &quot;-1&quot; as the
number of cache entries. Invalid nodes still store a span of index
entries, allowing Git to focus its efforts when reconstructing a full
cache tree.</pre>  <pre>The signature for this extension is { 'T', 'R', 'E', 'E' }.</pre>  <pre>A series of entries fill the entire extension; each of which
consists of:</pre> 
<p>•NUL-terminated path component (relative to its parent directory);</p>

<p>•ASCII decimal number of entries in the index that is covered by the tree this entry represents (entry_count);</p>

<p>•A space (ASCII 32);</p>

<p>•ASCII decimal number that represents the number of subtrees this tree has;</p>

<p>•A newline (ASCII 10); and</p>

<p>•Object name for the object that would result from writing this span of index as a tree.</p> <pre>An entry can be in an invalidated state and is represented by having
a negative number in the entry_count field. In this case, there is no
object name and the next entry starts immediately after the newline.
When writing an invalid entry, -1 should always be used as entry_count.</pre>  <pre>The entries are written out in the top-down, depth-first order.  The
first entry represents the root level of the repository, followed by the
first subtree--let's call this A--of the root level (with its name
relative to the root level), followed by the first subtree of A (with
its name relative to A), and so on. The specified number of subtrees
indicates when the current level of the recursive stack is complete.</pre> <h3>Resolve undo</h3> <pre>A conflict is represented in the index as a set of higher stage entries.
When a conflict is resolved (e.g. with &quot;git add path&quot;), these higher
stage entries will be removed and a stage-0 entry with proper resolution
is added.</pre>  <pre>When these higher stage entries are removed, they are saved in the
resolve undo extension, so that conflicts can be recreated (e.g. with
&quot;git checkout -m&quot;), in case users want to redo a conflict resolution
from scratch.</pre>  <pre>The signature for this extension is { 'R', 'E', 'U', 'C' }.</pre>  <pre>A series of entries fill the entire extension; each of which
consists of:</pre> 
<p>•NUL-terminated pathname the entry describes (relative to the root of the repository, i.e. full pathname);</p>

<p>•Three NUL-terminated ASCII octal numbers, entry mode of entries in stage 1 to 3 (a missing stage is represented by &quot;0&quot; in this field); and</p>

<p>•At most three object names of the entry in stages from 1 to 3 (nothing is written for a missing stage).</p> <h3>Split index</h3> <pre>In split index mode, the majority of index entries could be stored
in a separate file. This extension records the changes to be made on
top of that to produce the final index.</pre>  <pre>The signature for this extension is { 'l', 'i', 'n', 'k' }.</pre>  <pre>The extension consists of:</pre> 
<p>•Hash of the shared index file. The shared index file path is $GIT_DIR/sharedindex.&lt;hash&gt;. If all bits are zero, the index does not require a shared index file.</p>

<p>•An ewah-encoded delete bitmap, each bit represents an entry in the shared index. If a bit is set, its corresponding entry in the shared index will be removed from the final index. Note, because a delete operation changes index entry positions, but we do need original positions in replace phase, it’s best to just mark entries for removal, then do a mass deletion after replacement.</p>

<p>•An ewah-encoded replace bitmap, each bit represents an entry in the shared index. If a bit is set, its corresponding entry in the shared index will be replaced with an entry in this index file. All replaced entries are stored in sorted order in this index. The first &quot;1&quot; bit in the replace bitmap corresponds to the first index entry, the second &quot;1&quot; bit to the second entry and so on. Replaced entries may have empty path names to save space.</p> <pre>The remaining index entries after replaced ones will be added to the
final index. These added entries are also sorted by entry name then
stage.</pre> <h2>UNTRACKED CACHE</h2> <pre>Untracked cache saves the untracked file list and necessary data to
verify the cache. The signature for this extension is { 'U', 'N',
'T', 'R' }.</pre>  <pre>The extension starts with</pre> 
<p>•A sequence of NUL-terminated strings, preceded by the size of the sequence in variable width encoding. Each string describes the environment where the cache can be used.</p>

<p>•Stat data of $GIT_COMMON_DIR/info/exclude. See &quot;Index entry&quot; section from ctime field until &quot;file size&quot;.</p>

<p>•Stat data of core.excludesFile</p>

<p>•32-bit dir_flags (see struct dir_struct)</p>

<p>•Hash of $GIT_COMMON_DIR/info/exclude. A null hash means the file does not exist.</p>

<p>•Hash of core.excludesFile. A null hash means the file does not exist.</p>

<p>•NUL-terminated string of per-dir exclude file name. This usually is &quot;.gitignore&quot;.</p>

<p>•The number of following directory blocks, variable width encoding. If this number is zero, the extension ends here with a following NUL.</p>

<p>•A number of directory blocks in depth-first-search order, each consists of</p>

<p>•The number of untracked entries, variable width encoding.</p>

<p>•The number of sub-directory blocks, variable width encoding.</p>

<p>•The directory name terminated by NUL.</p>

<p>•A number of untracked file/dir names terminated by NUL.</p>
<p>The remaining data of each directory block is grouped by type:</p>

<p>•An ewah bitmap, the n-th bit marks whether the n-th directory has valid untracked cache entries.</p>

<p>•An ewah bitmap, the n-th bit records &quot;check-only&quot; bit of read_directory_recursive() for the n-th directory.</p>

<p>•An ewah bitmap, the n-th bit indicates whether hash and stat data is valid for the n-th directory and exists in the next data.</p>

<p>•An array of stat data. The n-th data corresponds with the n-th &quot;one&quot; bit in the previous ewah bitmap.</p>

<p>•An array of hashes. The n-th hash corresponds with the n-th &quot;one&quot; bit in the previous ewah bitmap.</p>

<p>•One NUL.</p> <h2>FILE SYSTEM MONITOR CACHE</h2> <pre>The file system monitor cache tracks files for which the core.fsmonitor
hook has told us about changes.  The signature for this extension is
{ 'F', 'S', 'M', 'N' }.</pre>  <pre>The extension starts with</pre> 
<p>•32-bit version number: the current supported versions are 1 and 2.</p>

<p>•(Version 1) 64-bit time: the extension data reflects all changes through the given time which is stored as the nanoseconds elapsed since midnight, January 1, 1970.</p>

<p>•(Version 2) A null terminated string: an opaque token defined by the file system monitor application. The extension data reflects all changes relative to that token.</p>

<p>•32-bit bitmap size: the size of the CE_FSMONITOR_VALID bitmap.</p>

<p>•An ewah bitmap, the n-th bit indicates whether the n-th index entry is not CE_FSMONITOR_VALID.</p> <h2>END OF INDEX ENTRY</h2> <pre>The End of Index Entry (EOIE) is used to locate the end of the variable
length index entries and the beginning of the extensions. Code can take
advantage of this to quickly locate the index extensions without having
to parse through all of the index entries.</pre>  <pre>Because it must be able to be loaded before the variable length cache
entries and other index extensions, this extension must be written last.
The signature for this extension is { 'E', 'O', 'I', 'E' }.</pre>  <pre>The extension consists of:</pre> 
<p>•32-bit offset to the end of the index entries</p>

<p>•Hash over the extension types and their sizes (but not their contents). E.g. if we have &quot;TREE&quot; extension that is N-bytes long, &quot;REUC&quot; extension that is M-bytes long, followed by &quot;EOIE&quot;, then the hash would be:</p> <pre>Hash(&quot;TREE&quot; + &lt;binary-representation-of-N&gt; +
        &quot;REUC&quot; + &lt;binary-representation-of-M&gt;)</pre> <h2>INDEX ENTRY OFFSET TABLE</h2> <pre>The Index Entry Offset Table (IEOT) is used to help address the CPU
cost of loading the index by enabling multi-threading the process of
converting cache entries from the on-disk format to the in-memory format.
The signature for this extension is { 'I', 'E', 'O', 'T' }.</pre>  <pre>The extension consists of:</pre> 
<p>•32-bit version (currently 1)</p>

<p>•A number of index offset entries each consisting of:</p>

<p>•32-bit offset from the beginning of the file to the first cache entry in this block of entries.</p>

<p>•32-bit count of cache entries in this block</p> <h2>SPARSE DIRECTORY ENTRIES</h2> <pre>When using sparse-checkout in cone mode, some entire directories within
the index can be summarized by pointing to a tree object instead of the
entire expanded list of paths within that tree. An index containing such
entries is a &quot;sparse index&quot;. Index format versions 4 and less were not
implemented with such entries in mind. Thus, for these versions, an
index containing sparse directory entries will include this extension
with signature { 's', 'd', 'i', 'r' }. Like the split-index extension,
tools should avoid interacting with a sparse index unless they understand
this extension.</pre> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

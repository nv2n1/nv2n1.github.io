---
title: "gotadmin(1)"
name: "gotadmin"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gotadmin/"
description: "gotadmin – Game of Trees repository administration"
---

<p><code>gotadmin</code> – Game of Trees repository administration</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gotadmin</code></td> <td>[<code>-hV</code>] <var>command</var> [<var>arg ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gotadmin</code> is the repository maintenance tool for the got(1) version control system.</p>
<p>got(1) stores the history of tracked files in a Git repository, as used by the Git version control system. <code>gotadmin</code> provides commands for inspecting and manipulating the on-disk state of Git repositories. The repository format is described in git-repository(5).</p>
<p><code>gotadmin</code> provides global and command-specific options. Global options must precede the command name, and are as follows:</p>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display usage information and exit immediately.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Display program version and exit immediately.</dd>
</dl>
<p>The commands for <code>gotadmin</code> are as follows:</p>
<dl> 
<dt><code>init</code> [<code>-A</code> <var>hashing-algorithm</var>] [<code>-b</code> <var>branch</var>] <var>repository-path</var></dt> 
<dd>Create a new empty repository at the specified <var>repository-path</var>. <p>After <code>gotadmin init</code>, the new repository must be populated before <code>got checkout</code> can be used. The <code>got import</code> command can be used to populate the new repository with data from a local directory. Alternatively, on a server running gotd(8), the new repository can be made available to got(1) or <a href="/docs/linux/man/1-git/">git</a>(1) clients by adding the repository to gotd.conf(5) and restarting gotd(8). Clients may then clone the new repository from the server, populate the cloned repository, and then populate the new repository on the server via <code>got send</code> or <code>git push</code>.</p> <p>The options for <code>gotadmin init</code> are as follows:</p> <dl> 
<dt><code>-A</code> <var>hashing-algorithm</var></dt> 
<dd>Configure the repository's <var>hashing-algorithm</var> used for the computation of Git object IDs. Possible values are <code>sha1</code> (the default) or <code>sha256</code>.</dd> 
<dt><code>-b</code> <var>branch</var></dt> 
<dd>Make the repository's HEAD reference point to the specified <var>branch</var> instead of the default branch “main”.</dd> </dl> <p>The <code>gotadmin init</code> command is equivalent to <code>got init</code>.</p> </dd> 
<dt><code>info</code> [<code>-r</code> <var>repository-path</var>]</dt> 
<dd>Display information about a repository. This includes some configuration settings from got.conf(5), the object ID hashing algorithm, and the number of objects stored in the repository, in packed or loose form, as well as the current on-disk size of these objects. <p>The options for <code>gotadmin info</code> are as follows:</p> <dl> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd> 
<dt><code>pack</code> [<code>-aDq</code>] [<code>-r</code> <var>repository-path</var>] [<code>-x</code> <var>reference</var>] [<var>reference ...</var>]</dt> 
<dd>Generate a new pack file and a corresponding pack file index. By default, add any loose objects which are reachable via any references to the generated pack file. <p>If one or more <var>reference</var> arguments is specified, only add objects which are reachable via the specified references. Each <var>reference</var> argument may either specify a specific reference or a reference namespace, in which case all references within this namespace will be used.</p> <p><code>gotadmin pack</code> always ignores references in the refs/got/ namespace, effectively treating such references as if they did not refer to any objects.</p> <p>The options for <code>gotadmin pack</code> are as follows:</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Add objects to the generated pack file even if they are already packed in a different pack file. Unless this option is specified, only loose objects will be added.</dd> 
<dt><code>-D</code></dt> 
<dd>Force the use of ref-delta representation for deltified objects. If this option is not specified, offset-deltas will be used to represent deltified objects.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress progress reporting output.</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> 
<dt><code>-x</code> <var>reference</var></dt> 
<dd>Exclude objects reachable via the specified <var>reference</var> from the pack file. The <var>reference</var> argument may either specify a specific reference or a reference namespace, in which case all references within this namespace will be excluded. The <code>-x</code> option may be specified multiple times to build a list of references to exclude. <p>Exclusion takes precedence over inclusion. If a reference appears in both the included and excluded lists, it will be excluded.</p> </dd> </dl> </dd> 
<dt><code>indexpack</code> <var>packfile-path</var></dt> 
<dd> <p><code>(alias: <code>ix</code>)</code></p> Create a pack index for the pack file at <var>packfile-path</var>. <p>A pack index is required for using the corresponding pack file with got(1). Usually, a pack index will be created by commands such as <code>gotadmin pack</code> or <code>got fetch</code> as part of regular operation. The <code>gotadmin indexpack</code> command may be used to recover from a corrupt or missing index. A given pack file will always yield the same bit-identical index.</p> <p>The provided <var>packfile-path</var> must be located within the objects/pack/ directory of the repository and should end in .pack. The filename of the corresponding pack index is equivalent, except that it ends in .idx.</p> </dd> 
<dt><code>listpack</code> [<code>-hs</code>] <var>packfile-path</var></dt> 
<dd> <p><code>(alias: <code>ls</code>)</code></p> List the contents of the pack file at <var>packfile-path</var>. <p>Each object contained in the pack file will be displayed on a single line. The information shown includes the object ID, object type, object offset, and object size.</p> <p>If a packed object is deltified against another object, the delta base will be shown as well. For offset deltas, the delta base is identified via an offset into the pack file. For reference deltas, the delta base is identified via an object ID.</p> <p>The provided <var>packfile-path</var> must be located within the objects/pack/ directory of the repository and should end in .pack. The corresponding pack index must exist and can be created with <code>gotadmin indexpack</code> if it is missing.</p> <p>The options for <code>gotadmin listpack</code> are as follows:</p> <dl> 
<dt><code>-h</code></dt> 
<dd>Show object sizes in human-readable form.</dd> 
<dt><code>-s</code></dt> 
<dd>Display statistics about the pack file after listing objects. This includes the total number of objects stored in the pack file and a break-down of the number of objects per object type.</dd> </dl> </dd> 
<dt><code>cleanup</code> [<code>-anpq</code>] [<code>-r</code> <var>repository-path</var>]</dt> 
<dd> <p><code>(alias: <code>cl</code>)</code></p> Repack the repository and then purge unreferenced loose objects and redundant pack files. Display the amount of disk space which has been freed as a result. <p>Unreferenced objects are present in the repository but cannot be reached via any reference in the entire refs/ namespace. Objects will usually become unreferenced as a result of deleting branches, tags, or other references with <code>got branch -d</code>, <code>got ref -d</code>, or <code>got fetch -X</code>.</p> <p>Loose objects are stored as individual files in subdirectories of the repository's objects/ directory.</p> <p>Packed objects are stored in pack files under objects/pack/.</p> <p>If redundant copies of packed objects exist in loose form, such redundant copies will be purged. If all the objects of a pack file are present in a bigger pack file, the redundant smaller pack file will be purged.</p> <p>References in the refs/got namespace may prevent objects from being purged. This includes references in the refs/got/worktree namespace created by <code>got checkout</code> and <code>got update</code>, as well as references in the refs/got/backup namespace created by <code>got rebase</code> and <code>got histedit</code>. <code>gotadmin cleanup</code> will only purge corresponding objects once such references have been deleted with <code>got rebase -X</code>, <code>got histedit -X</code>, or <code>got ref -d</code>.</p> <p>The “preciousObjects” Git extension is intended to prevent the removal of objects from a repository. <code>gotadmin cleanup</code> will refuse to operate on repositories where this extension is active.</p> <p>For compatibility with Git, if a file with the extension .keep exists and corresponds to a pack file with the extension .pack then this pack file will not be removed.</p> <p>Some Git repositories contain pack index files which lack a corresponding pack file, which is an inconsistent repository state. In such cases, <code>gotadmin cleanup -p -n</code> will display a list of affected pack index files. Whenever possible, the missing pack files should be restored. If restoring missing pack files is not possible, then affected pack index files can be removed with <code>gotadmin cleanup -p</code>.</p> <p>The options for <code>gotadmin cleanup</code> are as follows:</p> <dl> 
<dt><code>-a</code></dt> 
<dd>Delete all redundant loose and packed objects. By default, objects which are newer than an implementation-defined modification timestamp are kept on disk to prevent race conditions with other commands that add new objects to the repository while <code>gotadmin cleanup</code> is running.</dd> 
<dt><code>-n</code></dt> 
<dd>Display the usual progress output and summary information but do not actually remove any files from disk.</dd> 
<dt><code>-p</code></dt> 
<dd>Instead of purging unreferenced loose objects and redundant pack files, remove any pack index files which do not have a corresponding pack file.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress progress reporting and disk space summary output.</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd> 
<dt><code>dump</code> [<code>-q</code>] [<code>-r</code> <var>repository-path</var>] [<code>-x</code> <var>reference</var>] [<var>reference ...</var>]</dt> 
<dd>Dump the contents of the repository to standard output in Git bundle format. <p>If one or more <var>reference</var> arguments is specified, only add objects which are reachable via the specified references. Each <var>reference</var> argument may either specify a specific reference or a reference namespace, in which case all references within this namespace will be used.</p> <p>The options for <code>gotadmin</code> <code>dump</code> are as follows:</p> <dl> 
<dt><code>-q</code></dt> 
<dd>Suppress progress reporting output.</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> 
<dt><code>-x</code> <var>reference</var></dt> 
<dd>Exclude objects reachable via the specified <var>reference</var> from the bundle. The <var>reference</var> argument may either specify a specific reference or a reference namespace, in which case all references within this namespace will be excluded. The <code>-x</code> option may be specified multiple times to build a list of references to exclude. <p>Exclusion takes precedence over inclusion. If a reference appears in both the included and excluded lists, it will be excluded.</p> </dd> </dl> </dd> 
<dt><code>load</code> [<code>-nq</code>] [<code>-l</code> <var>bundle-path</var>] [<code>-r</code> <var>repository-path</var>] [<var>reference ...</var>]</dt> 
<dd>Read a Git bundle stream from standard input and load its data into a repository. <p>If one or more <var>reference</var> arguments are provided then only load the specified references from the bundle. Otherwise, all references will be loaded.</p> <p>The options for <code>gotadmin load</code> are as follows:</p> <dl> 
<dt><code>-l</code> <var>bundle-path</var></dt> 
<dd>List references available for loading from the bundle at the specified <var>bundle-path</var> and exit immediately. If the <code>-l</code> option is specified then no <var>reference</var> arguments are allowed. The <code>-l</code> option is incompatible with the <code>-n</code> option.</dd> 
<dt><code>-n</code></dt> 
<dd>Attempt to load the bundle but don't install new packfile or update any reference. Can be used to verify the integrity of the bundle.</dd> 
<dt><code>-q</code></dt> 
<dd>Suppress progress reporting output.</dd> 
<dt><code>-r</code> <var>repository-path</var></dt> 
<dd>Use the repository at the specified path. If not specified, assume the repository is located at or above the current working directory. If this directory is a got(1) work tree, use the repository path associated with this work tree.</dd> </dl> </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>gotadmin</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>got(1), tog(1), git-repository(5), got.conf(5)</p> <h2>AUTHORS</h2>
<p>Christian Weisgerber &lt;<a href="mailto:naddy@openbsd.org">naddy@openbsd.org</a>&gt; <br/> Josh Rickmar &lt;<a href="mailto:jrick@zettaport.com">jrick@zettaport.com</a>&gt; <br/> Klemens Nanni &lt;<a href="mailto:kn@openbsd.org">kn@openbsd.org</a>&gt; <br/> Omar Polo &lt;<a href="mailto:op@openbsd.org">op@openbsd.org</a>&gt; <br/> Ori Bernstein &lt;<a href="mailto:ori@openbsd.org">ori@openbsd.org</a>&gt; <br/> Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt; <br/> Tracey Emery &lt;<a href="mailto:tracey@traceyemery.net">tracey@traceyemery.net</a>&gt;</p> <h2>CAVEATS</h2>
<p><code>gotadmin</code> is a work-in-progress and some features remain to be implemented.</p>
<p>At present, the user has to fall back on <a href="/docs/linux/man/1-git/">git</a>(1) to perform some tasks. In particular:</p>
<ul> <li>Exporting data from repositories requires <a href="/docs/linux/man/1-git-fast-export/">git-fast-export</a>(1).</li> <li>Importing data into repositories requires <a href="/docs/linux/man/1-git-fast-import/">git-fast-import</a>(1).</li>
</ul> <h2>BUGS</h2>
<p>Disk space savings reported by <code>gotadmin cleanup</code> will be misleading if the repository contains object files that were hard-linked from another repository. Such hard-links will be created by certain <a href="/docs/linux/man/1-git/">git</a>(1) commands. By itself, got(1) will never create hard-linked object files.</p>

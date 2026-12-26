---

title: "quilt(1)"
name: "quilt"
section: "1"
letter: "q"
url: "/docs/linux/man/1-quilt/"
description: "quilt – manage a series of patches"
---

<p>quilt – manage a series of patches</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>quilt</code></td> <td>[<b>--quiltrc</b> <i>file</i>] [<b>--trace</b>] <i>command</i> [<i>options</i>]</td> </tr>
</table><table> <tr> <td><code>quilt</code></td> <td>[<i>command</i>] -h</td> </tr>
</table><table> <tr> <td><code>quilt --version</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><i>Quilt</i> is a tool to manage large sets of patches by keeping track of the changes each patch makes. Patches can be applied, unapplied, refreshed, and so forth. The key philosophical concept is that your primary working material is patches.</p>
<p>With <i>quilt</i>, all work occurs within a single directory tree. Commands can be invoked from anywhere within the source tree. Like <i>CVS</i>, <i>Subversion</i>, or <i>Git</i>, <i>quilt</i> takes commands of the form “quilt <i>command</i>”. A command can be truncated (abbreviated) as long as the specified part of the command is unambiguous. If <i>command</i> is ambiguously short, <i>quilt</i> lists all commands matching that prefix and exits. All commands print a brief contextual help message and exit if given the “-h” option.</p>
<p><i>Quilt</i> manages a stack of patches. Patches are applied incrementally on top of the base tree plus all preceding patches. They can be pushed onto the stack (“quilt push”), and popped off the stack (“quilt pop”). Commands are available for querying the contents of the stack (“quilt applied”, “quilt previous”, “quilt top”) and the patches that are not applied at a particular moment (“quilt next”, “quilt unapplied”). By default, most commands apply to the topmost patch on the stack.</p>
<p>Patch files are located in the <i>patches</i> subdirectory of the source tree (see <b>Example of working tree</b>, under <b>FILES</b>, below). The <i>QUILT_PATCHES</i> environment variable overrides this default location. When not found in the current directory, that subdirectory is searched recursively in the parent directories (this is similar to the way <i>Git</i> searches for its configuration files). The <i>patches</i> directory may contain subdirectories. It may also be a symbolic link instead of a directory.</p>
<p><i>Quilt</i> creates and maintains a file called <i>series</i>, which defines the order in which patches are applied. The <i>QUILT_SERIES</i> environment variable overrides this default name. You can query the contents of the series file at any time with “quilt series”. In this file, each patch file name is on a separate line. Patch files are identified by path names that are relative to the <i>patches</i> directory; patches may be in subdirectories below this directory. Lines in the series file that start with a hash character (#) are ignored. Patch options, such as the strip level or whether the patch is reversed, can be added after each patch file name. Options are introduced by a space, separated by spaces, and follow the syntax of the <a href="/docs/linux/man/1-patch/">patch</a>(1) options (e.g., “-p2”). Quilt records patch options automatically when a command supporting them is used. Without options, strip level 1 is assumed. You can also add a comment after each patch file name and options, introduced by a space followed by a hash character. When <i>quilt</i> adds, removes, or renames patches, it automatically updates the series file. Users of <i>quilt</i> can modify series files while some patches are applied, as long as the applied patches remain in their original order. Unless there are means by which a series file can be generated automatically, you should provide it along with any set of <i>quilt</i>-managed patches you distribute. Different series files can be used to assemble patches in different ways, corresponding (for example) to different development branches.</p>
<p>Before a patch is applied, copies of all files the patch modifies are saved to the <i>.pc/</i>patch-name directory, where <i>patch-name</i> is the name of the patch (for example, <i>fix-buffer-overflow.patch</i>). The patch is added to the list of currently applied patches (<i>.pc/applied-patches</i>). Later, when a patch is regenerated (“quilt refresh”), the backup copies in <i>.pc/</i>patch-name are compared with the current versions of the files in the source tree using GNU <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1).</p>
<p>A similar process occurs when starting a new patch (“quilt new”); the new patch file name is added to the series file. A file to be changed by the patch is backed up and opened for editing (“quilt edit”). After editing, inspect the impact of your changes (“quilt diff”); the changes stay local to your working tree until you call “quilt refresh” to write them to the patch file.</p>
<p>Documentation related to a patch can be put at the beginning of its patch file (“quilt header”). <i>Quilt</i> is careful to preserve all text that precedes the actual patch when doing a refresh. (This is limited to patches in unified format; see the GNU <i>Diffutils</i> manual.)</p>
<p>The series file is looked up in the <i>.pc</i> directory, in the root of the source tree, and in the patches directory. The first series file that is found is used. This may also be a symbolic link, or a file with multiple hard links. Usually, only one series file is used for a set of patches, making the patches subdirectory a convenient location.</p>
<p>The <i>.pc</i> directory cannot be relocated, but it can be a symbolic link. Its subdirectories must not be renamed or restructured. While patches are applied to the source tree, this directory is essential for many operations, including popping patches off the stack and refreshing them. Files in the <i>.pc</i> directory are automatically removed when they are no longer needed, so there is no need to clean up manually.</p> <h3>Quilt commands reference</h3>
<dl> 
<dt><b>add</b> [-P patch] {file} ... </dt> 
<dd> <p>Add one or more files to the topmost or named patch. Files must be added to the patch before being modified. Files that are modified by patches already applied on top of the specified patch cannot be added.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Patch to add files to.</p>   </dd> 
<dt><b>annotate</b> [-P patch] {file} </dt> 
<dd> <p>Print an annotated listing of the specified file showing which patches modify which lines. Only applied patches are included.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Stop checking for changes at the specified rather than the topmost patch.</p>   </dd> 
<dt><b>applied</b> [patch] </dt> 
<dd> <p>Print a list of applied patches, or all patches up to and including the specified patch in the file series.</p>   </dd> 
<dt><b>delete</b> [-r] [--backup] [patch|-n] </dt> 
<dd> <p>Remove the specified or topmost patch from the series file. If the patch is applied, quilt will attempt to remove it first. (Only the topmost patch can be removed right now.)</p>  </dd> 
<dt> -n</dt> 
<dd>Delete the next patch after topmost, rather than the specified or topmost patch.  </dd> 
<dt> -r</dt> 
<dd>Remove the deleted patch file from the patches directory as well.  </dd> 
<dt> --backup</dt> 
<dd> <p>Rename the patch file to patch~ rather than deleting it. Ignored if not used with `-r'.</p>   </dd> 
<dt><b>diff</b> [-p n|-p ab] [-u|-U num|-c|-C num] [--combine patch|-z] [-R] [-P patch] [--snapshot] [--diff=utility] [--no-timestamps] [--no-index] [--sort] [--color[=always|auto|never]] [file ...] </dt> 
<dd> <p>Produces a diff of the specified file(s) in the topmost or specified patch. If no files are specified, all files that are modified are included.</p>  </dd> 
<dt> -p n</dt> 
<dd>Create a -p n style patch (-p0 or -p1 are supported).  </dd> 
<dt> -p ab</dt> 
<dd>Create a -p1 style patch, but use a/file and b/file as the original and new filenames instead of the default dir.orig/file and dir/file names.  </dd> 
<dt> -u, -U num, -c, -C num</dt> 
<dd> <p>Create a unified diff (-u, -U) with num lines of context. Create a context diff (-c, -C) with num lines of context. The number of context lines defaults to 3.</p>  </dd> 
<dt> --no-timestamps</dt> 
<dd> <p>Do not include file timestamps in patch headers.</p>  </dd> 
<dt> --no-index</dt> 
<dd> <p>Do not output Index: lines.</p>  </dd> 
<dt> -z</dt> 
<dd>Write to standard output the changes that have been made relative to the topmost or specified patch.  </dd> 
<dt> -R</dt> 
<dd>Create a reverse diff.  </dd> 
<dt> -P patch</dt> 
<dd> <p>Create a diff for the specified patch. (Defaults to the topmost patch.)</p>  </dd> 
<dt> --combine patch</dt> 
<dd> <p>Create a combined diff for all patches between this patch and the patch specified with -P. A patch name of `-' is equivalent to specifying the first applied patch.</p>  </dd> 
<dt> --snapshot</dt> 
<dd> <p>Diff against snapshot (see `quilt snapshot -h').</p>  </dd> 
<dt> --diff=utility</dt> 
<dd> <p>Use the specified utility for generating the diff. The utility is invoked with the original and new file name as arguments.</p>  </dd> 
<dt> --color[=always|auto|never]</dt> 
<dd> <p>Use syntax coloring (auto activates it only if the output is a tty).</p>  </dd> 
<dt> --sort</dt> 
<dd>Sort files by their name instead of preserving the original order.   </dd> 
<dt><b>edit</b> file ... </dt> 
<dd> <p>Edit the specified file(s) in $EDITOR after adding it (them) to the topmost patch.</p>   </dd> 
<dt><b>files</b> [-v] [-a] [-l] [--combine patch] [patch] </dt> 
<dd> <p>Print the list of files that the topmost or specified patch changes.</p>  </dd> 
<dt> -a</dt> 
<dd>List all files in all applied patches.  </dd> 
<dt> -l</dt> 
<dd>Add patch name to output.  </dd> 
<dt> -v</dt> 
<dd>Verbose, more user friendly output.  </dd> 
<dt> --combine patch</dt> 
<dd> <p>Create a listing for all patches between this patch and the topmost or specified patch. A patch name of `-' is equivalent to specifying the first applied patch.</p>    </dd> 
<dt><b>fold</b> [-R] [-q] [-f] [-p strip-level] </dt> 
<dd> <p>Integrate the patch read from standard input into the topmost patch: After making sure that all files modified are part of the topmost patch, the patch is applied with the specified strip level (which defaults to 1).</p>  </dd> 
<dt> -R</dt> 
<dd>Apply patch in reverse.  </dd> 
<dt> -q</dt> 
<dd>Quiet operation.  </dd> 
<dt> -f</dt> 
<dd>Force apply, even if the patch has rejects. Unless in quiet mode, apply the patch interactively: the patch utility may ask questions.  </dd> 
<dt> -p strip-level</dt> 
<dd> <p>The number of pathname components to strip from file names when applying patchfile.</p>   </dd> 
<dt><b>fork</b> [new_name] </dt> 
<dd> <p>Fork the topmost patch. Forking a patch means creating a verbatim copy of it under a new name, and use that new name instead of the original one in the current series. This is useful when a patch has to be modified, but the original version of it should be preserved, e.g. because it is used in another series, or for the history. A typical sequence of commands would be: fork, edit, refresh.</p> <p>If new_name is missing, the name of the forked patch will be the current patch name, followed by `-2'. If the patch name already ends in a dash-and-number, the number is further incremented (e.g., patch.diff, patch-2.diff, patch-3.diff).</p>   </dd> 
<dt><b>graph</b> [--all] [--reduce] [--lines[=num]] [--edge-labels=files] [-T ps] [patch] </dt> 
<dd> <p>Generate a <a href="/docs/linux/man/1-dot/">dot</a>(1) directed graph showing the dependencies between applied patches. A patch depends on another patch if both touch the same file or, with the --lines option, if their modifications overlap. Unless otherwise specified, the graph includes all patches that the topmost patch depends on. When a patch name is specified, instead of the topmost patch, create a graph for the specified patch. The graph will include all other patches that this patch depends on, as well as all patches that depend on this patch.</p>  </dd> 
<dt> --all</dt> 
<dd>Generate a graph including all applied patches and their dependencies. (Unapplied patches are not included.)  </dd> 
<dt> --reduce</dt> 
<dd> <p>Eliminate transitive edges from the graph.</p>  </dd> 
<dt> --lines[=num]</dt> 
<dd> <p>Compute dependencies by looking at the lines the patches modify. Unless a different num is specified, two lines of context are included.</p>  </dd> 
<dt> --edge-labels=files</dt> 
<dd> <p>Label graph edges with the file names that the adjacent patches modify.</p>  </dd> 
<dt> -T ps</dt> 
<dd>Directly produce a PostScript output file.   </dd> 
<dt><b>grep</b> [-h|options] {pattern} </dt> 
<dd> <p>Grep through the source files, recursively, skipping patches and quilt meta-information. If no filename argument is given, the whole source tree is searched. Please see the <a href="/docs/linux/man/1-grep/">grep</a>(1) manual page for options.</p>  </dd> 
<dt> -h</dt> 
<dd>Print this help. The grep -h option can be passed after a double-dash (--). Search expressions that start with a dash can be passed after a second double-dash (-- --).   </dd> 
<dt><b>header</b> [-a|-r|-e] [--backup] [--dep3] [--strip-diffstat] [--strip-trailing-whitespace] [patch] </dt> 
<dd> <p>Print or change the header of the topmost or specified patch.</p>  </dd> 
<dt> -a, -r, -e</dt> 
<dd> <p>Append to (-a) or replace (-r) the existing patch header, or edit (-e) the header in $EDITOR. If none of these options is given, print the patch header.</p>  </dd> 
<dt> --strip-diffstat</dt> 
<dd> <p>Strip diffstat output from the header.</p>  </dd> 
<dt> --strip-trailing-whitespace</dt> 
<dd> <p>Strip trailing whitespace at the end of lines of the header.</p>  </dd> 
<dt> --backup</dt> 
<dd> <p>Create a backup copy of the old version of a patch as patch~.</p>  </dd> 
<dt> --dep3</dt> 
<dd> <p>When editing (-e), insert a template with DEP-3 headers. DEP-3 is http://dep.debian.net/deps/dep3/ Patch Tagging Guidelines.</p>   </dd> 
<dt><b>import</b> [-p num] [-R] [-P patch] [-f] [-d {o|a|n}] patchfile ... </dt> 
<dd> <p>Import external patches. The patches will be inserted following the current top patch, and must be pushed after import to apply them.</p>  </dd> 
<dt> -p num</dt> 
<dd> <p>Number of directory levels to strip when applying (default=1)</p>  </dd> 
<dt> -R</dt> 
<dd> <p>Apply patch in reverse.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Patch filename to use inside quilt. This option can only be used when importing a single patch.</p>  </dd> 
<dt> -f</dt> 
<dd>Overwrite/update existing patches.  </dd> 
<dt> -d {o|a|n}</dt> 
<dd> <p>When overwriting in existing patch, keep the old (o), all (a), or new (n) patch header. If both patches include headers, this option must be specified. This option is only effective when -f is used.</p>     </dd> 
<dt><b>mail</b> {--mbox file|--send} [-m text] [-M file] [--prefix prefix] [--sender ...] [--from ...] [--to ...] [--cc ...] [--bcc ...] [--subject ...] [--reply-to message] [--charset ...] [--signature file] [first_patch [last_patch]] </dt> 
<dd> <p>Create mail messages from a specified range of patches, or all patches in the series file, and either store them in a mailbox file, or send them immediately. The editor is opened with a template for the introduction. Please see /usr/share/doc/quilt/README.MAIL for details. When specifying a range of patches, a first patch name of `-' denotes the first, and a last patch name of `-' denotes the last patch in the series.</p>  </dd> 
<dt> -m text</dt> 
<dd> <p>Text to use as the text in the introduction. When this option is used, the editor will not be invoked, and the patches will be processed immediately.</p>  </dd> 
<dt> -M file</dt> 
<dd> <p>Like the -m option, but read the introduction from file.</p>  </dd> 
<dt> --prefix prefix</dt> 
<dd> <p>Use an alternate prefix in the bracketed part of the subjects generated. Defaults to `patch'.</p>  </dd> 
<dt> --mbox file</dt> 
<dd> <p>Store all messages in the specified file in mbox format. The mbox can later be sent using formail, for example.</p>  </dd> 
<dt> --send</dt> 
<dd> <p>Send the messages directly.</p>  </dd> 
<dt> --sender</dt> 
<dd> <p>The envelope sender address to use. The address must be of the form `user@domain.name'. No display name is allowed.</p>  </dd> 
<dt> --from, --subject</dt> 
<dd> <p>The values for the From and Subject headers to use. If no --from option is given, the value of the --sender option is used.</p>  </dd> 
<dt> --to, --cc, --bcc</dt> 
<dd> <p>Append a recipient to the To, Cc, or Bcc header.</p>  </dd> 
<dt> --charset</dt> 
<dd> <p>Specify a particular message encoding on systems which don't use UTF-8 or ISO-8859-15. This character encoding must match the one used in the patches.</p>  </dd> 
<dt> --signature file</dt> 
<dd> <p>Append the specified signature to messages (defaults to ~/.signature if found; use `-' for no signature).</p>  </dd> 
<dt> --reply-to message</dt> 
<dd> <p>Add the appropriate headers to reply to the specified message.</p>   </dd> 
<dt><b>new</b> [-p n] {patchname} </dt> 
<dd> <p>Create a new patch with the specified file name, and insert it after the topmost patch. The name can be prefixed with a sub-directory name, allowing for grouping related patches together.</p>  </dd> 
<dt> -p n</dt> 
<dd>Create a -p n style patch (-p0 or -p1 are supported). <p>Quilt can be used in sub-directories of a source tree. It determines the root of a source tree by searching for a directory above the current working directory. Create a directory in the intended root directory if quilt chooses a top-level directory that is too high up in the directory tree.</p>   </dd> 
<dt><b>next</b> [patch] </dt> 
<dd> <p>Print the name of the next patch after the specified or topmost patch in the series file.</p>   </dd> 
<dt><b>patches</b> [-v] [--color[=always|auto|never]] {file} [files...] </dt> 
<dd> <p>Print the list of patches that modify any of the specified files. (Uses a heuristic to determine which files are modified by unapplied patches. Note that this heuristic is much slower than scanning applied patches.)</p>  </dd> 
<dt> -v</dt> 
<dd>Verbose, more user friendly output.  </dd> 
<dt> --color[=always|auto|never]</dt> 
<dd> <p>Use syntax coloring (auto activates it only if the output is a tty).</p>   </dd> 
<dt><b>pop</b> [-afRqv] [--refresh] [num|patch] </dt> 
<dd> <p>Remove patch(es) from the stack of applied patches. Without options, the topmost patch is removed. When a number is specified, remove the specified number of patches. When a patch name is specified, remove patches until the specified patch end up on top of the stack. Patch names may include the patches/ prefix, which means that filename completion can be used.</p>  </dd> 
<dt> -a</dt> 
<dd>Remove all applied patches.  </dd> 
<dt> -f</dt> 
<dd>Force remove. The state before the patch(es) were applied will be restored from backup files.  </dd> 
<dt> -R</dt> 
<dd>Always verify if the patch removes cleanly; don't rely on timestamp checks.  </dd> 
<dt> -q</dt> 
<dd>Quiet operation.  </dd> 
<dt> -v</dt> 
<dd>Verbose operation.  </dd> 
<dt> --refresh</dt> 
<dd> <p>Automatically refresh every patch before it gets unapplied.</p>   </dd> 
<dt><b>previous</b> [patch] </dt> 
<dd> <p>Print the name of the previous patch before the specified or topmost patch in the series file.</p>   </dd> 
<dt><b>push</b> [-afqvm] [--fuzz=N] [--merge[=merge|diff3]] [--leave-rejects] [--color[=always|auto|never]] [--refresh] [num|patch] </dt> 
<dd> <p>Apply patch(es) from the series file. Without options, the next patch in the series file is applied. When a number is specified, apply the specified number of patches. When a patch name is specified, apply all patches up to and including the specified patch. Patch names may include the patches/ prefix, which means that filename completion can be used. The mtime of all touched files will be exactly the same to prevent time skews.</p>  </dd> 
<dt> -a</dt> 
<dd>Apply all patches in the series file.  </dd> 
<dt> -q</dt> 
<dd>Quiet operation.  </dd> 
<dt> -f</dt> 
<dd>Force apply, even if the patch has rejects.  </dd> 
<dt> -v</dt> 
<dd>Verbose operation.  </dd> 
<dt> --fuzz=N</dt> 
<dd> <p>Set the maximum fuzz factor (default: 2).</p>  </dd> 
<dt> -m, --merge[=merge|diff3]</dt> 
<dd> <p>Merge the patch file into the original files (see <a href="/docs/linux/man/1-patch/">patch</a>(1)).</p>  </dd> 
<dt> --leave-rejects</dt> 
<dd> <p>Leave around the reject files patch produced, even if the patch is not actually applied.</p>  </dd> 
<dt> --color[=always|auto|never]</dt> 
<dd> <p>Use syntax coloring (auto activates it only if the output is a tty).</p>  </dd> 
<dt> --refresh</dt> 
<dd> <p>Automatically refresh every patch after it was successfully applied.</p>   </dd> 
<dt><b>refresh</b> [-p n|-p ab] [-u|-U num|-c|-C num] [-z[new_name]] [-f] [--no-timestamps] [--no-index] [--diffstat] [--sort] [--backup] [--strip-trailing-whitespace] [patch] </dt> 
<dd> <p>Refreshes the specified patch, or the topmost patch by default. Documentation that comes before the actual patch in the patch file is retained.</p> <p>It is possible to refresh patches that are not on top. If any patches on top of the patch to refresh modify the same files, the script aborts by default. Patches can still be refreshed with -f. In that case this script will print a warning for each shadowed file, changes by more recent patches will be ignored, and only changes in files that have not been modified by any more recent patches will end up in the specified patch.</p>  </dd> 
<dt> -p n</dt> 
<dd>Create a -p n style patch (-p0 or -p1 supported).  </dd> 
<dt> -p ab</dt> 
<dd>Create a -p1 style patch, but use a/file and b/file as the original and new filenames instead of the default dir.orig/file and dir/file names.  </dd> 
<dt> -u, -U num, -c, -C num</dt> 
<dd> <p>Create a unified diff (-u, -U) with num lines of context. Create a context diff (-c, -C) with num lines of context. The number of context lines defaults to 3.</p>  </dd> 
<dt> -z[new_name]</dt> 
<dd> <p>Create a new patch containing the changes instead of refreshing the topmost patch. If no new name is specified, `-2' is added to the original patch name, etc. (See the fork command.)</p>  </dd> 
<dt> --no-timestamps</dt> 
<dd> <p>Do not include file timestamps in patch headers.</p>  </dd> 
<dt> --no-index</dt> 
<dd> <p>Do not output Index: lines.</p>  </dd> 
<dt> --diffstat</dt> 
<dd> <p>Add a diffstat section to the patch header, or replace the existing diffstat section.</p>  </dd> 
<dt> -f</dt> 
<dd>Enforce refreshing of a patch that is not on top.  </dd> 
<dt> --backup</dt> 
<dd> <p>Create a backup copy of the old version of a patch as patch~.</p>  </dd> 
<dt> --sort</dt> 
<dd>Sort files by their name instead of preserving the original order.  </dd> 
<dt> --strip-trailing-whitespace</dt> 
<dd> <p>Strip trailing whitespace at the end of lines.</p>   </dd> 
<dt><b>remove</b> [-P patch] {file} ... </dt> 
<dd> <p>Remove one or more files from the topmost or named patch. Files that are modified by patches on top of the specified patch cannot be removed.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Remove named files from the named patch.</p>   </dd> 
<dt><b>rename</b> [-P patch] new_name </dt> 
<dd> <p>Rename the topmost or named patch.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Patch to rename.</p>   </dd> 
<dt><b>revert</b> [-P patch] {file} ... </dt> 
<dd> <p>Revert uncommitted changes to the topmost or named patch for the specified file(s): after the revert, 'quilt diff -z' will show no differences for those files. Changes to files that are modified by patches on top of the specified patch cannot be reverted.</p>  </dd> 
<dt> -P patch</dt> 
<dd> <p>Revert changes in the named patch.</p>   </dd> 
<dt><b>series</b> [--color[=always|auto|never]] [-v] </dt> 
<dd> <p>Print the names of all patches in the series file.</p>  </dd> 
<dt> --color[=always|auto|never]</dt> 
<dd> <p>Use syntax coloring (auto activates it only if the output is a tty).</p>  </dd> 
<dt> -v</dt> 
<dd>Verbose, more user friendly output.   </dd> 
<dt><b>setup</b> [-d path-prefix] [-v] [--sourcedir dir] [--fuzz=N] [--spec-filter FILTER] [--slow|--fast] {specfile|seriesfile} </dt> 
<dd> <p>Initializes a source tree from an rpm spec file or a quilt series file.</p>  </dd> 
<dt> -d</dt> 
<dd>Optional path prefix for the resulting source tree.  </dd> 
<dt> --sourcedir</dt> 
<dd> <p>Directory that contains the package sources. Defaults to `.'.</p>  </dd> 
<dt> -v</dt> 
<dd>Verbose debug output.  </dd> 
<dt> --fuzz=N</dt> 
<dd> <p>Set the maximum fuzz factor (needs rpm 4.6 or later).</p>  </dd> 
<dt> --spec-filter FILTER</dt> 
<dd> <p>Before passing the spec file to rpmbuild for processing, apply a filter to it. FILTER must be an executable script which reads the original spec file from stdin and writes the filtered spec file to stdout. FILTER can be specified as a path to a custom script, or as a simple name, in which case it references one of the filter scripts shipped with quilt.</p>  </dd> 
<dt> --slow</dt> 
<dd>Use the original, slow method to process the spec file. In this mode, rpmbuild generates a working tree in a temporary directory while all its actions are recorded, and then everything is replayed from scratch in the target directory.  </dd> 
<dt> --fast</dt> 
<dd>Use the new, faster method to process the spec file. In this mode, rpmbuild is told to generate a working tree directly in the target directory. This is the default (since quilt version 0.67). <p>The setup command is only guaranteed to work properly on spec files where applying all the patches is the last thing done in the %prep section. This is a design limitation due to the fact that quilt can only operate on patches. If other commands in the %prep section modify the patched files, they must come first, otherwise you won't be able to push the patch series.</p> <p>For example, a %prep section where you first unpack a tarball, then apply patches, and lastly perform a tree-wide string substitution, is not OK. For &quot;quilt setup&quot; to work, it would have to be changed to unpacking the tarball, then performing the tree-wide string substitution, and lastly applying the patches.</p>     </dd> 
<dt><b>snapshot</b> [-d] </dt> 
<dd> <p>Take a snapshot of the current working state. After taking the snapshot, the tree can be modified in the usual ways, including pushing and popping patches. A diff against the tree at the moment of the snapshot can be generated with `quilt diff --snapshot'.</p>  </dd> 
<dt> -d</dt> 
<dd>Only remove current snapshot.   </dd> 
<dt><b>top</b> </dt> 
<dd> <p>Print the name of the topmost patch on the current stack of applied patches.</p>   </dd> 
<dt><b>unapplied</b> [patch] </dt> 
<dd> <p>Print a list of patches that are not applied, or all patches that follow the specified patch in the series file.</p>   </dd> 
<dt><b>upgrade</b> </dt> 
<dd> <p>Upgrade the meta-data in a working tree from an old version of quilt to the current version. This command is only needed when the quilt meta-data format has changed, and the working tree still contains old-format meta-data. In that case, quilt will request to run `quilt upgrade'.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<p>These options are common to all <i>quilt</i> commands.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a usage message (for the given <i>command</i>, if one is specified, otherwise for <i>quilt</i> itself) and exit.</dd> 
<dt><b>--quiltrc </b><i>file</i></dt> 
<dd>Use <i>file</i> as the configuration file instead of <i>~/.quiltrc</i> (or <i>/etc/quilt.quiltrc</i> if <i>~/.quiltrc</i> does not exist). The special value “-” causes <i>quilt</i> not to read any configuration file.</dd> 
<dt><b>--trace</b></dt> 
<dd>Run the command in the shell's trace mode (-x) for debugging of internal operations.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if the requested operation completed successfully, or 1 in case of error.</p>
<p>An exit status of 2 indicates that <i>quilt</i> did not do anything to complete the command. This happens in particular when asking <i>quilt</i> to push when the whole stack is already pushed, or to pop when the whole stack is already popped. This behavior is intended to ease scripting with <i>quilt</i>.</p> <h2>ENVIRONMENT</h2>
<p><i>Quilt</i> recognizes the following variables:</p>
<dl> 
<dt><i>EDITOR</i></dt> 
<dd>Specify the program to run to edit files; for instance, with “quilt edit” or “quilt header -e”.</dd> 
<dt><i>LESS</i></dt> 
<dd>Specify the arguments used to invoke the <b><a href="/docs/linux/man/1-less/">less</a></b>(1) pager. Defaults to “-FRSX”.</dd>
</dl> <h2>FILES</h2> <h3>Example of working tree</h3>
<pre>project-1.2.3/
├── patches/
│    ├── series         (list of patches to apply)
│    ├── patch1.diff    (one particular patch)
│    ├── patch2.diff
│    └── ...
├── .pc/
│    ├── .quilt_patches (content of QUILT_PATCHES)
│    ├── .quilt_series  (content of QUILT_SERIES)
│    ├── patch1.diff/   (copy of patched files)
│    │    └── ...
│    ├── patch2.diff/
│    │    └── ...
│    └── ...
└── ...
</pre>
<p>The <i>patches</i> directory is precious as it contains all your patches as well as the order in which they should be applied.</p>
<p>The <i>.pc</i> directory contains metadata about the current state of your patch series. Changing its content is not advised. This directory can usually be regenerated from the initial files and the content of the <i>patches</i> directory (provided that all patches were regenerated before the removal).</p> <h3>Configuration file</h3>
<p>Upon startup, <i>quilt</i> evaluates the file specified with the “--quiltrc” option; if that option is not given, the file <i>.quiltrc</i> in the user's home directory is used, and if that does not exist, <i>/etc/quilt.quiltrc</i> is read. This file is a <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) script. <i>EDITOR</i> and <i>LESS</i> can be overridden here if desired; see <b>ENVIRONMENT</b>, above.</p>
<p>Define a variable of the form <i>QUILT_</i>COMMAND<i>_ARGS</i> to specify default options to be passed to any <i>quilt</i> command (in uppercase). For example,</p> <pre>QUILT_DIFF_ARGS=&quot;--color=auto&quot;</pre> <p>causes the output of “quilt diff” to be syntax-colored when writing to a terminal.</p><dl> 
<dt><i>QUILT_DIFF_OPTS</i></dt> 
<dd>Additional options that <i>quilt</i> shall pass to GNU <i>diff</i> when generating patches. A useful setting for C source code is “-p”, which causes GNU <i>diff</i> to show in the resulting patch which function a change is in.</dd> 
<dt><i>QUILT_PATCH_OPTS</i></dt> 
<dd>Additional options that <i>quilt</i> shall pass to GNU <i>patch</i> when applying patches. For example, recent versions of GNU <i>patch</i> support the “--reject-format=unified” option for generating reject files in “unified diff” style (older <i>patch</i> versions used “--unified-reject-files” for that).</dd>
<dd>You may also want to add the “-E” option if you have issues with <i>quilt</i> not deleting empty files when you think it should. The documentation of GNU <i>patch</i> says that “normally this option is unnecessary”, but when <i>patch</i> is in POSIX mode or if the patch format doesn't distinguish empty files from deleted files, <i>patch</i> deletes empty files only if the “-E” option is given. Beware that when passing “-E” to <i>patch</i>, <i>quilt</i> will no longer be able to deal with empty files, which is why using “-E” is no longer the default.</dd></dl>
<dl> 
<dt><i>QUILT_DIFFSTAT_OPTS</i></dt> 
<dd>indicates additional options that <i>quilt</i> shall pass to <b><a href="/docs/linux/man/1-diffstat/">diffstat</a></b>(1) when generating patch statistics. For example, “-f0” can be used for an alternative output format. Recent versions of <i>diffstat</i> also support alternative rounding methods (“-r1”, “-r2”).</dd> 
<dt><i>QUILT_PC</i></dt> 
<dd>The location of backup files and any other data relating to the current state of the working directory from <i>quilt</i>'s perspective. Defaults to “.pc”.</dd> 
<dt><i>QUILT_PATCHES</i></dt> 
<dd>The location of patch files, defaulting to <i>patches</i>.</dd> 
<dt><i>QUILT_SERIES</i></dt> 
<dd>The name of the series file, defaulting to <i>series</i>. Unless an absolute path is used, the search algorithm described above applies.</dd> 
<dt><i>QUILT_PATCHES_PREFIX</i></dt> 
<dd>Boolean flag; if set to anything, <i>quilt</i> will prefix any patch name it prints with its directory (<i>QUILT_PATCHES</i>).</dd> 
<dt><i>QUILT_NO_DIFF_INDEX</i></dt> 
<dd>Boolean flag; if set to anything, no “Index:” line is prepended to patches generated by <i>quilt</i>. This is shorthand for adding “--no-index” to both <i>QUILT_DIFF_ARGS</i> and <i>QUILT_REFRESH_ARGS</i>.</dd> 
<dt><i>QUILT_NO_DIFF_TIMESTAMPS</i></dt> 
<dd>Boolean flag; if set to anything, no timestamps are included in headers when generating patches. This is shorthand for adding “--no-timestamps” to both <i>QUILT_DIFF_ARGS</i> and <i>QUILT_REFRESH_ARGS</i>.</dd> 
<dt><i>QUILT_PAGER</i></dt> 
<dd>The pager <i>quilt</i> shall use for commands which produce paginated output. If unset, the value of <i>GIT_PAGER</i> or, failing that, <i>PAGER</i> is used. If none of these variables is set, “less -R” is used. An empty value indicates that no pager should be used.</dd> 
<dt><i>QUILT_COLORS</i></dt> 
<dd>A sequence of definitions that directs <i>quilt</i> which ANSI escape sequences to associate with an output context, overriding the defaults. The most common use is to set colors (thus the name of this variable), but other attributes exist, such as bold or reverse.</dd>
<dd>To override one or more settings, set <i>QUILT_COLORS</i> to a colon-separated list of elements, each of the form “<i>format-name</i><b>=</b><i>digit-sequence</i>[<b>;</b>...]”.</dd> 
 
<dd>Each <i>digit-sequence</i> should be a SGR (Select Graphic Rendition) value supported by your terminal. The standardized SGR values were specified by ANSI and incorporated into ISO-6429 and ECMA-48 (§8.3.117). The colors have standard names but their values were not defined within a color space; their precise appearance will vary and may be customizable in your terminal (emulator).</dd> 
 
<dd>Recognized <i>format-name</i>s, along with the <i>quilt</i> commands that use them, their use contexts, and default values, follow. <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><i>format-name</i></td> <td>command</td> <td>context</td> <td>default</td> </tr> <tr> <td><b>diff_add</b></td> <td>diff</td> <td>added lines</td> <td>36 (cyan)</td> </tr> <tr> <td><b>diff_cctx</b></td> <td>diff</td> <td>asterisk sequences</td> <td>33 (yellow)</td> </tr> <tr> <td><b>diff_ctx</b></td> <td>diff</td> <td>text after hunk</td> <td>35 (magenta)</td> </tr> <tr> <td><b>diff_hdr</b></td> <td>diff</td> <td>index line</td> <td>32 (green)</td> </tr> <tr> <td><b>diff_hunk</b></td> <td>diff</td> <td>hunk header</td> <td>33 (yellow)</td> </tr> <tr> <td><b>diff_mod</b></td> <td>diff</td> <td>modified lines</td> <td>35 (magenta)</td> </tr> <tr> <td><b>diff_rem</b></td> <td>diff</td> <td>removed lines</td> <td>35 (magenta)</td> </tr> <tr> <td><b>patch_fail</b></td> <td>push</td> <td>failure message</td> <td>31 (red)</td> </tr> <tr> <td><b>patch_fuzz</b></td> <td>push</td> <td>fuzz information</td> <td>35 (magenta)</td> </tr> <tr> <td><b>patch_offs</b></td> <td>push</td> <td>offset information</td> <td>33 (yellow)</td> </tr> <tr> <td><b>series_app</b></td> <td>series</td> <td>applied patch names</td> <td>32 (green)</td> </tr> <tr> <td><b>series_top</b></td> <td>series</td> <td>top patch name</td> <td>33 (yellow)</td> </tr> <tr> <td><b>series_una</b></td> <td>series</td> <td>unapplied patch names</td> <td>0 (none)</td> </tr> </table> </dd> 
 
<dd>All <i>format-name</i>s used by the series command are also used by the patches command.</dd> 
 
<dd>The special <i>format-name</i> “clear” is used to turn off special graphic renditions and return to the terminal defaults. Changing its definition should not be necessary for any terminal that claims to support ANSI escape sequences. If your terminal is corrupted despite your best efforts, try the command “tput sgr0” to restore the default graphic rendition.</dd> 
 
<dd>As an example, one can put the following in <i>~/.quiltrc</i> (or <i>/etc/quilt.quiltrc</i>):</dd></dl> <pre>QUILT_DIFF_ARGS=&quot;--color&quot;
# Render diff file headers in bold blue over yellow.
# Render diff hunk headers in &quot;negative image&quot; yellow.
# Render failed patches with a red background.
QUILT_COLORS=&quot;diff_hdr=1;34;43:diff_hunk=7;33:patch_fail=41&quot;
</pre> <h2>AUTHORS</h2>
<p><i>Quilt</i> started as a series of scripts written by Andrew Morton (<i>patch-scripts</i>). Based on Andrew's ideas, Andreas Grünbacher completely rewrote the scripts, with the help of several other contributors (see the file <i>AUTHORS</i> in the distribution).</p>
<p>This man page was written by Martin Quinson, based on information found in the PDF documentation, and in the help message of each command.</p> <h2>EXAMPLES</h2>
<p>Please refer to the PDF documentation for a full example of use (under <b>SEE ALSO</b> below).</p> <h2>SEE ALSO</h2>
<p><i>How to Survive with Many Patches, or: Introduction to Quilt</i> is installed at <i>/usr/share/doc/quilt/quilt.pdf</i>. Note that some distributors compress this file. <b>zxpdf</b>(1) can be used to display compressed PDF files.</p>
<p>The GNU <i>Diffutils</i> manual, <a href="https://www.gnu.org/software/diffutils/manual/"><i>Comparing and Merging Files</i></a>, documents <i>diff</i> and <i>patch</i> in detail.</p>
<p><a href="https://www.ecma-international.org/publications/standards/Ecma-048.htm"><i>Control Functions for Coded Character Sets</i> (ECMA-48)</a> specifies the ANSI escape sequences used by <i>QUILT_COLORS</i>; section 8.3.117 will be of the most interest. See <b><a href="/docs/linux/man/4-console_codes/">console_codes</a></b>(4) for a more convenient, if less canonical, resource.</p>
<p><b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b><a href="/docs/linux/man/1-diffstat/">diffstat</a></b>(1), <b><a href="/docs/linux/man/1-guards/">guards</a></b>(1), <b><a href="/docs/linux/man/1-patch/">patch</a></b>(1)</p>

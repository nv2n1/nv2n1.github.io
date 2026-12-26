---

title: "git-merge-tree(1)"
name: "git-merge-tree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-merge-tree/"
description: "git-merge-tree – Perform merge without touching index or working tree"
---

<p>git-merge-tree – Perform merge without touching index or working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git merge-tree [--write-tree] [&lt;options&gt;] &lt;branch1&gt; &lt;branch2&gt;
git merge-tree [--trivial-merge] &lt;base-tree&gt; &lt;branch1&gt; &lt;branch2&gt; (deprecated)</code></pre><h2>DESCRIPTION</h2>
<p>This command has a modern <b>--write-tree</b> mode and a deprecated <b>--trivial-merge</b> mode. With the exception of the DEPRECATED DESCRIPTION section at the end, the rest of this documentation describes the modern <b>--write-tree</b> mode.</p>
<p>Performs a merge, but does not make any new commits and does not read from or write to either the working tree or index.</p>
<p>The performed merge will use the same features as the &quot;real&quot; <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1), including:</p>

<p>•three way content merges of individual files</p>

<p>•rename detection</p>

<p>•proper directory/file conflict handling</p>

<p>•recursive ancestor consolidation (i.e. when there is more than one merge base, creating a virtual merge base by merging the merge bases)</p>

<p>•etc.</p>
<p>After the merge completes, a new toplevel tree object is created. See <b>OUTPUT</b> below for details.</p> <h2>OPTIONS</h2>
<p>--stdin</p>
<p>Read the commits to merge from the standard input rather than the command-line. See INPUT FORMAT below for more information. Implies <b>-z</b>.</p>
<p>-z</p>
<p>Do not quote filenames in the &lt;Conflicted file info&gt; section, and end each filename with a NUL character rather than newline. Also begin the messages section with a NUL character instead of a newline. See OUTPUT below for more information.</p>
<p>--name-only</p>
<p>In the Conflicted file info section, instead of writing a list of (mode, oid, stage, path) tuples to output for conflicted files, just provide a list of filenames with conflicts (and do not list filenames multiple times if they have multiple conflicting stages).</p>
<p>--messages, --no-messages</p>
<p>Write any informational messages such as &quot;Auto-merging &lt;path&gt;&quot; or CONFLICT notices to the end of stdout. If unspecified, the default is to include these messages if there are merge conflicts, and to omit them otherwise.</p>
<p>--quiet</p>
<p>Disable all output from the program. Useful when you are only interested in the exit status. Allows merge-tree to exit early when it finds a conflict, and allows it to avoid writing most objects created by merges.</p>
<p>--allow-unrelated-histories</p>
<p>merge-tree will by default error out if the two branches specified share no common history. This flag can be given to override that check and make the merge proceed anyway.</p>
<p>--merge-base=&lt;tree-ish&gt;</p>
<p>Instead of finding the merge-bases for &lt;branch1&gt; and &lt;branch2&gt;, specify a merge-base for the merge. This option is incompatible with <b>--stdin</b>.</p><p>Specifying multiple bases is currently not supported, which means that when merging two branches with more than one merge-base, using this option may cause merge results to differ from what <b>git</b> <b>merge</b> would compute. This can include potentially losing some changes made on one side of the history in the resulting merge.</p>
<p>With this option, since the merge-base is provided directly, &lt;branch1&gt; and &lt;branch2&gt; do not need to specify commits; trees are enough.</p> <p>-X&lt;option&gt;, --strategy-option=&lt;option&gt;</p>
<p>Pass the merge strategy-specific option through to the merge strategy. See <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1) for details.</p> <h2>OUTPUT</h2>
<p>For a successful merge, the output from git-merge-tree is simply one line:</p>
 <pre>&lt;OID of toplevel tree&gt;</pre> <p>Whereas for a conflicted merge, the output is by default of the form:</p>
 <pre>&lt;OID of toplevel tree&gt;
&lt;Conflicted file info&gt;
&lt;Informational messages&gt;</pre> <p>These are discussed individually below.</p>
<p>However, there is an exception. If <b>--stdin</b> is passed, then there is an extra section at the beginning, a NUL character at the end, and then all the sections repeat for each line of input. Thus, if the first merge is conflicted and the second is clean, the output would be of the form:</p>
 <pre>&lt;Merge status&gt;
&lt;OID of toplevel tree&gt;
&lt;Conflicted file info&gt;
&lt;Informational messages&gt;
NUL
&lt;Merge status&gt;
&lt;OID of toplevel tree&gt;
NUL</pre> <h3>Merge status</h3>
<p>This is an integer status followed by a NUL character. The integer status is:</p>
 <pre>0: merge had conflicts
1: merge was clean</pre> <h3>OID of toplevel tree</h3>
<p>This is a tree object that represents what would be checked out in the working tree at the end of <b>git</b> <b>merge</b>. If there were conflicts, then files within this tree may have embedded conflict markers. This section is always followed by a newline (or NUL if <b>-z</b> is passed).</p> <h3>Conflicted file info</h3>
<p>This is a sequence of lines with the format</p>
 <pre>&lt;mode&gt; &lt;object&gt; &lt;stage&gt; &lt;filename&gt;</pre> <p>The filename will be quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). However, if the <b>--name-only</b> option is passed, the mode, object, and stage will be omitted. If <b>-z</b> is passed, the &quot;lines&quot; are terminated by a NUL character instead of a newline character.</p> <h3>Informational messages</h3>
<p>This section provides informational messages, typically about conflicts. The format of the section varies significantly depending on whether <b>-z</b> is passed.</p>
<p>If <b>-z</b> is passed:</p>
<p>The output format is zero or more conflict informational records, each of the form:</p>
 <pre>&lt;list-of-paths&gt;&lt;conflict-type&gt;NUL&lt;conflict-message&gt;NUL</pre> <p>where &lt;list-of-paths&gt; is of the form</p>
 <pre>&lt;number-of-paths&gt;NUL&lt;path1&gt;NUL&lt;path2&gt;NUL...&lt;pathN&gt;NUL</pre> <p>and includes paths (or branch names) affected by the conflict or informational message in &lt;conflict-message&gt;. Also, &lt;conflict-type&gt; is a stable string explaining the type of conflict, such as</p>

<p>•&quot;Auto-merging&quot;</p>

<p>•&quot;CONFLICT (rename/delete)&quot;</p>

<p>•&quot;CONFLICT (submodule lacks merge base)&quot;</p>

<p>•&quot;CONFLICT (binary)&quot;</p>
<p>and &lt;conflict-message&gt; is a more detailed message about the conflict which often (but not always) embeds the &lt;stable-short-type-description&gt; within it. These strings may change in future Git versions. Some examples:</p>

<p>•&quot;Auto-merging &lt;file&gt;&quot;</p>

<p>•&quot;CONFLICT (rename/delete): &lt;oldfile&gt; renamed...but deleted in...&quot;</p>

<p>•&quot;Failed to merge submodule &lt;submodule&gt; (no merge base)&quot;</p>

<p>•&quot;Warning: cannot merge binary files: &lt;filename&gt;&quot;</p>
<p>If <b>-z</b> is NOT passed:</p>
<p>This section starts with a blank line to separate it from the previous sections, and then only contains the &lt;conflict-message&gt; information from the previous section (separated by newlines). These are non-stable strings that should not be parsed by scripts, and are just meant for human consumption. Also, note that while &lt;conflict-message&gt; strings usually do not contain embedded newlines, they sometimes do. (However, the free-form messages will never have an embedded NUL character). So, the entire block of information is meant for human readers as an agglomeration of all conflict messages.</p> <h2>EXIT STATUS</h2>
<p>For a successful, non-conflicted merge, the exit status is 0. When the merge has conflicts, the exit status is 1. If the merge is not able to complete (or start) due to some kind of error, the exit status is something other than 0 or 1 (and the output is unspecified). When --stdin is passed, the return status is 0 for both successful and conflicted merges, and something other than 0 or 1 if it cannot complete all the requested merges.</p> <h2>USAGE NOTES</h2>
<p>This command is intended as low-level plumbing, similar to <b><a href="/docs/linux/man/1-git-hash-object/">git-hash-object</a></b>(1), <b><a href="/docs/linux/man/1-git-mktree/">git-mktree</a></b>(1), <b><a href="/docs/linux/man/1-git-commit-tree/">git-commit-tree</a></b>(1), <b><a href="/docs/linux/man/1-git-write-tree/">git-write-tree</a></b>(1), <b><a href="/docs/linux/man/1-git-update-ref/">git-update-ref</a></b>(1), and <b><a href="/docs/linux/man/1-git-mktag/">git-mktag</a></b>(1). Thus, it can be used as a part of a series of steps such as:</p>
 <pre>vi message.txt
BRANCH1=refs/heads/test
BRANCH2=main
NEWTREE=$(git merge-tree --write-tree $BRANCH1 $BRANCH2) || {
    echo &quot;There were conflicts...&quot; 1&gt;&amp;2
    exit 1
}
NEWCOMMIT=$(git commit-tree $NEWTREE -F message.txt \
    -p $BRANCH1 -p $BRANCH2)
git update-ref $BRANCH1 $NEWCOMMIT</pre> <p>Note that when the exit status is non-zero, <b>NEWTREE</b> in this sequence will contain a lot more output than just a tree.</p>
<p>For conflicts, the output includes the same information that you’d get with <b><a href="/docs/linux/man/1-git-merge/">git-merge</a></b>(1):</p>

<p>•what would be written to the working tree (the OID of toplevel tree)</p>

<p>•the higher order stages that would be written to the index (the Conflicted file info)</p>

<p>•any messages that would have been printed to stdout (the Informational messages)</p> <h2>INPUT FORMAT</h2>
<p><i>git merge-tree --stdin</i> input format is fully text based. Each line has this format:</p>
 <pre>[&lt;base-commit&gt; -- ]&lt;branch1&gt; &lt;branch2&gt;</pre> <p>If one line is separated by <b>--</b>, the string before the separator is used for specifying a merge-base for the merge and the string after the separator describes the branches to be merged.</p> <h2>MISTAKES TO AVOID</h2>
<p>Do NOT look through the resulting toplevel tree to try to find which files conflict; parse the Conflicted file info section instead. Not only would parsing an entire tree be horrendously slow in large repositories, there are numerous types of conflicts not representable by conflict markers (modify/delete, mode conflict, binary file changed on both sides, file/directory conflicts, various rename conflict permutations, etc.)</p>
<p>Do NOT interpret an empty Conflicted file info list as a clean merge; check the exit status. A merge can have conflicts without having individual files conflict (there are a few types of directory rename conflicts that fall into this category, and others might also be added in the future).</p>
<p>Do NOT attempt to guess or make the user guess the conflict types from the Conflicted file info list. The information there is insufficient to do so. For example: Rename/rename(1to2) conflicts (both sides renamed the same file differently) will result in three different files having higher order stages (but each only has one higher order stage), with no way (short of the Informational messages section) to determine which three files are related. File/directory conflicts also result in a file with exactly one higher order stage. Possibly-involved-in-directory-rename conflicts (when &quot;merge.directoryRenames&quot; is unset or set to &quot;conflicts&quot;) also result in a file with exactly one higher order stage. In all cases, the Informational messages section has the necessary info, though it is not designed to be machine parseable.</p>
<p>Do NOT assume that each path from Conflicted file info, and the logical conflicts in the Informational messages have a one-to-one mapping, nor that there is a one-to-many mapping, nor a many-to-one mapping. Many-to-many mappings exist, meaning that each path can have many logical conflict types in a single merge, and each logical conflict type can affect many paths.</p>
<p>Do NOT assume all filenames listed in the Informational messages section had conflicts. Messages can be included for files that have no conflicts, such as &quot;Auto-merging &lt;file&gt;&quot;.</p>
<p>AVOID taking the OIDS from the Conflicted file info and re-merging them to present the conflicts to the user. This will lose information. Instead, look up the version of the file found within the OID of toplevel tree and show that instead. In particular, the latter will have conflict markers annotated with the original branch/commit being merged and, if renames were involved, the original filename. While you could include the original branch/commit in the conflict marker annotations when re-merging, the original filename is not available from the Conflicted file info and thus you would be losing information that might help the user resolve the conflict.</p> <h2>DEPRECATED DESCRIPTION</h2>
<p>Per the DESCRIPTION and unlike the rest of this documentation, this section describes the deprecated <b>--trivial-merge</b> mode.</p>
<p>Other than the optional <b>--trivial-merge</b>, this mode accepts no options.</p>
<p>This mode reads three tree-ish, and outputs trivial merge results and conflicting stages to the standard output in a semi-diff format. Since this was designed for higher level scripts to consume and merge the results back into the index, it omits entries that match &lt;branch1&gt;. The result of this second form is similar to what three-way <i>git read-tree -m</i> does, but instead of storing the results in the index, the command outputs the entries to the standard output.</p>
<p>This form not only has limited applicability (a trivial merge cannot handle content merges of individual files, rename detection, proper directory/file conflict handling, etc.), the output format is also difficult to work with, and it will generally be less performant than the first form even on successful merges (especially if working in large repositories).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

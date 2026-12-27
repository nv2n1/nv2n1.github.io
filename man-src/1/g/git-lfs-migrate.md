---
title: "git-lfs-migrate(1)"
name: "git-lfs-migrate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-migrate/"
description: "git-lfs-migrate – Migrate history to or from Git LFS"
---

<p>git-lfs-migrate – Migrate history to or from Git LFS</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs migrate &lt;mode&gt; [options] [--] [branch ...]</code></pre><h2>DESCRIPTION</h2>
<p>Convert files in a Git repository to or from Git LFS pointers, or summarize Git file sizes by file type. The import mode converts Git files (i.e., blobs) to Git LFS, while the export mode does the reverse, and the info mode provides an informational summary which may be useful in deciding which files to import or export.</p>
<p>In all modes, by default git lfs migrate operates only on the currently checked-out branch, and only on files (of any size and type) added in commits which do not exist on any remote. Multiple options are available to override these defaults.</p>
<p>When converting files to or from Git LFS, the git lfs migrate command will only make changes to your local repository and working copy, never any remotes. This is intentional as the import and export modes are generally &quot;destructive&quot; in the sense that they rewrite your Git history, changing commits and generating new commit SHAs. (The exception is the &quot;no-rewrite&quot; import sub-mode; see IMPORT WITHOUT REWRITING HISTORY for details.)</p>
<p>You should therefore always first commit or stash any uncommitted work before using the import or export modes, and then validate the result of the migration before pushing the changes to your remotes, for instance by running the info mode and by examining your rewritten commit history.</p>
<p>Once you are satisfied with the changes, you will need to force-push the new Git history of any rewritten branches to all your remotes. This is a step which should be taken with care, since you will be altering the Git history on your remotes.</p>
<p>To examine or modify files in branches other than the currently checked-out one, branch refs may be specified directly, or provided in one or more --include-ref options. They may also be excluded by prefixing them with ^ or providing them in --exclude-ref options. Use the --everything option to specify that all refs should be examined, including all remote refs. See INCLUDE AND EXCLUDE REFERENCES for details.</p>
<p>For the info and import modes, all file types are considered by default; while useful in the info mode, this is often not desirable when importing, so either filename patterns (pathspecs) or the --fixup option should normally be specified in that case. (At least one include pathspec is required for the export mode.) Pathspecs may be defined using the --include and --exclude options (-I and -X for short), as described in INCLUDE AND EXCLUDE.</p>
<p>As typical Git LFS usage depends on tracking specific file types using filename patterns defined in .gitattributes files, the git lfs migrate command will examine, create, and modify .gitattributes files as necessary. The .gitattributes files will always be assigned the default read/write permissions mode (i.e., without execute permissions). Any symbolic links with that name will cause the migration to halt prematurely.</p>
<p>The import mode (see IMPORT) will convert Git objects of the file types specified (e.g., with --include) to Git LFS pointers, and will add entries for those file types to .gitattributes files, creating those files if they do not exist. The result should be as if git lfs track commands had been run at the points in your Git history corresponding to where each type of converted file first appears. The exception is if the --fixup option is given, in which case the import mode will only examine any existing .gitattributes files and then convert Git objects which should be tracked by Git LFS but are not yet.</p>
<p>The export mode (see EXPORT) works as the reverse operation to the import mode, converting any Git LFS pointers that match the file types specified with --include, which must be given at least once. Note that .gitattributes entries will not be removed, nor will the files; instead, the export mode inserts &quot;do not track&quot; entries similar to those created by the git lfs untrack command. The --remote option is available in the export mode to specify the remote from which Git LFS objects should be fetched if they do not exist in the local Git LFS object cache; if not provided, origin is used by default.</p>
<p>The info mode (see INFO) summarizes by file type (i.e., by filename extension) the total number and size of files in a repository. Note that like the other two modes, by default the info mode operates only on the currently checked-out branch and only on commits which do not exist on any remote, so to get a summary of the entire repository across all branches, use the --everything option. If objects have already been converted to Git LFS pointers, then by default the size of the referenced objects is totaled and reported separately. You may also choose to ignore them by using --pointers=ignore or to treat the pointers as files by using --pointers=no-follow. (The latter option is akin to how existing Git LFS pointers were handled by the info mode in prior versions of Git LFS).</p>
<p>When using the --everything option, take note that it means all commits reachable from all refs (local and remote) will be considered, but not necessarily all file types. The import and info modes consider all file types by default, although the --include and --exclude options constrain this behavior.</p>
<p>While the --everything option means all commits reachable from any ref will be considered for migration, after migration only local refs will be updated even when --everything is specified. This ensures remote refs stay synchronized with their remote. In other words, refs/heads/foo will be updated with the --everything option, but refs/remotes/origin/foo will not, so it stays in sync with the remote until git push origin foo is performed. After checking that the results of a migration with --everything are satisfactory, it may be convenient to push all local branches to your remotes by using the --all option to git push.</p>
<p>Unless the --skip-fetch option is given, git lfs migrate always begins by fetching updated lists of refs from all the remotes returned by git remote, but as noted above, after making changes to your local Git history while converting objects, it will never automatically push those changes to your remotes.</p> <h2>MODES</h2>
<p>info</p>
<p>Show information about repository size. See INFO.</p>
<p>import</p>
<p>Convert Git objects to Git LFS pointers. See IMPORT and IMPORT WITHOUT REWRITING HISTORY</p>
<p>export</p>
<p>Convert Git LFS pointers to Git objects. See EXPORT.</p> <h2>OPTIONS</h2>
<p>-I &lt;paths&gt;, --include=&lt;paths&gt;</p>
<p>See INCLUDE AND EXCLUDE.</p>
<p>-X &lt;paths&gt;, --exclude=&lt;paths&gt;</p>
<p>See INCLUDE AND EXCLUDE.</p>
<p>--include-ref=&lt;refname&gt;</p>
<p>See INCLUDE AND EXCLUDE REFERENCES.</p>
<p>--exclude-ref=&lt;refname&gt;</p>
<p>See INCLUDE AND EXCLUDE REFERENCES.</p>
<p>--skip-fetch</p>
<p>Assumes that the known set of remote references is complete, and should not be refreshed when determining the set of &quot;un-pushed&quot; commits to migrate. Has no effect when combined with --include-ref or --exclude-ref.</p>
<p>--everything</p>
<p>See INCLUDE AND EXCLUDE REFERENCES.</p><p>Note: Git refs are &quot;case-sensitive&quot; on all platforms in &quot;packed from&quot; (see <a href="/docs/linux/man/1-git-pack-refs/">git-pack-refs</a>(1)). On &quot;case-insensitive&quot; file systems, e.g. NTFS on Windows or default APFS on macOS, git-lfs-migrate(1) would only migrate the first ref if two or more refs are equal except for upper/lower case letters.</p> <p>--yes</p>
<p>Assume a yes answer to any prompts, permitting noninteractive use. Currently, the only such prompt is the one asking whether to overwrite (destroy) any working copy changes. Thus, specifying this option may cause data loss if you are not careful.</p>
<p>[branch ...]</p>
<p>Migrate only the set of branches listed. If not given, git-lfs-migrate(1) will migrate the currently checked out branch.</p><p>References beginning with ^ will be excluded, whereas branches that do not begin with ^ will be included.</p>
<p>If any of --include-ref or --exclude-ref are given, the checked out branch will not be appended, but branches given explicitly will be appended.</p> <h3>INFO</h3>
<p>The info mode summarizes the sizes of file objects present in the Git history. It supports all the core migrate options and these additional ones:</p>
<p>--above=&lt;size&gt;</p>
<p>Only count files whose individual filesize is above the given size. size may be specified as a number of bytes, or a number followed by a storage unit, e.g., &quot;1b&quot;, &quot;20 MB&quot;, &quot;3 TiB&quot;, etc.</p><p>If a set of files sharing a common extension has no files in that set whose individual size is above the given --above no files no entry for that set will be shown.</p> <p>--top=&lt;n&gt;</p>
<p>Only display the top n entries, ordered by how many total files match the given pathspec. The default is to show only the top 5 entries. When existing Git LFS objects are found, an extra, separate &quot;LFS Objects&quot; line is output in addition to the top n entries, unless the --pointers option is used to change this behavior.</p>
<p>--unit=&lt;unit&gt;</p>
<p>Format the number of bytes in each entry as a quantity of the storage unit provided. Valid units include:</p>
<p>•b, kib, mib, gib, tib, pib - for IEC storage units</p>

<p>•b, kb, mb, gb, tb, pb - for SI storage units</p><p>If a --unit is not specified, the largest unit that can fit the number of counted bytes as a whole number quantity is chosen.</p> <p>--pointers=[follow|no-follow|ignore]</p>
<p>Treat existing Git LFS pointers in the history according to one of three alternatives. In the default follow case, if any pointers are found, an additional separate &quot;LFS Objects&quot; line item is output which summarizes the total number and size of the Git LFS objects referenced by pointers. In the ignore case, any pointers are simply ignored, while the no-follow case replicates the behavior of the info mode in older Git LFS versions and treats any pointers it finds as if they were regular files, so the output totals only include the contents of the pointers, not the contents of the objects to which they refer.</p>
<p>--fixup</p>
<p>Infer --include and --exclude filters on a per-commit basis based on the .gitattributes files in a repository. In practice, this option counts any filepaths which should be tracked by Git LFS according to the repository’s .gitattributes file(s), but aren’t already pointers. The .gitattributes files are not reported, in contrast to the normal output of the info mode. This option is incompatible with explicitly given --include, --exclude filters and with any --pointers setting other than ignore, hence --fixup implies --pointers=ignore if it is not explicitly set.</p>
<p>The format of the output shows the filename pattern, the total size of the file objects (excluding those below the --above threshold, if one was defined), and the ratio of the number of files above the threshold to the total number of files; this ratio is also shown as a percentage. For example:</p>
 <pre>*.gif               93 MB   9480/10504 files(s)  90%
*.png               14 MB    1732/1877 files(s)  92%</pre> <p>By default only the top five entries are shown, but --top allows for more or fewer to be output as desired.</p> <h3>IMPORT</h3>
<p>The import mode migrates objects present in the Git history to pointer files tracked and stored with Git LFS. It supports all the core migrate options and these additional ones:</p>
<p>--verbose</p>
<p>Print the commit oid and filename of migrated files to STDOUT.</p>
<p>--above=&lt;size&gt;</p>
<p>Only migrate files whose individual filesize is above the given size. size may be specified as a number of bytes, or a number followed by a storage unit, e.g., &quot;1b&quot;, &quot;20 MB&quot;, &quot;3 TiB&quot;, etc. This option cannot be used with the --include, --exclude, and --fixup options.</p>
<p>--object-map=&lt;path&gt;</p>
<p>Write to path a file with the mapping of each rewritten commits. The file format is CSV with this pattern: OLD-SHA,NEW-SHA</p>
<p>--no-rewrite</p>
<p>Migrate objects to Git LFS in a new commit without rewriting Git history. Please note that when this option is used, the migrate import command will expect a different argument list, specialized options will become available, and the core migrate options will be ignored. See IMPORT WITHOUT REWRITING HISTORY.</p>
<p>--fixup</p>
<p>Infer --include and --exclude filters on a per-commit basis based on the .gitattributes files in a repository. In practice, this option imports any filepaths which should be tracked by Git LFS according to the repository’s .gitattributes file(s), but aren’t already pointers. This option is incompatible with explicitly given --include, --exclude filters.</p>
<p>If --no-rewrite is not provided and --include or --exclude (-I, -X, respectively) are given, the .gitattributes will be modified to include any new filepath patterns as given by those flags.</p>
<p>If --no-rewrite is not provided and neither of those flags are given, the gitattributes will be incrementally modified to include new filepath extensions as they are rewritten in history.</p> <h3>IMPORT WITHOUT REWRITING HISTORY</h3>
<p>The import mode has a special sub-mode enabled by the --no-rewrite flag. This sub-mode will migrate objects to pointers as in the base import mode, but will do so in a new commit without rewriting Git history. When using this sub-mode, the base migrate options, such as --include-ref, will be ignored, as will those for the base import mode. The migrate command will also take a different argument list. As a result of these changes, --no-rewrite will only operate on the current branch - any other interested branches must have the generated commit merged in.</p>
<p>The --no-rewrite sub-mode supports the following options and arguments:</p>
<p>-m &lt;message&gt;, --message=&lt;message&gt;</p>
<p>Specifies a commit message for the newly created commit.</p>
<p>[file ...]</p>
<p>The list of files to import. These files must be tracked by patterns specified in the gitattributes.</p>
<p>If --message is given, the new commit will be created with the provided message. If no message is given, a commit message will be generated based on the file arguments.</p> <h3>EXPORT</h3>
<p>The export mode migrates Git LFS pointer files present in the Git history out of Git LFS, converting them into their corresponding object files. It supports all the core migrate options and these additional ones:</p>
<p>--verbose</p>
<p>Print the commit oid and filename of migrated files to STDOUT.</p>
<p>--object-map=&lt;path&gt;</p>
<p>Write to path a file with the mapping of each rewritten commit. The file format is CSV with this pattern: OLD-SHA,NEW-SHA</p>
<p>--remote=&lt;git-remote&gt;</p>
<p>Download LFS objects from the provided git-remote during the export. If not provided, defaults to origin.</p>
<p>The export mode requires at minimum a pattern provided with the --include argument to specify which files to export. Files matching the --include patterns will be removed from Git LFS, while files matching the --exclude patterns will retain their Git LFS status. The export command will modify the .gitattributes to set/unset any filepath patterns as given by those flags.</p> <h2>INCLUDE AND EXCLUDE</h2>
<p>You can specify that git lfs migrate should only convert files whose pathspec matches the --include glob patterns and does not match the --exclude glob patterns, either to reduce total migration time or to only migrate part of your repo. Multiple patterns may be given using commas as delimiters.</p>
<p>Pattern matching is done so as to be functionally equivalent to the pattern matching format of .gitattributes. In addition to simple file extension matches (e.g., <b>.gif</b>) patterns may also specify directory paths, in which case the path/* format may be used to match recursively.</p>
<p>Note that this form of pattern matching for the --include and --exclude options used by the git lfs migrate command is unique among the suite of git lfs commands. Other commands which also take these options, such as git lfs ls-files, use the <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5) form of pattern matching instead.</p> <h2>INCLUDE AND EXCLUDE REFERENCES</h2>
<p>You can specify that git lfs migrate should only convert files added in commits reachable from certain references, namely those defined using one or more --include-ref options, and should ignore files in commits reachable from references defined in --exclude-ref options.</p>
 <pre>        D---E---F
       /         \
  A---B------C    refs/heads/my-feature
   \          \
    \          refs/heads/main
     \
      refs/remotes/origin/main</pre> <p>In the above configuration, the following commits are reachable by each ref:</p>
 <pre>refs/heads/main:           C, B, A
refs/heads/my-feature:     F, E, D, B, A
refs/remote/origin/main:   A</pre> <p>The following git lfs migrate options would, therefore, include commits F, E, D, C, and B, but exclude commit A:</p>
 <pre>  --include-ref=refs/heads/my-feature
  --include-ref=refs/heads/main
  --exclude-ref=refs/remotes/origin/main</pre> <p>The presence of flag --everything indicates that all commits reachable from all local and remote references should be migrated (but note that the remote refs themselves will not be updated).</p> <h2>EXAMPLES</h2> <h3>Migrate unpushed commits</h3>
<p>A common use case for the migrate command is to convert large Git objects to LFS before pushing your commits. By default, it only scans commits that don’t exist on any remote, so long as the repository is non-bare.</p>
<p>First, run git lfs migrate info to list the file types taking up the most space in your repository:</p>
 <pre>$ git lfs migrate info
Fetching remote refs: ..., done
Sorting commits: ..., done
Examining commits: 100% (1/1), done
*.mp3   284 MB    1/1 files(s)  100%
*.pdf   42 MB     8/8 files(s)  100%
*.psd   9.8 MB  15/15 files(s)  100%
*.ipynb 6.9 MB    6/6 files(s)  100%
*.csv   5.8 MB    2/2 files(s)  100%</pre> <p>Now, you can run git lfs migrate import to convert some file types to LFS:</p>
 <pre>$ git lfs migrate import --include=&quot;*.mp3,*.psd&quot;
Fetching remote refs: ..., done
Sorting commits: ..., done
Rewriting commits: 100% (1/1), done
  main  d2b959babd099fe70da1c1512e2475e8a24de163 -&gt; 136e706bf1ae79643915c134e17a6c933fd53c61
Updating refs: ..., done</pre> <p>If after conversion you find that some files in your working directory have been replaced with Git LFS pointers, this is normal, and the working copies of these files can be repopulated with their full expected contents by using git lfs checkout.</p> <h3>Migrate local history</h3>
<p>You can also migrate the entire history of your repository:</p>
 <pre># Check for large files and existing Git LFS objects in your local main branch
$ git lfs migrate info --include-ref=main
# Check for large files and existing Git LFS objects in every branch
$ git lfs migrate info --everything
# Check for large files in every branch, ignoring any existing Git LFS objects,
# and listing the top 100 or fewer results
$ git lfs migrate info --everything --pointers=ignore --top=100</pre> <p>The same flags will work in import mode:</p>
 <pre># Convert all zip files in your main branch
$ git lfs migrate import --include-ref=main --include=&quot;*.zip&quot;
# Convert all zip files in every local branch
$ git lfs migrate import --everything --include=&quot;*.zip&quot;
# Convert all files over 100K in every local branch
$ git lfs migrate import --everything --above=100Kb</pre> <p>Note: This will require a force-push to any existing Git remotes. Using the --all option when force-pushing may be convenient if many local refs were updated, e.g., after importing to Git LFS with the --everything option.</p> <h3>Migrate without rewriting local history (using migrate import --no-rewrite)</h3>
<p>You can also migrate files without modifying the existing history of your repository.</p>
<p>Migrating to Git LFS in a single new commit, without specifying a commit message:</p>
 <pre>$ git lfs track &quot;*.zip&quot; &quot;*.mp3&quot; &quot;*.psd&quot;
$ git add .gitattributes
$ git commit -m &quot;add Git LFS attributes&quot;
$ git lfs migrate import --no-rewrite --yes test.zip audios/*.mp3 images/*.psd</pre> <p>Note that the <b>.mp3</b> and .psd filename patterns are not quoted and so will be expanded by the shell, not by the git lfs migrate import command. See the remarks following the next example for further details.</p>
<p>Migrating to Git LFS in a single new commit, with a specified commit message:</p>
 <pre>$ git lfs track &quot;*.zip&quot; &quot;*.mp3&quot; &quot;*.psd&quot;
$ git add .gitattributes
$ git commit -m &quot;add Git LFS attributes&quot;
$ git lfs migrate import --no-rewrite --yes \
  -m &quot;Import test.zip, audios/*.mp3, and images/*.psd files&quot; \
  test.zip audios/*.mp3 images/*.psd</pre> <p>Note that the <b>.mp3</b> and .psd filename patterns are not quoted and so will be expanded by the shell, not by the git lfs migrate import command. Using quotation marks around such patterns with the --no-rewrite option is not supported, as the command expects a list of files (possibly as expanded by the shell) and will not search for all files matching a quoted filename pattern.</p>
<p>Additional commands may be used to find and list all files matching a set of patterns, of course. In a POSIX-compliant environment such as Linux, macOS, or Git Bash on Windows, the example above could be combined with the <a href="/docs/linux/man/1-find/">find</a>(1) and <a href="/docs/linux/man/1-sed/">sed</a>(1) commands as follows, so long as the resulting list of files does not cause the length of the expanded command line to exceed the maximum permitted by the shell:</p>
 <pre>$ git lfs migrate import --no-rewrite --yes \
  $(find . -name &quot;*.zip&quot; -o -name &quot;*.mp3&quot; -o -name &quot;*.psd&quot; | sed &quot;s/^\.\///&quot;)</pre> <p>Note also that the git lfs track command will by default change the modification timestamps on any existing files which match the given filename patterns so the files will appear &quot;dirty&quot; to Git and thereby prompt the user to convert them to Git LFS files. The subsequent git lfs migrate import command will then caution that the working tree contains modifications and ask the user for confirmation to proceed unless the --yes option is specified, as in the examples above.</p> <h3>Migrate without rewriting local history (using add --renormalize)</h3>
<p>As an alternative to using git lfs migrate import with the --no-rewrite option to migrate files to Git LFS without modifying the existing history of your repository, if you have Git v2.16.0 or higher installed, you can use the --renormalize option of the git add command to achieve the same result. For example:</p>
 <pre>$ git lfs track &quot;*.zip&quot; &quot;*.mp3&quot; &quot;*.psd&quot;
$ git add .gitattributes
$ git add --renormalize .
$ git commit -m &quot;Import all *.zip, *.mp3, and *.psd files to Git LFS&quot;</pre> <h3>Migrate from Git LFS</h3>
<p>If you no longer wish to use Git LFS for some or all of your files, you can use the export mode to convert Git LFS objects into regular Git blobs again.</p>
<p>The export mode requires at least one --include pathspec, and will download any objects not found locally from your origin Git remote, or from the Git remote you specify with the --remote option.</p>
 <pre># Convert all zip Git LFS objects to files in your main branch
$ git lfs migrate export --include-ref=main --include=&quot;*.zip&quot;
# Convert all zip Git LFS objects to files in every local branch,
# fetching any object data not cached locally from the my-remote Git remote
$ git lfs migrate export --everything --include=&quot;*.zip&quot; --remote=my-remote
# Convert all Git LFS objects to files in every local branch
$ git lfs migrate export --everything --include=&quot;*&quot;</pre> <p>Note: This will require a force-push to any existing Git remotes. Using the --all option when force-pushing may be convenient if many local refs were updated, e.g., after exporting from Git LFS with the --everything option.</p> <h2>SEE ALSO</h2>
<p>git-lfs-checkout(1), git-lfs-ls-files(1), git-lfs-track(1), git-lfs-untrack(1), <a href="/docs/linux/man/5-gitattributes/">gitattributes</a>(5), <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5).</p>
<p>Part of the git-lfs(1) suite.</p>

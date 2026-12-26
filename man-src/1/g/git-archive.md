---

title: "git-archive(1)"
name: "git-archive"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-archive/"
description: "git-archive – Create an archive of files from a named tree"
---

<p>git-archive – Create an archive of files from a named tree</p> <h2>SYNOPSIS</h2>
<pre><code>git archive [--format=&lt;fmt&gt;] [--list] [--prefix=&lt;prefix&gt;/] [&lt;extra&gt;]
              [-o &lt;file&gt; | --output=&lt;file&gt;] [--worktree-attributes]
              [--remote=&lt;repo&gt; [--exec=&lt;git-upload-archive&gt;]] &lt;tree-ish&gt;
              [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Creates an archive of the specified format containing the tree structure for the named tree, and writes it out to the standard output. If &lt;prefix&gt; is specified it is prepended to the filenames in the archive.</p>
<p><i>git archive</i> behaves differently when given a tree ID as opposed to a commit ID or tag ID. When a tree ID is provided, the current time is used as the modification time of each file in the archive. On the other hand, when a commit ID or tag ID is provided, the commit time as recorded in the referenced commit object is used instead. Additionally the commit ID is stored in a global extended pax header if the tar format is used; it can be extracted using <i>git get-tar-commit-id</i>. In ZIP files it is stored as a file comment.</p> <h2>OPTIONS</h2>
<p>--format=&lt;fmt&gt;</p>
<p>Format of the resulting archive. Possible values are <b>tar</b>, <b>zip</b>, <b>tar.gz</b>, <b>tgz</b>, and any format defined using the configuration option <b>tar.</b><i>&lt;format&gt;</i><b>.command</b>. If <b>--format</b> is not given, and the output file is specified, the format is inferred from the filename if possible (e.g. writing to <b>foo.zip</b> makes the output to be in the <b>zip</b> format). Otherwise the output format is <b>tar</b>.</p>
<p>-l, --list</p>
<p>Show all available formats.</p>
<p>-v, --verbose</p>
<p>Report progress to stderr.</p>
<p>--prefix=&lt;prefix&gt;/</p>
<p>Prepend &lt;prefix&gt;/ to paths in the archive. Can be repeated; its rightmost value is used for all tracked files. See below which value gets used by <b>--add-file</b>.</p><p>The &lt;prefix&gt; is used as given and is not normalized. It may include leading slashes or parent directory components (e.g., <b>..</b><b>/</b>). Some archive consumers may treat such paths as potentially unsafe and adjust or warn during extraction.</p> <p>-o &lt;file&gt;, --output=&lt;file&gt;</p>
<p>Write the archive to &lt;file&gt; instead of stdout.</p>
<p>--add-file=&lt;file&gt;</p>
<p>Add a non-tracked file to the archive. Can be repeated to add multiple files. The path of the file in the archive is built by concatenating the value of the last <b>--prefix</b> option (if any) before this <b>--add-file</b> and the basename of &lt;file&gt;.</p>
<p>--add-virtual-file=&lt;path&gt;:&lt;content&gt;</p>
<p>Add the specified contents to the archive. Can be repeated to add multiple files.</p><p>The <i>&lt;path&gt;</i> argument can start and end with a literal double-quote character; the contained file name is interpreted as a C-style string, i.e. the backslash is interpreted as escape character. The path must be quoted if it contains a colon, to avoid the colon from being misinterpreted as the separator between the path and the contents, or if the path begins or ends with a double-quote character.</p>
<p>The file mode is limited to a regular file, and the option may be subject to platform-dependent command-line limits. For non-trivial cases, write an untracked file and use <b>--add-file</b> instead.</p>
<p>Note that unlike <b>--add-file</b> the path created in the archive is not affected by the <b>--prefix</b> option, as a full <i>&lt;path&gt;</i> can be given as the value of the option.</p> <p>--worktree-attributes</p>
<p>Look for attributes in .gitattributes files in the working tree as well (see the section called “ATTRIBUTES”).</p>
<p>--mtime=&lt;time&gt;</p>
<p>Set modification time of archive entries. Without this option the committer time is used if <i>&lt;tree-ish&gt;</i> is a commit or tag, and the current time if it is a tree.</p>
<p>&lt;extra&gt;</p>
<p>This can be any options that the archiver backend understands. See next section.</p>
<p>--remote=&lt;repo&gt;</p>
<p>Instead of making a tar archive from the local repository, retrieve a tar archive from a remote repository. Note that the remote repository may place restrictions on which sha1 expressions may be allowed in <i>&lt;tree-ish&gt;</i>. See <b><a href="/docs/linux/man/1-git-upload-archive/">git-upload-archive</a></b>(1) for details.</p>
<p>--exec=&lt;git-upload-archive&gt;</p>
<p>Used with --remote to specify the path to the <i>git-upload-archive</i> on the remote side.</p>
<p>&lt;tree-ish&gt;</p>
<p>The tree or commit to produce an archive for.</p>
<p>&lt;path&gt;</p>
<p>Without an optional path parameter, all files and subdirectories of the current working directory are included in the archive. If one or more paths are specified, only these are included.</p> <h2>BACKEND EXTRA OPTIONS</h2> <h3>zip</h3>
<p>-&lt;digit&gt;</p>
<p>Specify compression level. Larger values allow the command to spend more time to compress to smaller size. Supported values are from <b>-0</b> (store-only) to <b>-9</b> (best ratio). Default is <b>-6</b> if not given.</p> <h3>tar</h3>
<p>-&lt;number&gt;</p>
<p>Specify compression level. The value will be passed to the compression command configured in <b>tar.</b><i>&lt;format&gt;</i><b>.command</b>. See manual page of the configured command for the list of supported levels and the default level if this option isn’t specified.</p> <h2>CONFIGURATION</h2>
<p>tar.umask</p>
<p>This variable can be used to restrict the permission bits of tar archive entries. The default is 0002, which turns off the world write bit. The special value &quot;user&quot; indicates that the archiving user’s umask will be used instead. See <a href="/docs/linux/man/2-umask/">umask</a>(2) for details. If <b>--remote</b> is used then only the configuration of the remote repository takes effect.</p>
<p>tar.&lt;format&gt;.command</p>
<p>This variable specifies a shell command through which the tar output generated by <b>git</b> <b>archive</b> should be piped. The command is executed using the shell with the generated tar file on its standard input, and should produce the final output on its standard output. Any compression-level options will be passed to the command (e.g., <b>-9</b>).</p><p>The <b>tar.gz</b> and <b>tgz</b> formats are defined automatically and use the magic command <b>git</b> <b>archive</b> <b>gzip</b> by default, which invokes an internal implementation of gzip.</p> <p>tar.&lt;format&gt;.remote</p>
<p>If true, enable the format for use by remote clients via <b><a href="/docs/linux/man/1-git-upload-archive/">git-upload-archive</a></b>(1). Defaults to false for user-defined formats, but true for the <b>tar.gz</b> and <b>tgz</b> formats.</p> <h2>ATTRIBUTES</h2>
<p>export-ignore</p>
<p>Files and directories with the attribute export-ignore won’t be added to archive files. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details.</p>
<p>export-subst</p>
<p>If the attribute export-subst is set for a file then Git will expand several placeholders when adding this file to an archive. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for details.</p>
<p>Note that attributes are by default taken from the <b>.gitattributes</b> files in the tree that is being archived. If you want to tweak the way the output is generated after the fact (e.g. you committed without adding an appropriate export-ignore in its <b>.gitattributes</b>), adjust the checked out <b>.gitattributes</b> file as necessary and use <b>--worktree-attributes</b> option. Alternatively you can keep necessary attributes that should apply while archiving any tree in your <b>$GIT_DIR/info/attributes</b> file.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>archive</b> <b>--format=tar</b> <b>--prefix=junk/</b> <b>HEAD</b> | (<b>cd</b> <b>/var/tmp/</b> &amp;&amp; <b>tar</b> <b>xf</b> <b>-</b>)</p>
<p>Create a tar archive that contains the contents of the latest commit on the current branch, and extract it in the <b>/var/tmp/junk</b> directory.</p>
<p><b>git</b> <b>archive</b> <b>--format=tar</b> <b>--prefix=git-1.4.0/</b> <b>v1.4.0</b> | <b>gzip</b> &gt;<b>git-1.4.0.tar.gz</b></p>
<p>Create a compressed tarball for v1.4.0 release.</p>
<p><b>git</b> <b>archive</b> <b>--format=tar.gz</b> <b>--prefix=git-1.4.0/</b> <b>v1.4.0</b> &gt;<b>git-1.4.0.tar.gz</b></p>
<p>Same as above, but using the builtin tar.gz handling.</p>
<p><b>git</b> <b>archive</b> <b>--prefix=git-1.4.0/</b> <b>-o</b> <b>git-1.4.0.tar.gz</b> <b>v1.4.0</b></p>
<p>Same as above, but the format is inferred from the output file.</p>
<p><b>git</b> <b>archive</b> <b>--format=tar</b> <b>--prefix=git-1.4.0/</b> <b>v1.4.0^</b>{tree} | <b>gzip</b> &gt;<b>git-1.4.0.tar.gz</b></p>
<p>Create a compressed tarball for v1.4.0 release, but without a global extended pax header.</p>
<p><b>git</b> <b>archive</b> <b>--format=zip</b> <b>--prefix=git-docs/</b> <b>HEAD:Documentation/</b> &gt; <b>git-1.4.0-docs.zip</b></p>
<p>Put everything in the current head’s Documentation/ directory into <i>git-1.4.0-docs.zip</i>, with the prefix <i>git-docs/</i>.</p>
<p><b>git</b> <b>archive</b> <b>-o</b> <b>latest.zip</b> <b>HEAD</b></p>
<p>Create a Zip archive that contains the contents of the latest commit on the current branch. Note that the output format is inferred by the extension of the output file.</p>
<p><b>git</b> <b>archive</b> <b>-o</b> <b>latest.tar</b> <b>--prefix=build/</b> <b>--add-file=configure</b> <b>--prefix=</b> <b>HEAD</b></p>
<p>Creates a tar archive that contains the contents of the latest commit on the current branch with no prefix and the untracked file <i>configure</i> with the prefix <i>build/</i>.</p>
<p><b>git</b> <b>config</b> <b>tar.tar.xz.command</b> &quot;xz <b>-c</b>&quot;</p>
<p>Configure a &quot;tar.xz&quot; format for making LZMA-compressed tarfiles. You can use it specifying <b>--format=tar.xz</b>, or by creating an output file like <b>-o</b> <b>foo.tar.xz</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

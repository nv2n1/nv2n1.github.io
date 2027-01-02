---
title: "jj-git-init(1)"
name: "jj-git-init"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-git-init/"
description: "jj-git-init – Create a new Git backed repo"
---

<p>jj-git-init – Create a new Git backed repo</p> <h2>SYNOPSIS</h2>
<pre><code>jj git init [--colocate] [-R|--repository] [--ignore-working-copy] [--no-colocate] [--no-integrate-operation] [--object-hash] [--git-repo] [--ignore-immutable] [--at-operation] [--debug] [--color] [--quiet] [--no-pager] [--config] [--config-file] [-h|--help] [DESTINATION]</code></pre><h2>DESCRIPTION</h2>
<p>Create a new Git backed repo</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--colocate</b></dt> 
<dd>Colocate the Jujutsu repo with the git repo <p>Specifies that the `jj` repo should also be a valid `git` repo, allowing the use of both `jj` and `git` commands in the same directory.</p> <p>The repository will contain a `.git` dir in the top-level. Regular Git tools will be able to operate on the repo.</p> <p>**This is the default**, and this option has no effect, unless the [git.colocate config] is set to `false`.</p> <p>This option is mutually exclusive with `--git-repo`.</p> <p>[git.colocate config]: https://docs.jj-vcs.dev/latest/config/#default-colocation</p> </dd> 
<dt><b>--no-colocate</b></dt> 
<dd>Disable colocation of the Jujutsu repo with the git repo <p>Prevent Git tools that are unaware of `jj` and regular Git commands from operating on the repo. The Git repository that stores most of the repo data will be hidden inside a sub-directory of the `.jj` directory.</p> <p>See [colocation docs] for some minor advantages of non-colocated workspaces.</p> <p>[colocation docs]: https://docs.jj-vcs.dev/latest/git-compatibility/#colocated-jujutsugit-repos</p> </dd> 
<dt><b>--object-hash</b> <i>&lt;OBJECT_HASH&gt;</i></dt> 
<dd>Object hash algorithm for the newly created Git repository. <p>Corresponds to `git init`'s `--object-format` option. If not given, the [git.object-hash config] determines the default value.</p> <p>Note that the object hash cannot currently be changed for an existing repo, and not all code forges support SHA-256 repositories yet. See also Git's [hash-function-transition] document for an in-depth explanation of the migration towards stronger hash functions.</p> <p>[git.object-hash config]: https://docs.jj-vcs.dev/latest/config/#default-object-hash-format [hash-function-transition]: https://git-scm.com/docs/hash-function-transition</p> <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>sha1</li> <li>sha256</li>
</ul> <dl> 
<dt><b>--git-repo</b> <i>&lt;GIT_REPO&gt;</i></dt> 
<dd>Specifies a path to an **existing** git repository to be used as the backing git repo for the newly created `jj` repo. <p>If the specified `--git-repo` path happens to be the same as the `jj` repo path (both .jj and .git directories are in the same working directory), then both `jj` and `git` commands will work on the same repo. This is called a colocated workspace.</p> <p>This option is mutually exclusive with `--colocate`, and so if passed, turns colocation off.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd> 
<dt>[<i>DESTINATION</i>] [default: .]</dt> 
<dd>The destination directory where the `jj` repo will be created. If the directory does not exist, it will be created. If no directory is given, the current directory is used. <p>By default the `git` repo is under `$destination/.jj`</p> </dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repository</b> <i>&lt;REPOSITORY&gt;</i></dt> 
<dd>Path to repository to operate on <p>By default, Jujutsu searches for the closest .jj/ directory in an ancestor of the current working directory.</p> </dd> 
<dt><b>--ignore-working-copy</b></dt> 
<dd>Don't snapshot the working copy, and don't update it <p>By default, Jujutsu snapshots the working copy at the beginning of every command. The working copy is also updated at the end of the command, if the command modified the working-copy commit (`@`). If you want to avoid snapshotting the working copy and instead see a possibly stale working-copy commit, you can use `--ignore-working-copy`. This may be useful e.g. in a command prompt, especially if you have another process that commits the working copy.</p> <p>Loading the repository at a specific operation with `--at-operation` implies `--ignore-working-copy`.</p> </dd> 
<dt><b>--no-integrate-operation</b></dt> 
<dd>Run the command as usual but don't integrate any operations <p>When this option is given, the operations will still be created as usual but they will not be integrated to the operation log. The working copy will also not be updated.</p> <p>The command will print the resulting operation ID. You can pass that to e.g. `jj --at-op` to inspect the resulting repo state, or you can pass it to `jj op restore` to restore the repo to that state. You can also pass the ID to `jj op integrate` to integrate the operation.</p> <p>Note that this does *not* prevent side effects outside the repo. For example, `jj git push --no-integrate-operation` will still perform the push.</p> </dd> 
<dt><b>--ignore-immutable</b></dt> 
<dd>Allow rewriting immutable commits <p>By default, Jujutsu prevents rewriting commits in the configured set of immutable commits. This option disables that check and lets you rewrite any commit but the root commit.</p> <p>This option only affects the check. It does not affect the `immutable_heads()` revset or the `immutable` template keyword.</p> </dd> 
<dt><b>--at-operation</b> <i>&lt;AT_OPERATION&gt;</i></dt> 
<dd>Operation to load the repo at <p>Operation to load the repo at. By default, Jujutsu loads the repo at the most recent operation, or at the merge of the divergent operations if any.</p> <p>You can use `--at-op=&lt;operation ID&gt;` to see what the repo looked like at an earlier operation. For example `jj --at-op=&lt;operation ID&gt; st` will show you what `jj st` would have shown you when the given operation had just finished. `--at-op=@` is pretty much the same as the default except that divergent operations will never be merged.</p> <p>Use `jj op log` to find the operation ID you want. Any unambiguous prefix of the operation ID is enough.</p> <p>When loading the repo at an earlier operation, the working copy will be ignored, as if `--ignore-working-copy` had been specified.</p> <p>It is possible to run mutating commands when loading the repo at an earlier operation. Doing that is equivalent to having run concurrent commands starting at the earlier operation. There's rarely a reason to do that, but it is possible.</p> </dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debug logging</dd> 
<dt><b>--color</b> <i>&lt;WHEN&gt;</i></dt> 
<dd>When to colorize output <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>always</li> <li>never</li> <li>debug</li> <li>auto</li>
</ul> <dl> 
<dt><b>--quiet</b></dt> 
<dd>Silence non-primary command output <p>For example, `jj file list` will still list files, but it won't tell you if the working copy was snapshotted or if descendants were rebased.</p> <p>Warnings and errors will still be printed.</p> </dd> 
<dt><b>--no-pager</b></dt> 
<dd>Disable the pager</dd> 
<dt><b>--config</b> <i>&lt;NAME=VALUE&gt;</i></dt> 
<dd>Additional configuration options (can be repeated) <p>The name should be specified as TOML dotted keys. The value should be specified as a TOML expression. If string value isn't enclosed by any TOML constructs (such as array notation), quotes can be omitted.</p> </dd> 
<dt><b>--config-file</b> <i>&lt;PATH&gt;</i></dt> 
<dd>Additional configuration files (can be repeated)</dd>
</dl>

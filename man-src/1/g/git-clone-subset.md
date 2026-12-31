---

title: "git-clone-subset(1)"
name: "git-clone-subset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clone-subset/"
description: "git-clone-subset – Clones a subset of a git repository"
---

<p>git-clone-subset – Clones a subset of a git repository</p> <h2>SYNOPSIS</h2>
<pre><code>git-clone-subset [options] repository destination-dir pattern</code></pre><h2>DESCRIPTION</h2>
<p>Clones a <i>repository</i> into a <i>destination-dir</i> and prune from history all files except the ones matching <i>pattern</i> by running on the clone: <br/> <b>git filter-branch --prune-empty --tree-filter 'git rm ...' -- --all</b> <br/> This effectively creates a clone with a subset of files (and history) of the original repository. The original repository is not modified.</p>
<p>Useful for creating a new repository out of a set of files from another repository, migrating (only) their associated history. Very similar to: <br/> <b>git filter-branch --subdirectory-filter</b> <br/> But git-clone-subset works on a path pattern instead of just a single directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>show usage information.</dd> 
<dt><i>repository</i></dt> 
<dd>URL or local path to the git repository to be cloned.</dd> 
<dt><i>destination-dir</i></dt> 
<dd>Directory to create the clone. Same rules for git-clone applies: it will be created if it does not exist and it must be empty otherwise. But, unlike git-clone, this argument is not optional: git-clone uses several rules to determine the &quot;friendly&quot; basename of a cloned repo, and git-clone-subset will not risk parse its output, let alone predict the chosen name.</dd> 
<dt><i>pattern</i></dt> 
<dd>Glob pattern to match the desired files/dirs. It will be ultimately evaluated by a call to bash, NOT git or sh, using extended glob '!(&lt;pattern&gt;)' rule. Quote it or escape it on command line, so it does not get evaluated prematurely by your current shell. Only a single pattern is allowed: if more are required, use extglob's &quot;|&quot; syntax. Globs will be evaluated with bash's shopt dotglob set, so beware. Patterns should not contain spaces or special chars like &quot; ' $ ( ) { } `, not even quoted or escaped, since that might interfere with the !() syntax after pattern expansion. <p>Pattern Examples:</p> <p>&quot;*.png&quot; <br/> &quot;*.png|*icon*&quot; <br/> &quot;*.h|src/|lib&quot;</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Renames are NOT followed. As a workaround, list the rename history with 'git log --follow --name-status --format='%H' -- file | grep &quot;^[RAD]&quot;' and include all multiple names of a file in the pattern, as in &quot;current_name|old_name|initial_name&quot;. As a side effect, if a different file has taken place of an old name, it will be preserved too, and there is no way around this using this tool.</p>
<p>There is no (easy) way to keep some files in a dir: using 'dir/foo*' as pattern will not work. So keep the whole dir and remove files afterwards, using git filter-branch and a (quite complex) combination of cloning, remote add, rebase, etc.</p>
<p>Pattern matching is quite limited, and many of bash's escaping and quoting does not work properly when pattern is expanded inside !().</p> <h2>SEE ALSO</h2>
<p><b>https://github.com/MestreLion/git-tools</b></p> <h2>AUTHOR</h2>
<p>Rodrigo Silva (MestreLion) linux@rodrigosilva.com</p>

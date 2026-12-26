---

title: "git-clean(1)"
name: "git-clean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clean/"
description: "git-clean – Remove untracked files from the working tree"
---

<p>git-clean – Remove untracked files from the working tree</p> <h2>SYNOPSIS</h2>
<pre><code>git clean [-d] [-f] [-i] [-n] [-q] [-e &lt;pattern&gt;] [-x | -X] [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Cleans the working tree by recursively removing files that are not under version control, starting from the current directory.</p>
<p>Normally, only files unknown to Git are removed, but if the <b>-x</b> option is specified, ignored files are also removed. This can, for example, be useful to remove all build products.</p>
<p>If any optional <i>&lt;pathspec&gt;</i>... arguments are given, only those paths that match the pathspec are affected.</p> <h2>OPTIONS</h2>
<p>-d</p>
<p>Normally, when no &lt;pathspec&gt; is specified, git clean will not recurse into untracked directories to avoid removing too much. Specify -d to have it recurse into such directories as well. If a &lt;pathspec&gt; is specified, -d is irrelevant; all untracked files matching the specified paths (with exceptions for nested git directories mentioned under <b>--force</b>) will be removed.</p>
<p>-f, --force</p>
<p>If the Git configuration variable clean.requireForce is not set to false, <i>git clean</i> will refuse to delete files or directories unless given -f. Git will refuse to modify untracked nested git repositories (directories with a .git subdirectory) unless a second -f is given.</p>
<p>-i, --interactive</p>
<p>Show what would be done and clean files interactively. See “Interactive mode” for details. Configuration variable <b>clean.requireForce</b> is ignored, as this mode gives its own safety protection by going interactive.</p>
<p>-n, --dry-run</p>
<p>Don’t actually remove anything, just show what would be done. Configuration variable <b>clean.requireForce</b> is ignored, as nothing will be deleted anyway.</p>
<p>-q, --quiet</p>
<p>Be quiet, only report errors, but not the files that are successfully removed.</p>
<p>-e &lt;pattern&gt;, --exclude=&lt;pattern&gt;</p>
<p>Use the given exclude pattern in addition to the standard ignore rules (see <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)).</p>
<p>-x</p>
<p>Don’t use the standard ignore rules (see <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)), but still use the ignore rules given with <b>-e</b> options from the command line. This allows removing all untracked files, including build products. This can be used (possibly in conjunction with <i>git restore</i> or <i>git reset</i>) to create a pristine working directory to test a clean build.</p>
<p>-X</p>
<p>Remove only files ignored by Git. This may be useful to rebuild everything from scratch, but keep manually created files.</p> <h2>INTERACTIVE MODE</h2>
<p>When the command enters the interactive mode, it shows the files and directories to be cleaned, and goes into its interactive command loop.</p>
<p>The command loop shows the list of subcommands available, and gives a prompt &quot;What now&gt; &quot;. In general, when the prompt ends with a single <i>&gt;</i>, you can pick only one of the choices given and type return, like this:</p>
 <pre>    *** Commands ***
        1: clean                2: filter by pattern    3: select by numbers
        4: ask each             5: quit                 6: help
    What now&gt; 1</pre> 
<p>You also could say <b>c</b> or <b>clean</b> above as long as the choice is unique.</p>
<p>The main command loop has 6 subcommands.</p>
<p>clean</p>
<p>Start cleaning files and directories, and then quit.</p>
<p>filter by pattern</p>
<p>This shows the files and directories to be deleted and issues an &quot;Input ignore patterns&gt;&gt;&quot; prompt. You can input space-separated patterns to exclude files and directories from deletion. E.g. &quot;*.c *.h&quot; will exclude files ending with &quot;.c&quot; and &quot;.h&quot; from deletion. When you are satisfied with the filtered result, press ENTER (empty) back to the main menu.</p>
<p>select by numbers</p>
<p>This shows the files and directories to be deleted and issues an &quot;Select items to delete&gt;&gt;&quot; prompt. When the prompt ends with double <i>&gt;&gt;</i> like this, you can make more than one selection, concatenated with whitespace or comma. Also you can say ranges. E.g. &quot;2-5 7,9&quot; to choose 2,3,4,5,7,9 from the list. If the second number in a range is omitted, all remaining items are selected. E.g. &quot;7-&quot; to choose 7,8,9 from the list. You can say <i>*</i> to choose everything. Also when you are satisfied with the filtered result, press ENTER (empty) back to the main menu.</p>
<p>ask each</p>
<p>This will start to clean, and you must confirm one by one in order to delete items. Please note that this action is not as efficient as the above two actions.</p>
<p>quit</p>
<p>This lets you quit without doing any cleaning.</p>
<p>help</p>
<p>Show brief usage of interactive git-clean.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p>clean.requireForce</p>
<p>A boolean to make git-clean refuse to delete files unless -f is given. Defaults to true.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

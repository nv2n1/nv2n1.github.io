---

title: "git-difftool(1)"
name: "git-difftool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-difftool/"
description: "git-difftool – Show changes using common diff tools"
---

<p>git-difftool – Show changes using common diff tools</p> <h2>SYNOPSIS</h2>
<pre><code>git difftool [&lt;options&gt;] [&lt;commit&gt; [&lt;commit&gt;]] [--] [&lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>git</b> <b>difftool</b> is a Git command that allows you to compare and edit files between revisions using common diff tools. <b>git</b> <b>difftool</b> is a frontend to <b>git</b> <b>diff</b> and accepts the same options and arguments. See <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1).</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--dir-diff</b></p>
<p>Copy the modified files to a temporary location and perform a directory diff on them. This mode never prompts before launching the diff tool.</p>
<p><b>-y</b>, <b>--no-prompt</b></p>
<p>Do not prompt before launching a diff tool.</p>
<p><b>--prompt</b></p>
<p>Prompt before each invocation of the diff tool. This is the default behaviour; the option is provided to override any configuration settings.</p>
<p><b>--rotate-to=</b><i>&lt;file&gt;</i></p>
<p>Start showing the diff for <i>&lt;file&gt;</i>, the paths before it will move to the end and output.</p>
<p><b>--skip-to=</b><i>&lt;file&gt;</i></p>
<p>Start showing the diff for <i>&lt;file&gt;</i>, skipping all the paths before it.</p>
<p><b>-t</b> <i>&lt;tool&gt;</i>, <b>--tool=</b><i>&lt;tool&gt;</i></p>
<p>Use the diff tool specified by <i>&lt;tool&gt;</i>. Valid values include emerge, kompare, meld, and vimdiff. Run <b>git</b> <b>difftool</b> <b>--tool-help</b> for the list of valid <i>&lt;tool&gt;</i> settings.</p><p>If a diff tool is not specified, <b>git</b> <b>difftool</b> will use the configuration variable <b>diff.tool</b>. If the configuration variable <b>diff.tool</b> is not set, <b>git</b> <b>difftool</b> will pick a suitable default.</p>
<p>You can explicitly provide a full path to the tool by setting the configuration variable <b>difftool.</b><i>&lt;tool&gt;</i><b>.path</b>. For example, you can configure the absolute path to kdiff3 by setting <b>difftool.kdiff3.path</b>. Otherwise, <b>git</b> <b>difftool</b> assumes the tool is available in PATH.</p>
<p>Instead of running one of the known diff tools, <b>git</b> <b>difftool</b> can be customized to run an alternative program by specifying the command line to invoke in a configuration variable <b>difftool.</b><i>&lt;tool&gt;</i><b>.cmd</b>.</p>
<p>When <b>git</b> <b>difftool</b> is invoked with this tool (either through the <b>-t</b> or <b>--tool</b> option or the <b>diff.tool</b> configuration variable) the configured command line will be invoked with the following variables available: <b>$LOCAL</b> is set to the name of the temporary file containing the contents of the diff pre-image and <b>$REMOTE</b> is set to the name of the temporary file containing the contents of the diff post-image. <b>$MERGED</b> is the name of the file which is being compared. <b>$BASE</b> is provided for compatibility with custom merge tool commands and has the same value as <b>$MERGED</b>.</p> <p><b>--tool-help</b></p>
<p>Print a list of diff tools that may be used with <b>--tool</b>.</p>
<p><b>--symlinks</b>, <b>--no-symlinks</b></p>
<p><b>git</b> <b>difftool</b>'s default behavior is to create symlinks to the working tree when run in <b>--dir-diff</b> mode and the right-hand side of the comparison yields the same content as the file in the working tree.</p><p>Specifying <b>--no-symlinks</b> instructs <b>git</b> <b>difftool</b> to create copies instead. <b>--no-symlinks</b> is the default on Windows.</p> <p><b>-x</b> <i>&lt;command&gt;</i>, <b>--extcmd=</b><i>&lt;command&gt;</i></p>
<p>Specify a custom command for viewing diffs. <b>git-difftool</b> ignores the configured defaults and runs <i>&lt;command&gt;</i> <b>$LOCAL</b> <b>$REMOTE</b> when this option is specified. Additionally, <b>$BASE</b> is set in the environment.</p>
<p><b>-g</b>, <b>--gui</b>, <b>--no-gui</b></p>
<p>When <b>git-difftool</b> is invoked with the <b>-g</b> or <b>--gui</b> option the default diff tool will be read from the configured <b>diff.guitool</b> variable instead of <b>diff.tool</b>. This may be selected automatically using the configuration variable <b>difftool.guiDefault</b>. The <b>--no-gui</b> option can be used to override these settings. If <b>diff.guitool</b> is not set, we will fallback in the order of <b>merge.guitool</b>, <b>diff.tool</b>, <b>merge.tool</b> until a tool is found.</p>
<p><b>--trust-exit-code</b>, <b>--no-trust-exit-code</b></p>
<p>Errors reported by the diff tool are ignored by default. Use <b>--trust-exit-code</b> to make <b>git-difftool</b> exit when an invoked diff tool returns a non-zero exit code.</p><p><b>git-difftool</b> will forward the exit code of the invoked tool when <b>--trust-exit-code</b> is used.</p> <p>See <b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1) for the full list of supported options.</p> <h2>CONFIGURATION</h2>
<p><b>git</b> <b>difftool</b> falls back to <b>git</b> <b>mergetool</b> config variables when the difftool equivalents have not been defined.</p>
<p>Everything above this line in this section isn’t included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content that follows is the same as what’s found there:</p>
<p><b>diff.tool</b></p>
<p>Controls which diff tool is used by <b><a href="/docs/linux/man/1-git-difftool/">git-difftool</a></b>(1). This variable overrides the value configured in <b>merge.tool</b>. The list below shows the valid built-in values. Any other value is treated as a custom diff tool and requires that a corresponding <b>difftool.</b><i>&lt;tool&gt;</i><b>.cmd</b> variable is defined.</p>
<p><b>diff.guitool</b></p>
<p>Controls which diff tool is used by <b><a href="/docs/linux/man/1-git-difftool/">git-difftool</a></b>(1) when the <b>-g</b>/<b>--gui</b> flag is specified. This variable overrides the value configured in <b>merge.guitool</b>. The list below shows the valid built-in values. Any other value is treated as a custom diff tool and requires that a corresponding <b>difftool.</b><i>&lt;guitool&gt;</i><b>.cmd</b> variable is defined.</p><p><b>araxis</b></p>
<p>Use Araxis Merge (requires a graphical session)</p>
<p><b>bc</b></p>
<p>Use Beyond Compare (requires a graphical session)</p>
<p><b>bc3</b></p>
<p>Use Beyond Compare (requires a graphical session)</p>
<p><b>bc4</b></p>
<p>Use Beyond Compare (requires a graphical session)</p>
<p><b>codecompare</b></p>
<p>Use Code Compare (requires a graphical session)</p>
<p><b>deltawalker</b></p>
<p>Use DeltaWalker (requires a graphical session)</p>
<p><b>diffmerge</b></p>
<p>Use DiffMerge (requires a graphical session)</p>
<p><b>diffuse</b></p>
<p>Use Diffuse (requires a graphical session)</p>
<p><b>ecmerge</b></p>
<p>Use ECMerge (requires a graphical session)</p>
<p><b>emerge</b></p>
<p>Use Emacs' Emerge</p>
<p><b>examdiff</b></p>
<p>Use ExamDiff Pro (requires a graphical session)</p>
<p><b>guiffy</b></p>
<p>Use Guiffy’s Diff Tool (requires a graphical session)</p>
<p><b>gvimdiff</b></p>
<p>Use gVim (requires a graphical session)</p>
<p><b>kdiff3</b></p>
<p>Use KDiff3 (requires a graphical session)</p>
<p><b>kompare</b></p>
<p>Use Kompare (requires a graphical session)</p>
<p><b>meld</b></p>
<p>Use Meld (requires a graphical session)</p>
<p><b>nvimdiff</b></p>
<p>Use Neovim</p>
<p><b>opendiff</b></p>
<p>Use FileMerge (requires a graphical session)</p>
<p><b>p4merge</b></p>
<p>Use HelixCore P4Merge (requires a graphical session)</p>
<p><b>smerge</b></p>
<p>Use Sublime Merge (requires a graphical session)</p>
<p><b>tkdiff</b></p>
<p>Use TkDiff (requires a graphical session)</p>
<p><b>vimdiff</b></p>
<p>Use Vim</p>
<p><b>vscode</b></p>
<p>Use Visual Studio Code (requires a graphical session)</p>
<p><b>winmerge</b></p>
<p>Use WinMerge (requires a graphical session)</p>
<p><b>xxdiff</b></p>
<p>Use xxdiff (requires a graphical session)</p> <p><b>difftool.</b><i>&lt;tool&gt;</i><b>.cmd</b></p>
<p>Specify the command to invoke the specified diff tool. The specified command is evaluated in shell with the following variables available: <b>LOCAL</b> is set to the name of the temporary file containing the contents of the diff pre-image and <b>REMOTE</b> is set to the name of the temporary file containing the contents of the diff post-image.</p><p>See the <b>--tool=</b><i>&lt;tool&gt;</i> option in <b><a href="/docs/linux/man/1-git-difftool/">git-difftool</a></b>(1) for more details.</p> <p><b>difftool.</b><i>&lt;tool&gt;</i><b>.path</b></p>
<p>Override the path for the given tool. This is useful in case your tool is not in the PATH.</p>
<p><b>difftool.trustExitCode</b></p>
<p>Exit difftool if the invoked diff tool returns a non-zero exit status.</p><p>See the <b>--trust-exit-code</b> option in <b><a href="/docs/linux/man/1-git-difftool/">git-difftool</a></b>(1) for more details.</p> <p><b>difftool.prompt</b></p>
<p>Prompt before each invocation of the diff tool.</p>
<p><b>difftool.guiDefault</b></p>
<p>Set <b>true</b> to use the <b>diff.guitool</b> by default (equivalent to specifying the <b>--gui</b> argument), or <b>auto</b> to select <b>diff.guitool</b> or <b>diff.tool</b> depending on the presence of a <b>DISPLAY</b> environment variable value. The default is <b>false</b>, where the <b>--gui</b> argument must be provided explicitly for the <b>diff.guitool</b> to be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-diff/">git-diff</a></b>(1)</p>
<p>Show changes between commits, commit and working tree, etc</p>
<p><b><a href="/docs/linux/man/1-git-mergetool/">git-mergetool</a></b>(1)</p>
<p>Run merge conflict resolution tools to resolve merge conflicts</p>
<p><b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)</p>
<p>Get and set repository or global options</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

---
title: "git-hook(1)"
name: "git-hook"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-hook/"
description: "git-hook – Run Git hooks"
---

<p>git-hook – Run Git hooks</p> <h2>SYNOPSIS</h2>
<pre><code>git hook run [--allow-unknown-hook-name] [--ignore-missing] [--to-stdin=&lt;path&gt;] [(-j|--jobs) &lt;n&gt;]
        &lt;hook-name&gt; [-- &lt;hook-args&gt;]
git hook list [--allow-unknown-hook-name] [-z] [--show-scope] &lt;hook-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A command interface for running Git hooks (see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)), for use by other scripted Git commands.</p>
<p>This command parses the default configuration files for sets of configs like so:</p>
 <pre>[hook &quot;linter&quot;]
  event = pre-commit
  command = ~/bin/linter --cpp20</pre> <p>In this example, [<b>hook</b> &quot;linter&quot;] represents one script - <b>~/bin/linter</b> <b>--cpp20</b> - which can be shared by many repos, and even by many hook events, if appropriate.</p>
<p>To add an unrelated hook which runs on a different event, for example a spell-checker for your commit messages, you would write a configuration like so:</p>
 <pre>[hook &quot;linter&quot;]
  event = pre-commit
  command = ~/bin/linter --cpp20
[hook &quot;spellcheck&quot;]
  event = commit-msg
  command = ~/bin/spellchecker</pre> <p>With this config, when you run <i>git commit</i>, first <b>~/bin/linter</b> <b>--cpp20</b> will have a chance to check your files to be committed (during the <b>pre-commit</b> hook event), and then <b>~/bin/spellchecker</b> will have a chance to check your commit message (during the <b>commit-msg</b> hook event).</p>
<p>Commands are run in the order Git encounters their associated <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.event</b> configs during the configuration parse (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). Although multiple <b>hook.linter.event</b> configs can be added, only one <b>hook.linter.command</b> event is valid - Git uses &quot;last-one-wins&quot; to determine which command to run.</p>
<p>So if you wanted your linter to run when you commit as well as when you push, you would configure it like so:</p>
 <pre>[hook &quot;linter&quot;]
  event = pre-commit
  event = pre-push
  command = ~/bin/linter --cpp20</pre> <p>With this config, <b>~/bin/linter</b> <b>--cpp20</b> would be run by Git before a commit is generated (during <b>pre-commit</b>) as well as before a push is performed (during <b>pre-push</b>).</p>
<p>And if you wanted to run your linter as well as a secret-leak detector during only the &quot;pre-commit&quot; hook event, you would configure it instead like so:</p>
 <pre>[hook &quot;linter&quot;]
  event = pre-commit
  command = ~/bin/linter --cpp20
[hook &quot;no-leaks&quot;]
  event = pre-commit
  command = ~/bin/leak-detector</pre> <p>With this config, before a commit is generated (during <b>pre-commit</b>), Git would first start <b>~/bin/linter</b> <b>--cpp20</b> and second start <b>~/bin/leak-detector</b>. It would evaluate the output of each when deciding whether to proceed with the commit.</p>
<p>For a full list of hook events which you can set your <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.event</b> to, and how hooks are invoked during those events, see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5).</p>
<p>Git will ignore any <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.event</b> that specifies an event it doesn’t recognize. This is intended so that tools which wrap Git can use the hook infrastructure to run their own hooks; see &quot;WRAPPERS&quot; for more guidance.</p>
<p>In general, when instructions suggest adding a script to <b>.git/hooks/</b><i>&lt;hook-event&gt;</i>, you can specify it in the config instead by running:</p>
 <pre>git config set hook.&lt;some-name&gt;.command &lt;path-to-script&gt;
git config set --append hook.&lt;some-name&gt;.event &lt;hook-event&gt;</pre> 
<p>This way you can share the script between multiple repos. That is, <b>cp</b> <b>~/my-script.sh</b> <b>~/project/.git/hooks/pre-commit</b> would become:</p>
 <pre>git config set hook.my-script.command ~/my-script.sh
git config set --append hook.my-script.event pre-commit</pre>  <h2>SUBCOMMANDS</h2>
<p>run</p>
<p>Runs hooks configured for <i>&lt;hook-name&gt;</i>, in the order they are discovered during the config parse. The default <i>&lt;hook-name&gt;</i> from the hookdir is run last. See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for supported hook names.</p><p>Any positional arguments to the hook should be passed after a mandatory <b>--</b> (or <b>--end-of-options</b>, see <b><a href="/docs/linux/man/7-gitcli/">gitcli</a></b>(7)). See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for arguments hooks might expect (if any).</p> <p>list [-z] [--show-scope]</p>
<p>Print a list of hooks which will be run on <i>&lt;hook-name&gt;</i> event. If no hooks are configured for that event, print a warning and return 1. Use <b>-z</b> to terminate output lines with NUL instead of newlines.</p> <h2>OPTIONS</h2>
<p>--allow-unknown-hook-name</p>
<p>By default <b>git</b> <b>hook</b> <b>run</b> and <b>git</b> <b>hook</b> <b>list</b> will bail out when <i>&lt;hook-name&gt;</i> is not a hook event known to Git (see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for the list of known hooks). This is meant to help catch typos such as <b>prereceive</b> when <b>pre-receive</b> was intended. Pass this flag to allow unknown hook names.</p>
<p>--to-stdin</p>
<p>For &quot;run&quot;; specify a file which will be streamed into the hook’s stdin. The hook will receive the entire file from beginning to EOF.</p>
<p>--ignore-missing</p>
<p>Ignore any missing hook by quietly returning zero. Used for tools that want to do a blind one-shot run of a hook that may or may not be present.</p>
<p>-z</p>
<p>Terminate &quot;list&quot; output lines with NUL instead of newlines.</p>
<p>--show-scope</p>
<p>For &quot;list&quot;; prefix each configured hook’s friendly name with a tab-separated config scope (e.g. <b>local</b>, <b>global</b>, <b>system</b>), mirroring the output style of <b>git</b> <b>config</b> <b>--show-scope</b>. Traditional hooks from the hookdir are unaffected.</p>
<p>-j, --jobs</p>
<p>Only valid for <b>run</b>.</p><p>Specify how many hooks to run simultaneously. If this flag is not specified, the value of the <b>hook.jobs</b> config is used, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). If neither is specified, defaults to 1 (serial execution).</p>
<p>When greater than 1, it overrides the per-hook <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.parallel</b> setting, allowing all hooks for the event to run concurrently, even if they are not individually marked as parallel.</p>
<p>Some hooks always run sequentially regardless of this flag or the <b>hook.jobs</b> config, because Git knows they cannot safely run in parallel: <b>applypatch-msg</b>, <b>pre-commit</b>, <b>prepare-commit-msg</b>, <b>commit-msg</b>, <b>post-commit</b>, <b>post-checkout</b>, and <b>push-to-checkout</b>.</p> <h2>WRAPPERS</h2>
<p><b>git</b> <b>hook</b> <b>run</b> has been designed to make it easy for tools which wrap Git to configure and execute hooks using the Git hook infrastructure. It is possible to provide arguments and stdin via the command line, as well as specifying parallel or series execution if the user has provided multiple hooks.</p>
<p>Assuming your wrapper wants to support a hook named &quot;mywrapper-start-tests&quot;, you can have your users specify their hooks like so:</p>
 <pre>[hook &quot;setup-test-dashboard&quot;]
  event = mywrapper-start-tests
  command = ~/mywrapper/setup-dashboard.py --tap</pre> <p>Then, in your <i>mywrapper</i> tool, you can invoke any users' configured hooks by running:</p>
 <pre>git hook run --allow-unknown-hook-name mywrapper-start-tests \
  # providing something to stdin
  --stdin some-tempfile-123 \
  # execute multiple hooks in parallel
  --jobs 3 \
  # plus some arguments of your own...
  -- \
  --testname bar \
  baz</pre> 
<p>Take care to name your wrapper’s hook events in a way which is unlikely to overlap with Git’s native hooks (see <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)) - a hook event named ‘mywrappertool-validate-commit` is much less likely to be added to native Git than a hook event named <b>validate-commit</b>. If Git begins to use a hook event named the same thing as your wrapper hook, it may invoke your users’ hooks in unintended and unsupported ways.</p> <h2>CONFIGURATION</h2>
<p>hook.&lt;friendly-name&gt;.command</p>
<p>The command to execute for <b>hook.</b><i>&lt;friendly-name&gt;</i>. <i>&lt;friendly-name&gt;</i> is a unique name that identifies this hook. The hook events that trigger the command are configured with <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.event</b>. The value can be an executable path or a shell oneliner. If more than one value is specified for the same <i>&lt;friendly-name&gt;</i>, only the last value parsed is used.</p>
<p>hook.&lt;friendly-name&gt;.event</p>
<p>The hook events that trigger <b>hook.</b><i>&lt;friendly-name&gt;</i>. The value is the name of a hook event, like &quot;pre-commit&quot; or &quot;update&quot;. (See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for a complete list of hook events.) On the specified event, the associated <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.command</b> is executed. This is a multi-valued key. To run <b>hook.</b><i>&lt;friendly-name&gt;</i> on multiple events, specify the key more than once. An empty value resets the list of events, clearing any previously defined events for <b>hook.</b><i>&lt;friendly-name&gt;</i>.</p><p>The <i>&lt;friendly-name&gt;</i> must not be the same as a known hook event name (e.g. do not use <b>hook.pre-commit.event</b>). Using a known event name as a friendly-name is a fatal error because it creates an ambiguity with <b>hook.</b><i>&lt;event&gt;</i><b>.enabled</b> and <b>hook.</b><i>&lt;event&gt;</i><b>.jobs</b>. For unknown event names, a warning is issued when <i>&lt;friendly-name&gt;</i> matches the event value.</p> <p>hook.&lt;friendly-name&gt;.enabled</p>
<p>Whether the hook <b>hook.</b><i>&lt;friendly-name&gt;</i> is enabled. Defaults to <b>true</b>. Set to <b>false</b> to disable the hook without removing its configuration. This is particularly useful when a hook is defined in a system or global config file and needs to be disabled for a specific repository.</p>
<p>hook.&lt;friendly-name&gt;.parallel</p>
<p>Whether the hook <b>hook.</b><i>&lt;friendly-name&gt;</i> may run in parallel with other hooks for the same event. Defaults to <b>false</b>. Set to <b>true</b> only when the hook script is safe to run concurrently with other hooks for the same event. If any hook for an event does not have this set to <b>true</b>, all hooks for that event run sequentially regardless of <b>hook.jobs</b>. Only configured (named) hooks need to declare this. Traditional hooks found in the hooks directory do not need to, and run in parallel when the effective job count is greater than 1.</p>
<p>hook.&lt;event&gt;.enabled</p>
<p>Switch to enable or disable all hooks for the <i>&lt;event&gt;</i> hook event. When set to <b>false</b>, no hooks fire for that event, regardless of any per-hook <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.enabled</b> settings. Defaults to <b>true</b>.</p><p>Note on naming: <i>&lt;event&gt;</i> must be the event name (e.g. <b>pre-commit</b>), not a hook friendly-name. Since using a known event name as a friendly-name is disallowed (see <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.event</b> above), there is no ambiguity between event-level and per-hook <b>.enabled</b> settings for known events. For unknown events, if a friendly-name matches the event name despite the warning, <b>.enabled</b> is treated as per-hook only.</p> <p>hook.&lt;event&gt;.jobs</p>
<p>Specifies how many hooks can be run simultaneously for the <i>&lt;event&gt;</i> hook event (e.g. <b>hook.post-receive.jobs</b> <b>=</b> <b>4</b>). Overrides <b>hook.jobs</b> for this specific event. The same parallelism restrictions apply: this setting has no effect unless all configured hooks for the event have <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.parallel</b> set to <b>true</b>. Set to <b>-1</b> to use the number of available CPU cores. Must be a positive integer or <b>-1</b>; zero is rejected with a warning.</p><p>Note on naming: although this key resembles <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.*</b> (a per-hook setting), <i>&lt;event&gt;</i> must be the event name, not a hook friendly name. The key component is stored literally and looked up by event name at runtime with no translation between the two namespaces. A key like <b>hook.my-hook.jobs</b> is stored under &quot;my-hook&quot; but the lookup at runtime uses the event name (e.g. &quot;post-receive&quot;), so <b>hook.my-hook.jobs</b> is silently ignored even when <b>my-hook</b> is registered for that event. Use <b>hook.post-receive.jobs</b> or any other valid event name when setting <b>hook.</b><i>&lt;event&gt;</i><b>.jobs</b>.</p> <p>hook.jobs</p>
<p>Specifies how many hooks can be run simultaneously during parallelized hook execution. If unspecified, defaults to 1 (serial execution). Set to <b>-1</b> to use the number of available CPU cores. Can be overridden on a per-event basis with <b>hook.</b><i>&lt;event&gt;</i><b>.jobs</b>. Some hooks always run sequentially regardless of this setting because they operate on shared data and cannot safely be parallelized:</p><p><b>applypatch-msg</b>, <b>prepare-commit-msg</b>, <b>commit-msg</b></p>
<p>Receive a commit message file and may rewrite it in place.</p>
<p><b>pre-commit</b>, <b>post-checkout</b>, <b>push-to-checkout</b>, <b>post-commit</b></p>
<p>Access the working tree, index, or repository state.</p>
<p>This setting has no effect unless all configured hooks for the event have <b>hook.</b><i>&lt;friendly-name&gt;</i><b>.parallel</b> set to <b>true</b>.</p>
<p>For <b>pre-push</b> hooks, which normally keep stdout and stderr separate, setting this to a value greater than 1 (or passing <b>-j</b>) will merge stdout into stderr to allow correct de-interleaving of parallel output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

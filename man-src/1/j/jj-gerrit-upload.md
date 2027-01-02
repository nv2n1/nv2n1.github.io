---
title: "jj-gerrit-upload(1)"
name: "jj-gerrit-upload"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jj-gerrit-upload/"
description: "jj-gerrit-upload – Upload changes to Gerrit for code review, or update existing changes"
---

<p>jj-gerrit-upload – Upload changes to Gerrit for code review, or update existing changes</p> <h2>SYNOPSIS</h2>
<pre><code>jj gerrit upload [-r|--revision] [-R|--repository] [-b|--remote-branch] [--ignore-working-copy] [--no-integrate-operation] [--remote] [--ignore-immutable] [-n|--dry-run] [--at-operation] [--reviewer] [--cc] [--debug] [--color] [-l|--label] [--quiet] [--topic] [--hashtag] [--no-pager] [--config] [-m|--message] [--config-file] [--edit] [--wip] [--ready] [--private] [--remove-private] [--publish-comments] [--no-publish-comments] [--notify] [--submit] [--skip-validation] [--merged] [--ignore-attention-set] [--deadline] [--custom] [-o|--option] [--trace] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Upload changes to Gerrit for code review, or update existing changes.</p>
<p>Uploading in a set of revisions to Gerrit creates a single &quot;change&quot; for each revision included in the revset. These changes are then available for review on your Gerrit instance.</p>
<p>Note: The Gerrit commit Id may not match that of your local commit Id, since we add a `Change-Id` footer to the commit message if one does not already exist. This ID is based off the jj Change-Id, but is not the same.</p>
<p>If a change already exists for a given revision (i.e. it contains the same `Change-Id`), this command will update the contents of the existing change to match.</p>
<p>Note: this command takes 1-or-more revsets arguments, each of which can resolve to multiple revisions; so you may post trees or ranges of commits to Gerrit for review all at once.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--revision</b> <i>&lt;REVSETS&gt;</i></dt> 
<dd>The revset, selecting which revisions are sent in to Gerrit <p>This can be any arbitrary set of commits. Note that when you push a commit at the head of a stack, all ancestors are pushed too. This means that `jj gerrit upload -r foo` is equivalent to `jj gerrit upload -r 'mutable()::foo`.</p> <p>If this is not provided, it will check whether @ has a description. * If it does, it will upload @ * Otherwise, it will upload @-</p> </dd> 
<dt><b>-b</b>, <b>--remote-branch</b> <i>&lt;REMOTE_BRANCH&gt;</i></dt> 
<dd>The location where your changes are intended to land <p>This should be a branch on the remote. Can be configured with the `gerrit.default-remote-branch` repository option.</p> </dd> 
<dt><b>--remote</b> <i>&lt;REMOTE&gt;</i></dt> 
<dd>The Gerrit remote to push to <p>Can be configured with the `gerrit.default-remote` repository option as well. This is typically a full SSH URL for your Gerrit instance.</p> </dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Do not actually push the changes to Gerrit</dd> 
<dt><b>--reviewer</b> <i>&lt;REVIEWER&gt;</i></dt> 
<dd>Add these emails as a reviewer (can be repeated)</dd> 
<dt><b>--cc</b> <i>&lt;CC&gt;</i></dt> 
<dd>CC these emails on the change (can be repeated)</dd> 
<dt><b>-l</b>, <b>--label</b> <i>&lt;LABEL&gt;</i></dt> 
<dd>Add the following labels configured by Gerrit (can be repeated) <p>Gerrit silently ignores labels not present on your gerrit host. Defaults to +1 if no value is set. Eg. --label=Commit-Queue will set the Commit-Queue label to +1. Eg. --label=Commit-Queue+2 will set it to +2.</p> </dd> 
<dt><b>--topic</b> <i>&lt;TOPIC&gt;</i></dt> 
<dd>Applies a topic to the change <p>See https://gerrit-review.googlesource.com/Documentation/intro-user.html#topics. Changes can be grouped by topic, and Gerrit can be configured to submit all changes in a topic together in a single click.</p> </dd> 
<dt><b>--hashtag</b> <i>&lt;HASHTAG&gt;</i></dt> 
<dd>Applies a hashtag to the change (can be repeated) <p>See https://gerrit-review.googlesource.com/Documentation/intro-user.html#hashtags. Hashtags are freeform strings associated with a change, like on social media platforms. Similar to topics, hashtags can be used to group related changes together, and to search using the hashtag: operator. Unlike topics, a change can have multiple hashtags, and they are only used for informational grouping. Changes with the same hashtags are not necessarily submitted together.</p> </dd> 
<dt><b>-m</b>, <b>--message</b> <i>&lt;MESSAGE&gt;</i></dt> 
<dd>A patch set description for the new patch set</dd> 
<dt><b>--edit</b></dt> 
<dd>Push the change as a change edit <p>To push a change edit the underlying change need to already exist on the gerrit server. Change edits don't immediately create a new patchset, but need to be published from the web UI first. There can only be one edit for each change. Pushing a new change edit will replace the previous one.</p> </dd> 
<dt><b>--wip</b></dt> 
<dd>Marks the change as WIP (work in progress) <p>See https://gerrit-review.googlesource.com/Documentation/intro-user.html#wip.</p> </dd> 
<dt><b>--ready</b></dt> 
<dd>Unmarks the change as WIP (work in progress)</dd> 
<dt><b>--private</b></dt> 
<dd>Marks the change as private <p>See https://gerrit-review.googlesource.com/Documentation/intro-user.html#private-changes.</p> </dd> 
<dt><b>--remove-private</b></dt> 
<dd>Unmarks the change as private</dd> 
<dt><b>--publish-comments</b></dt> 
<dd>Publishes any draft comments for the given change</dd> 
<dt><b>--no-publish-comments</b></dt> 
<dd>Disables publishing of any draft comments for the given change <p>This is only useful if the user has configured Gerrit to publish comments by default.</p> </dd> 
<dt><b>--notify</b> <i>&lt;NOTIFY&gt;</i></dt> 
<dd>Who to email notifications to (defaults to all) <p><i>Possible values:</i></p> </dd>
</dl> <ul> <li>none: No emails</li> <li>owner: Only the change owner is notified</li> <li>owner-reviewers: Only the change owner and reviewers will be notified</li> <li>all: All relevant users, including owner, reviewers, cc'd, users that have starred the change, and users who have configured a watch on files in the change</li>
</ul> <dl> 
<dt><b>--submit</b></dt> 
<dd>Directly submit the changes, bypassing code review</dd> 
<dt><b>--skip-validation</b></dt> 
<dd>When --submit is provided, skip performing validations</dd> 
<dt><b>--merged</b></dt> 
<dd>Create a new change, even if the change has already been merged</dd> 
<dt><b>--ignore-attention-set</b></dt> 
<dd>Do not modify the attention set upon uploading</dd> 
<dt><b>--deadline</b> <i>&lt;DEADLINE&gt;</i></dt> 
<dd>The deadline after which the push should be aborted</dd> 
<dt><b>--custom</b> <i>&lt;CUSTOM&gt;</i></dt> 
<dd>Send the following custom keyed values to Gerrit (can be repeated) <p>See https://gerrit-review.googlesource.com/Documentation/user-upload.html#custom_keyed_values</p> </dd> 
<dt><b>-o</b>, <b>--option</b> <i>&lt;OPTION&gt;</i></dt> 
<dd>Send a `git push -o` option (can be repeated)</dd> 
<dt><b>--trace</b> <i>&lt;TRACE&gt;</i></dt> 
<dd>For debugging Gerrit <p>See https://gerrit-review.googlesource.com/Documentation/user-upload.html#trace</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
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

---

title: "git-review(1)"
name: "git-review"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-review/"
description: "git-review – Submit changes to Gerrit for review"
---

<p><code>git-review</code> – Submit changes to Gerrit for review</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-uv</code>] <code>-d</code> <var>change</var> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-uv</code>] <code>-x</code> <var>change</var> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-uv</code>] <code>-N</code> <var>change</var> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-uv</code>] <code>-X</code> <var>change</var> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-uv</code>] <code>-m</code> <var>change-ps-range</var> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-r</code> <var>remote</var>] [<code>-fnuv</code>] <code>-s</code> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td>[<code>-fnuvDRT</code>] [<code>-r</code> <var>remote</var>] [<code>-t</code> <var>topic</var>] [<code>--reviewers</code> <var>reviewer ...</var>] [<code>--notify</code> <var>type</var>] [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td><code>-l</code> [<var>branch</var>]</td> </tr>
</table><table> <tr> <td><code>git-review</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>git-review</code> automates and streamlines some of the tasks involved with submitting local changes to a Gerrit server for review. It is designed to make it easier to comprehend Gerrit, especially for users that have recently switched to Git from another version control system.</p>
<p><var>change</var> can be <var>changeNumber</var> as obtained using <code>--list</code> option, or it can be <var>changeNumber,patchsetNumber</var> for fetching exact patchset from the change. In that case local branch name will have a -patch[patchsetNumber] suffix.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-d</code> <var>change</var>, <code>--download=</code><var>change</var></dt> 
<dd>Download <var>change</var> from Gerrit into a local branch. The branch will be named after the change number. If the local branch already exists, it will attempt to update with the latest patchset for this change.</dd> 
<dt><code>-x</code> <var>change</var>, <code>--cherrypick=</code><var>change</var></dt> 
<dd>Apply <var>change</var> from Gerrit and commit into the current local branch (&quot;cherry pick&quot;). No additional branch is created. <p>This makes it possible to review a change without creating a local branch for it. On the other hand, be aware: if you are not careful, this can easily result in additional patchsets for dependent changes. Also, if the current branch is different enough, the change may not apply at all or produce merge conflicts that need to be resolved by hand.</p> </dd> 
<dt><code>-N</code> <var>change</var>, <code>--cherrypickonly=</code><var>change</var></dt> 
<dd>Apply <var>change</var> from Gerrit into the current working directory, add it to the staging area (&quot;git index&quot;), but do not commit it. <p>This makes it possible to review a change without creating a local commit for it. Useful if you want to merge several commits into one that will be submitted for review.</p> <p>If the current branch is different enough, the change may not apply at all or produce merge conflicts that need to be resolved by hand.</p> </dd> 
<dt><code>-X</code> <var>change</var>, <code>--cherrypickindicate=</code><var>change</var></dt> 
<dd>Apply <var>change</var> from Gerrit and commit into the current local branch (&quot;cherry pick&quot;), indicating which commit this change was cherry-picked from. <p>This makes it possible to re-review a change for a different branch without creating a local branch for it.</p> <p>If the current branch is different enough, the change may not apply at all or produce merge conflicts that need to be resolved by hand.</p> </dd> 
<dt><code>-i</code>, <code>--new-changeid</code></dt> 
<dd>Force the git-review to generate a new Change-Id, even if one already exists in the changelog.</dd> 
<dt><code>-m</code> <var>change-ps-range</var>, <code>--compare=</code><var>change-ps-range</var></dt> 
<dd>Download the specified patchsets for <var>change</var> from Gerrit, rebase both on master and display differences (git-diff). <p><var>change-ps-range</var> can be specified as <var>changeNumber,</var><var>oldPatchSetNumber</var>[<var>-newPatchSetNumber</var>]</p> <p><var>oldPatchSetNumber</var> is mandatory, and if <var>newPatchSetNumber</var> is not specified, the latest patchset will be used.</p> <p>This makes it possible to easily compare what has changed from last time you reviewed the proposed change.</p> <p>If the master branch is different enough, the rebase can produce merge conflicts. If that happens rebasing will be aborted and diff displayed for not-rebased branches. You can also use <var>--no-rebase</var> (<var>-R</var>) to always skip the test rebase or <var>--keep-rebase</var> (<var>-K</var>) to keep the incomplete state rather than having it automatically aborted.</p> </dd> 
<dt><code>-f</code>, <code>--finish</code></dt> 
<dd>Close down the local branch and switch back to the target branch on successful submission.</dd> 
<dt><code>-F</code>, <code>--force-rebase</code></dt> 
<dd>Force a rebase before doing anything else, even if not otherwise needed. Unlike the normal test rebase, this rebase will be kept. Use if you know you want to push a commit automatically rebased onto the current state of the target branch. This is discouraged if amending an existing change, since it creates unnecessary additional differences from the previous revision and so makes things harder for reviewers of your changes.</dd> 
<dt><code>-n</code>, <code>--dry-run</code></dt> 
<dd>Don't actually perform any commands that have direct effects. Print them instead.</dd> 
<dt><code>-r</code> <var>remote</var>, <code>--remote=</code><var>remote</var></dt> 
<dd>Git remote to use for Gerrit.</dd> 
<dt><code>--remote-hook</code></dt> 
<dd>When installing the commit-msg hook, fetch it from the remote rather than using the built-in version.</dd> 
<dt><code>-s</code>, <code>--setup</code></dt> 
<dd>Just run the repo setup commands but don't submit anything.</dd> 
<dt><code>-t</code> <var>topic</var>, <code>--topic=</code><var>topic</var></dt> 
<dd>Sets the target topic for this change on the Gerrit server.</dd> 
<dt><code>-T</code>, <code>--no-topic</code></dt> 
<dd>Submit review without topic (the default).</dd> 
<dt><code>--hashtags=</code><var>taglist</var></dt> 
<dd>Comma-separated list of hashtag strings for this change, no spaces allowed.</dd> 
<dt><code>--message=</code><var>message</var></dt> 
<dd>Optional quoted message to include with the patchset.</dd> 
<dt><code>-p</code>, <code>--private</code></dt> 
<dd>Send patch as a private patch ready for review. Gerrit versions &gt;= 2.15</dd> 
<dt><code>-P</code>, <code>--remove-private</code></dt> 
<dd>Send patch which already in private state to normal patch. Gerrit versions &gt;= 2.15</dd> 
<dt><code>-w</code>, <code>--wip</code>, <code>--work-in-progress</code></dt> 
<dd>Send patch as work in progress for Gerrit versions &gt;= 2.15</dd> 
<dt><code>-W</code>, <code>--ready</code></dt> 
<dd>Send patch that is already work in progress as ready for review. Gerrit versions &gt;= 2.15</dd> 
<dt><code>--cc</code> <var>reviewer ...</var></dt> 
<dd>Carbon copy one or more reviewers to the uploaded patchsets. Reviewers should be identifiable by Gerrit (usually use their Gerrit username or email address).</dd> 
<dt><code>--reviewers</code> <var>reviewer ...</var></dt> 
<dd>Subscribe one or more reviewers to the uploaded patchsets. Reviewers should be identifiable by Gerrit (usually use their Gerrit username or email address).</dd> 
<dt><code>--notify</code> <var>type</var></dt> 
<dd>Control to whom email notifications are sent. Possible values are NONE, OWNER, OWNER_REVIEWERS, ALL (the last one is the default).</dd> 
<dt><code>-u</code>, <code>--update</code></dt> 
<dd>Skip cached local copies and force updates from network resources.</dd> 
<dt><code>-l</code>, <code>--list</code></dt> 
<dd>List the available reviews on the Gerrit server for this project.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Indicate that you do, in fact, understand if you are submitting more than one patch.</dd> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Turns on more verbose output.</dd> 
<dt><code>-R</code>, <code>--no-rebase</code></dt> 
<dd>Don't test for possible merge conflicts with the target branch before pushing. If the test rebase detects no merge conflicts then the rebase is undone and your previous state is pushed. If merge conflicts are detected git-review exits with the rebase in progress allowing you to address it manually. By default git-review will never push the results of a rebase without your explicit involvement. <p>Use the this option to skip the merge conflict test, allowing you to push merge conflicts.</p> <p>Also can be used for <code>--compare</code> to skip automatic rebase of fetched reviews.</p> </dd> 
<dt><code>-K</code>, <code>--keep-rebase</code></dt> 
<dd>If the test rebase before pushing fails, keep the incomplete rebase state in the worktree rather than automatically aborting it to clean up.</dd> 
<dt><code>--no-thin</code></dt> 
<dd>Disable thin pushes when pushing to Gerrit. This should only be used if you are currently experiencing unpack failures due to missing trees. It should not be required in typical day to day use.</dd> 
<dt><code>--color</code> <var>always|never|auto</var></dt> 
<dd>Enable or disable a color output. Default is &quot;auto&quot;.</dd> 
<dt><code>--no-color</code></dt> 
<dd>Same thing as --color=never.</dd> 
<dt><code>--no-custom-script</code></dt> 
<dd>Do not run scripts, installed as hooks/{action}-review, where action is one of &quot;pre&quot; or &quot;post&quot;.</dd> 
<dt><code>--track</code></dt> 
<dd>Choose the branch to submit the change against (and, if rebasing, to rebase against) from the branch being tracked (if a branch is being tracked), and set the tracking branch when downloading a change to point to the remote and branch against which patches should be submitted. See gitreview.track configuration.</dd> 
<dt><code>--no-track</code></dt> 
<dd>Ignore any branch being tracked by the current branch, overriding gitreview.track. This option is implied by providing a specific branch name on the command line.</dd> 
<dt><code>--use-pushurl</code></dt> 
<dd>Use the pushurl option for the origin remote rather than conventional separate Gerrit remotes.</dd> 
<dt><code>--license</code></dt> 
<dd>Print the license text and exit.</dd> 
<dt><code>--version</code></dt> 
<dd>Print the version number and exit.</dd> 
<dt><code>--help</code></dt> 
<dd>Print the short help message and exit.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>This utility can be configured by adding entries to Git configuration.</p>
<p>The following configuration keys are supported:</p>
<dl> 
<dt>gitreview.username</dt> 
<dd>Default username used to access the repository. If not specified in the Git configuration, Git remote or .gitreview file, the user will be prompted to specify the username. <p>Example entry in the .gitconfig file:</p> <pre>[gitreview]
username=<i>mygerrituser</i></pre> </dd> 
<dt>gitreview.scheme</dt> 
<dd>This setting determines the default scheme (ssh/http/https) of gerrit remote</dd> 
<dt>gitreview.host</dt> 
<dd>This setting determines the default hostname of gerrit remote</dd> 
<dt>gitreview.port</dt> 
<dd>This setting determines the default port of gerrit remote</dd> 
<dt>gitreview.project</dt> 
<dd>This setting determines the default name of gerrit git repo</dd> 
<dt>gitreview.remote</dt> 
<dd>This setting determines the default name to use for gerrit remote</dd> 
<dt>gitreview.branch</dt> 
<dd>This setting determines the default branch</dd> 
<dt>gitreview.notopic</dt> 
<dd>Set to true to never submit with a default topic (deprecated). This is the default behavior and this option has no effect. It is kept for backwards compatability and may be removed in a future version of git-review.</dd> 
<dt>gitreview.track</dt> 
<dd>Determines whether to prefer the currently-tracked branch (if any) and the branch against which the changeset was submitted to Gerrit (if there is exactly one such branch) to the defaultremote and defaultbranch for submitting and rebasing against. If the local topic branch is tracking a remote branch, the remote and branch that the local topic branch is tracking should be used for submit and rebase operations, rather than the defaultremote and defaultbranch. <p>When downloading a patch, creates the local branch to track the appropriate remote and branch in order to choose that branch by default when submitting modifications to that changeset.</p> <p>A value of 'true' or 'false' should be specified.</p> <dl> 
<dt>true</dt> 
<dd>Do prefer the currently-tracked branch (if any) - equivalent to setting <code>--track</code> when submitting changes.</dd> 
<dt>false</dt> 
<dd>Ignore tracking branches - equivalent to setting <code>--no-track</code> (the default) or providing an explicit branch name when submitting changes. This is the default value unless overridden by .gitreview file, and is implied by providing a specific branch name on the command line.</dd> </dl> </dd> 
<dt>gitreview.usepushurl</dt> 
<dd>This setting determines whether to use a separate Git remote for the Gerrit connection, or to set 'pushurl' on the remote 'origin'. <p>A value of 'true' or 'false' should be specified.</p> <dl> 
<dt>false</dt> 
<dd>Do not use 'pushurl' and instead use a separate remote.</dd> 
<dt>true</dt> 
<dd>Use 'pushurl' for interacting with Gerrit.</dd> </dl> </dd> 
<dt>gitreview.rebase</dt> 
<dd>This setting determines whether changes submitted will be rebased to the newest state of the branch. <p>A value of 'true' or 'false' should be specified.</p> <dl> 
<dt>false</dt> 
<dd>Do not rebase changes on submit - equivalent to setting <code>-R</code> when submitting changes.</dd> 
<dt>true</dt> 
<dd>Do rebase changes on submit. This is the default value unless overridden by .gitreview file.</dd> </dl> <p>This setting takes precedence over repository-specific configuration in the .gitreview file.</p> </dd> 
<dt>gitreview.branchauthor</dt> 
<dd>This setting changes the look of the author part when naming the local branch of a downloaded change. Value must be one of &quot;name&quot;, &quot;email&quot;, or &quot;username&quot;. Default is &quot;name&quot;. See also the <code>--download</code> option.</dd>
</dl>
<dl> 
<dt>color.review</dt> 
<dd>Whether to use ANSI escape sequences to add color to the output displayed by this command. Default value is determined by color.ui. <dl> 
<dt>auto or true</dt> 
<dd>If you want output to use color when written to the terminal (default with Git 1.8.4 and newer).</dd> 
<dt>always</dt> 
<dd>If you want all output to use color</dd> 
<dt>never or false</dt> 
<dd>If you wish not to use color for any output. (default with Git older than 1.8.4)</dd> </dl> </dd>
</dl>
<p><code>git-review</code> will query git credential system for Gerrit user/password when authentication failed over http(s). Unlike git, <code>git-review</code> does not persist Gerrit user/password in git credential system for security purposes and git credential system configuration stays under user responsibility.</p> <h2>FILES</h2>
<p>To use <code>git-review</code> with your project, it is recommended that you create a file at the root of the repository named .gitreview and place information about your Gerrit installation in it. The format is similar to the Windows .ini file format:</p> <pre>[gerrit]
host=<i>hostname</i>
port=<i>TCP port number of gerrit</i>
project=<i>project name</i>
defaultbranch=<i>branch to work on</i></pre> <p>It is also possible to specify optional default name for the Git remote using the <code>defaultremote</code> configuration parameter.</p>
<p>Setting <code>defaultrebase</code> to zero will make <code>git-review</code> not to rebase changes by default (same as the <code>-R</code> command line option)</p> <pre>[gerrit]
scheme=ssh
host=review.example.com
port=29418
project=department/project.git
defaultbranch=master
defaultremote=review
defaultrebase=0
track=0</pre> <p>When the same option is provided through FILES and CONFIGURATION, the CONFIGURATION value wins.</p> <h2>DIAGNOSTICS</h2>
<p>Normally, exit status is 0 if executed successfully. Exit status 1 indicates general error, sometimes more specific error codes are available:</p>
<dl> 
<dt>2</dt> 
<dd>Gerrit <var>commit-msg</var> hook could not be successfully installed.</dd> 
<dt>3</dt> 
<dd>Could not parse malformed argument value or user input.</dd> 
<dt>32</dt> 
<dd>Cannot fetch list of open changesets from Gerrit.</dd> 
<dt>33</dt> 
<dd>Cannot parse list of open changesets received from Gerrit.</dd> 
<dt>34</dt> 
<dd>Cannot query information about changesets.</dd> 
<dt>35</dt> 
<dd>Cannot fetch information about the changeset to be downloaded.</dd> 
<dt>36</dt> 
<dd>Changeset not found.</dd> 
<dt>37</dt> 
<dd>Particular patchset cannot be fetched from the remote git repository.</dd> 
<dt>38</dt> 
<dd>Specified patchset number not found in the changeset.</dd> 
<dt>39</dt> 
<dd>Invalid patchsets for comparison.</dd> 
<dt>40</dt> 
<dd>Connection to Gerrit was closed.</dd> 
<dt>64</dt> 
<dd>Cannot checkout downloaded patchset into the new branch.</dd> 
<dt>65</dt> 
<dd>Cannot checkout downloaded patchset into existing branch.</dd> 
<dt>66</dt> 
<dd>Cannot hard reset working directory and git index after download.</dd> 
<dt>67</dt> 
<dd>Cannot switch to some other branch when trying to finish the current branch.</dd> 
<dt>68</dt> 
<dd>Cannot delete current branch.</dd> 
<dt>69</dt> 
<dd>Requested patchset cannot be fully applied to the current branch. This exit status will be returned when there are merge conflicts with the current branch. Possible reasons include an attempt to apply patchset from the different branch or code. This exit status will also be returned if the patchset is already applied to the current branch.</dd> 
<dt>70</dt> 
<dd>Cannot determine top level Git directory or .git subdirectory path.</dd> 
<dt>101</dt> 
<dd>Unauthorized (401) http request done by git-review.</dd> 
<dt>104</dt> 
<dd>Not Found (404) http request done by git-review.</dd>
</dl>
<p>Exit status larger than 31 indicates problem with communication with Gerrit or remote Git repository, exit status larger than 63 means there was a problem with a local repository or a working copy.</p>
<p>Exit status larger than or equal to 128 means internal error in running the &quot;git&quot; command.</p> <h2>EXAMPLES</h2>
<p>To fetch a remote change number 3004:</p> <pre>$ git-review -d 3004
Downloading refs/changes/04/3004/1 from gerrit into
review/3004
Switched to branch 'review/3004
$ git branch
  master
* review/3004</pre> <p>To fetch a remote patchset number 5 from change number 3004:</p> <pre>$ git-review -d 3004,5
Downloading refs/changes/04/3004/5 from gerrit into
review/3004-patch5
Switched to branch 'review/3004-patch5
$ git branch
  master
* review/3004-patch5</pre> <p>To send a change for review and delete local branch afterwards:</p> <pre>$ git-review -f
remote: Resolving deltas:   0% (0/8)
To ssh://username@review.example.com/department/project.git
 * [new branch]      HEAD -&gt; refs/for/master
Switched to branch 'master'
Deleted branch 'review/somenumber'
$ git branch
* master</pre> <p>An example .gitreview configuration file for a project department/project hosted on <code>review.example.com</code> port <code>29418</code> in the branch <code>master</code> :</p> <pre>[gerrit]
host=review.example.com
port=29418
project=department/project.git
defaultbranch=master</pre> <h2>BUGS</h2>
<p>Bug reports can be submitted to <a href="https://storyboard.openstack.org/#!/project/opendev/git-review">https://storyboard.openstack.org/#!/project/opendev/git-review</a></p> <h2>AUTHORS</h2>
<p><code>git-review</code> is maintained by OpenDev Contributors</p>
<p>This manpage has been enhanced by: <br/> Antoine Musso ⟨hashar@free.fr⟩ <br/> Jeremy Stanley ⟨fungi@yuggoth.org⟩ <br/> Marcin Cieslak ⟨saper@saper.info⟩ <br/> Pavel Sedlák ⟨psedlak@redhat.com⟩</p>

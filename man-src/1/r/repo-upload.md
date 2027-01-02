---
title: "repo-upload(1)"
name: "repo-upload"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repo-upload/"
description: "repo – repo upload – manual page for repo upload"
---

<p>repo – repo upload - manual page for repo upload</p> <h2>SYNOPSIS</h2>
<pre><code>repo upload [--re --cc] [&lt;project&gt;]...</code></pre><h2>DESCRIPTION</h2>
<p>Summary</p>
<p>Upload changes for code review</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-j</b> JOBS, <b>--jobs</b>=<i>JOBS</i></dt> 
<dd>number of jobs to run in parallel (default: based on number of CPU cores)</dd> 
<dt><b>-t</b>, <b>--topic-branch</b></dt> 
<dd>set the topic to the local branch name</dd> 
<dt><b>--topic</b>=<i>TOPIC</i></dt> 
<dd>set topic for the change</dd> 
<dt><b>--hashtag</b>=<i>HASHTAGS</i>, <b>--ht</b>=<i>HASHTAGS</i></dt> 
<dd>add hashtags (comma delimited) to the review</dd> 
<dt><b>--hashtag-branch</b>, <b>--htb</b></dt> 
<dd>add local branch name as a hashtag</dd> 
<dt><b>-l</b> LABELS, <b>--label</b>=<i>LABELS</i></dt> 
<dd>add a label when uploading</dd> 
<dt><b>--pd</b>=<i>PATCHSET_DESCRIPTION</i>, <b>--patchset-description</b>=<i>PATCHSET_DESCRIPTION</i></dt> 
<dd>description for patchset</dd> 
<dt><b>--re</b>=<i>REVIEWERS</i>, <b>--reviewers</b>=<i>REVIEWERS</i></dt> 
<dd>request reviews from these people</dd> 
<dt><b>--cc</b>=<i>CC</i></dt> 
<dd>also send email to these email addresses</dd> 
<dt><b>--br</b>=<i>BRANCH</i>, <b>--branch</b>=<i>BRANCH</i></dt> 
<dd>(local) branch to upload</dd> 
<dt><b>-c</b>, <b>--current-branch</b></dt> 
<dd>upload current git branch</dd> 
<dt><b>--no-current-branch</b></dt> 
<dd>upload all git branches</dd> 
<dt><b>--ne</b>, <b>--no-emails</b></dt> 
<dd>do not send e-mails on upload</dd> 
<dt><b>-p</b>, <b>--private</b></dt> 
<dd>upload as a private change (deprecated; use <b>--wip</b>)</dd> 
<dt><b>-w</b>, <b>--wip</b></dt> 
<dd>upload as a work-in-progress change</dd> 
<dt><b>-r</b>, <b>--ready</b></dt> 
<dd>mark change as ready (clears work-in-progress setting)</dd> 
<dt><b>-o</b> PUSH_OPTIONS, <b>--push-option</b>=<i>PUSH_OPTIONS</i></dt> 
<dd>additional push options to transmit</dd> 
<dt><b>-D</b> BRANCH, <b>--destination</b>=<i>BRANCH</i>, <b>--dest</b>=<i>BRANCH</i></dt> 
<dd>submit for review on this target branch</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>do everything except actually upload the CL</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>answer yes to all safe prompts</dd> 
<dt><b>--ignore-untracked-files</b></dt> 
<dd>ignore untracked files in the working copy</dd> 
<dt><b>--no-ignore-untracked-files</b></dt> 
<dd>always ask about untracked files in the working copy</dd> 
<dt><b>--no-cert-checks</b></dt> 
<dd>disable verifying ssl certs (unsafe)</dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show all output</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>only show errors</dd>
</dl> <h3>Multi-manifest options:</h3>
<dl> 
<dt><b>--outer-manifest</b></dt> 
<dd>operate starting at the outermost manifest</dd> 
<dt><b>--no-outer-manifest</b></dt> 
<dd>do not operate on outer manifests</dd> 
<dt><b>--this-manifest-only</b></dt> 
<dd>only operate on this (sub)manifest</dd> 
<dt><b>--no-this-manifest-only</b>, <b>--all-manifests</b></dt> 
<dd>operate on this manifest and its submanifests</dd>
</dl> <h3>pre-upload hooks:</h3>
<dl> 
<dt><b>--no-verify</b></dt> 
<dd>Do not run the pre-upload hook.</dd> 
<dt><b>--verify</b></dt> 
<dd>Run the pre-upload hook without prompting.</dd> 
<dt><b>--ignore-hooks</b></dt> 
<dd>Do not abort if pre-upload hooks fail.</dd>
</dl>
<p>Run `repo help upload` to view the detailed manual.</p> <h2>DETAILS</h2>
<p>The 'repo upload' command is used to send changes to the Gerrit Code Review system. It searches for topic branches in local projects that have not yet been published for review. If multiple topic branches are found, 'repo upload' opens an editor to allow the user to select which branches to upload.</p>
<p>'repo upload' searches for uploadable changes in all projects listed at the command line. Projects can be specified either by name, or by a relative or absolute path to the project's local directory. If no projects are specified, 'repo upload' will search for uploadable changes in all projects listed in the manifest.</p>
<p>If the <b>--reviewers</b> or <b>--cc</b> options are passed, those emails are added to the respective list of users, and emails are sent to any new users. Users passed as <b>--reviewers</b> must already be registered with the code review system, or the upload will fail.</p>
<p>While most normal Gerrit options have dedicated command line options, direct access to the Gerit options is available via <b>--push-options</b>. This is useful when Gerrit has newer functionality that repo upload doesn't yet support, or doesn't have plans to support. See the Push Options documentation for more details: https://gerrit-review.googlesource.com/Documentation/user-upload.html#push_options</p>
<p>Configuration</p>
<p>review.URL.autoupload:</p>
<p>To disable the &quot;Upload ... (y/N)?&quot; prompt, you can set a per-project or global Git configuration option. If review.URL.autoupload is set to &quot;true&quot; then repo will assume you always answer &quot;y&quot; at the prompt, and will not prompt you further. If it is set to &quot;false&quot; then repo will assume you always answer &quot;n&quot;, and will abort.</p>
<p>review.URL.autoreviewer:</p>
<p>To automatically append a user or mailing list to reviews, you can set a per-project or global Git option to do so.</p>
<p>review.URL.autocopy:</p>
<p>To automatically copy a user or mailing list to all uploaded reviews, you can set a per-project or global Git option to do so. Specifically, review.URL.autocopy can be set to a comma separated list of reviewers who you always want copied on all uploads with a non-empty <b>--re</b> argument.</p>
<p>review.URL.username:</p>
<p>Override the username used to connect to Gerrit Code Review. By default the local part of the email address is used.</p>
<p>The URL must match the review URL listed in the manifest XML file, or in the .git/config within the project. For example:</p>
<dl> 
 
<dd>[remote &quot;origin&quot;]</dd> 
 
<dd>url = git://git.example.com/project.git review = http://review.example.com/</dd> 
 
<dd>[review &quot;http://review.example.com/&quot;]</dd> 
 
<dd>autoupload = true autocopy = johndoe@company.com,my-team-alias@company.com</dd>
</dl>
<p>review.URL.uploadtopic:</p>
<p>To add a topic branch whenever uploading a commit, you can set a per-project or global Git option to do so. If review.URL.uploadtopic is set to &quot;true&quot; then repo will assume you always want the equivalent of the <b>-t</b> option to the repo command. If unset or set to &quot;false&quot; then repo will make use of only the command line option.</p>
<p>review.URL.uploadhashtags:</p>
<p>To add hashtags whenever uploading a commit, you can set a per-project or global Git option to do so. The value of review.URL.uploadhashtags will be used as comma delimited hashtags like the <b>--hashtag</b> option.</p>
<p>review.URL.uploadlabels:</p>
<p>To add labels whenever uploading a commit, you can set a per-project or global Git option to do so. The value of review.URL.uploadlabels will be used as comma delimited labels like the <b>--label</b> option.</p>
<p>review.URL.uploadnotify:</p>
<p>Control e-mail notifications when uploading. https://gerrit-review.googlesource.com/Documentation/user-upload.html#notify</p>
<p>review.URL.uploadwarningthreshold:</p>
<p>Repo will warn you if you are attempting to upload a large number of commits in one or more branches. By default, the threshold is five commits. This option allows you to override the warning threshold to a different value.</p>
<p>References</p>
<p>Gerrit Code Review: https://www.gerritcodereview.com/</p>

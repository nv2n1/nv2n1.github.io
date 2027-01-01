---
title: "salsa(1)"
name: "salsa"
section: "1"
letter: "s"
url: "/docs/linux/man/1-salsa/"
description: "salsa – tool to manipulate salsa projects, repositories and group members"
---

<p>salsa – tool to manipulate salsa projects, repositories and group members</p> <h2>SYNOPSIS</h2>
<pre><code>  # salsa &lt;command&gt; &lt;parameters&gt; &lt;options&gt;
  salsa add_user developer foobar --group-id 2665
  salsa delete_user foobar --group js-team
  salsa search_groups perl-team/modules
  salsa search_projects qa/qa
  salsa search_users yadd
  salsa update_user maintainer foobar --group js-team
  salsa whoami
  salsa checkout node-mongodb --group js-team
  salsa fork --group js-team user/node-foo
  salsa last_ci_status js-team/nodejs
  salsa pipelines js-team/nodejs
  salsa mr debian/foo debian/latest
  salsa push_repo . --group js-team --kgb --irc devscripts --tagpending
  salsa update_projects node-mongodb --group js-team --disable-kgb --desc \
        --desc-pattern "Package %p"
  salsa update_safe --all --desc --desc-pattern "Debian package %p" \
        --group js-team
  salsa update_watch5 debian/devscripts
  salsa update_watch5 --group js-team --all</code></pre><h2>DESCRIPTION</h2>
<p><b>salsa</b> is designed to create and configure projects and repositories on &lt;https://salsa.debian.org&gt; as well as to manage group members.</p>
<p>A Salsa token is required, except for search* commands, and must be set in command line <i>(see below)</i>, or in your configuration file <i>(~/.devscripts)</i>:</p>

<pre>  SALSA_TOKEN=abcdefghi
</pre>
<p>or</p>

<pre>  SALSA_TOKEN=`cat ~/.token`
</pre>
<p>or</p>

<pre>  SALSA_TOKEN_FILE=~/.dpt.conf
</pre>
<p>If you choose to link another file using SALSA_TOKEN_FILE, it must contain a line with one of (no differences):</p>

<pre>  &lt;anything&gt;SALSA_PRIVATE_TOKEN=xxxx
  &lt;anything&gt;SALSA_TOKEN=xxxx
</pre>
<p>This allows for example to use <b>dpt</b>(1) configuration file (~/.dpt.conf) which contains:</p>

<pre>  DPT_SALSA_PRIVATE_TOKEN=abcdefghi
</pre> <h2>COMMANDS</h2> <h3>Managing users and groups</h3>
<dl> 
<dt><b>add_user</b></dt> 
<dd>Add a user to a group.  <pre>  salsa --group js-group add_user guest foouser
  salsa --group-id 1234 add_user guest foouser
  salsa --group-id 1234 add_user maintainer 1245
    </pre> <p>First argument is the GitLab's access levels: guest, reporter, developer, maintainer, owner.</p> </dd> 
<dt><b>delete_user</b> or <b>del_user</b></dt> 
<dd>Remove a user from a group.  <pre>  salsa --group js-team delete_user foouser
  salsa --group-id=1234 delete_user foouser
    </pre> </dd> 
<dt><b>join</b></dt> 
<dd>Request access to a group.  <pre>  salsa join js-team
  salsa join --group js-team
  salsa join --group-id 1234
    </pre> </dd> 
<dt><b>list_groups</b></dt> 
<dd>List the subgroups for current group if group is set, otherwise will do the current user.</dd> 
<dt><b>list_users</b> or <b>group</b></dt> 
<dd>List users in a subgroup. Note, this does not include inherited or invited.  <pre>  salsa --group js-team list_users
  salsa --group-id 1234 list_users
    </pre> </dd> 
<dt><b>search_groups</b></dt> 
<dd>Search for a group using given string. Shows group ID and other information.  <pre>  salsa search_groups perl-team
  salsa search_groups perl-team/modules
  salsa search_groups 2666
    </pre> </dd> 
<dt><b>search_users</b></dt> 
<dd>Search for a user using given string. Shows user ID and other information.  <pre>  salsa search_users yadd
    </pre> </dd> 
<dt><b>update_user</b></dt> 
<dd>Update a user's role in a group.  <pre>  salsa --group-id 1234 update_user guest foouser
  salsa --group js-team update_user maintainer 1245
    </pre> <p>First argument is the GitLab's access levels: guest, reporter, developer, maintainer, owner.</p> </dd> 
<dt><b>whoami</b></dt> 
<dd>Gives information on the token owner.  <pre>  salsa whoami
    </pre> </dd>
</dl> <h3>Managing projects</h3>
<p>One of &quot;--group&quot;, &quot;--group-id&quot;, &quot;--user&quot; or &quot;--user-id&quot; is required to manage projects. If both are set, salsa warns and only &quot;--user&quot;/&quot;--user-id&quot; is used. If none is given, salsa uses current user ID <i>(token owner)</i>.</p>
<dl> 
<dt><b>check_projects</b> or <b>check_repo</b></dt> 
<dd>Verify that projects are configured as expected. It works exactly like <b>update_projects</b> except that it does not modify anything but just lists projects not well configured with found errors.  <pre>  salsa --user yadd --tagpending --kgb --irc=devscripts check_projects test
  salsa --group js-team check_projects --all
  salsa --group js-team --rename-head check_projects test1 test2 test3
    </pre> </dd> 
<dt><b>checkout</b> or <b>co</b></dt> 
<dd>Clone a project's repository in current directory. If the directory already exists, update local repository.  <pre>  salsa --user yadd checkout devscripts
  salsa --group js-team checkout node-mongodb
  salsa checkout js-team/node-mongodb
  salsa checkout https://salsa.debian.org/debian/devscripts.git
    </pre> <p>You can clone more than one repository or all repositories of a group or a user:</p>  <pre>  salsa --user yadd checkout devscripts autodep8
  salsa checkout yadd/devscripts js-team/npm
  salsa --group js-team checkout --all           # All js-team active repositories
  salsa checkout --all-archived                  # All your repositories, including archived
    </pre> </dd> 
<dt><b>create_project</b> or <b>create_repo</b></dt> 
<dd>Create public empty project. If &quot;--group&quot;/&quot;--group-id&quot; is set, project is created in group directory, else in user directory.  <pre>  salsa --user yadd create_project test
  salsa --group js-team --kgb --irc-channel=devscripts create_project test
    </pre> </dd> 
<dt><b>delete_project</b> or <b>del_repo</b></dt> 
<dd>Delete a project.</dd> 
<dt><b>fork</b></dt> 
<dd>Forks a project in group/user repository and set &quot;upstream&quot; to original project. Example:  <pre>  $ salsa fork js-team/node-mongodb --verbose
  ...
  salsa.pl info: node-mongodb ready in node-mongodb/
  $ cd node-mongodb
  $ git remote --verbose show
  origin          git@salsa.debian.org:me/node-mongodb (fetch)
  origin          git@salsa.debian.org:me/node-mongodb (push)
  upstream        git@salsa.debian.org:js-team/node-mongodb (fetch)
  upstream        git@salsa.debian.org:js-team/node-mongodb (push)
    </pre> <p>For a group:</p>  <pre>  salsa fork --group js-team user/node-foo
    </pre> </dd> 
<dt><b>forks</b></dt> 
<dd>List forks of project(s).  <pre>  salsa forks qa/qa debian/devscripts
    </pre> <p>Project can be set using full path or using <b>--group</b>/<b>--group-id</b> or <b>--user</b>/<b>--user-id</b>, else it is searched in current user namespace.</p> </dd> 
<dt><b>push</b></dt> 
<dd>Push relevant packaging refs to origin Git remote. To be run from packaging working directory.  <pre>  salsa push
    </pre> <p>It pushes the following refs to the configured remote for the debian-branch or, falling back, to the &quot;origin&quot; remote:</p> </dd>
</dl> <dl> 
<dt>&quot;master&quot; branch (or whatever is set to debian-branch in gbp.conf)</dt> 
 
<dt>&quot;upstream&quot; branch (or whatever is set to upstream-branch in gbp.conf)</dt> 
 
<dt>&quot;pristine-tar&quot; branch</dt> 
 
<dt>tags named &quot;debian/*&quot; (or whatever is set to debian-tag in gbp.conf)</dt> 
 
<dt>tags named &quot;upstream/*&quot; (or whatever is set to upstream-tag in gbp.conf)</dt> 
 
<dt>all tags, if the package's source format is &quot;3.0 (native)&quot;</dt> 

</dl> 
<dl> 
<dt><b>list_projects</b> or <b>list_repos</b> or <b>ls</b></dt> 
<dd>Shows projects owned by user or group. If second argument exists, search only matching projects.  <pre>  salsa --group js-team list_projects
  salsa --user yadd list_projects foo*
    </pre> </dd> 
<dt><b>last_ci_status</b></dt> 
<dd>Displays the last continuous integration result. Use <b>--verbose</b> to see URL of pipeline when result isn't <b>success</b>. Unless <b>--no-fail</b> is set, <b>salsa last_ci_status</b> will stop on first &quot;failed&quot; status.  <pre>  salsa --group js-team last_ci_status --all --no-fail
  salsa --user yadd last_ci_status foo
  salsa last_ci_status js-team/nodejs
    </pre> <p>This commands returns the number of &quot;failed&quot; status found. &quot;success&quot; entries are displayed using STDOUT while other are displayed <i>(with details)</i> using STDERR. Then you can easily see only failures using:</p>  <pre>  salsa --group js-team last_ci_status --all --no-fail &gt;/dev/null
    </pre> </dd> 
<dt><b>pipeline_schedule</b> or <b>schedule</b></dt> 
<dd>Control pipeline schedule.</dd> 
<dt><b>pipeline_schedules</b> or <b>schedules</b></dt> 
<dd>Lists current pipeline schedule items. <p>You can use <b>--no-fail</b> and <b>--all</b> options here.</p> </dd> 
<dt><b>merge_request</b> or <b>mr</b></dt> 
<dd>Creates a merge request. <p>Suppose you created a fork using <b>salsa fork</b>, modify some things in a new branch using one commit and want to propose it to original project <i>(branch &quot;master&quot;)</i>. You just have to launch this in source directory:</p>  <pre>  salsa merge_request
    </pre> <p>Another example:</p>  <pre>  salsa merge_request --mr-dst-project debian/foo --mr-dst-branch debian/latest
    </pre> <p>Or simply:</p>  <pre>  salsa merge_request debian/foo debian/latest
    </pre> <p>Note that unless destination project has been set using command line, <b>salsa merge_request</b> will search it in the following order:</p> </dd>
</dl> <dl> 
<dt>using GitLab API: salsa will detect from where this project was forked</dt> 
 
<dt>using &quot;upstream&quot; origin</dt> 
 
<dt>else salsa will use source project as destination project</dt> 

</dl> <p>To force salsa to use source project as destination project, you can use &quot;same&quot;:</p>

<pre>  salsa merge_request --mr-dst-project same
  # or
  salsa merge_request same
</pre>
<p>New merge request will be created using last commit title and description.</p>
<p>See <b>--mr-*</b> options for more.</p> <dl> 
<dt><b>merge_requests</b> or <b>mrs</b></dt> 
<dd>List opened merge requests for project(s).  <pre>  salsa merge_requests qa/qa debian/devscripts
    </pre> <p>Project can be set using full path or using <b>--group</b>/<b>--group-id</b> or <b>--user</b>/<b>--user-id</b>, else it is searched in current user namespace.</p> </dd> 
<dt><b>protect_branch</b></dt> 
<dd>Protect/unprotect a branch.</dd>
</dl> <dl> 
<dt>Protect</dt> 
<dd> <pre>  #                                    project      branch merge push
  salsa --group js-team protect_branch node-mongodb master m     d
    </pre> <p>&quot;merge&quot; and &quot;push&quot; can be one of:</p> </dd>
</dl> <dl> 
<dt><b>o</b>, <b>owner</b>: owner only</dt> 
 
<dt><b>m</b>, <b>maintainer</b>: <b>o</b> + maintainers allowed</dt> 
 
<dt><b>d</b>, <b>developer</b>: <b>m</b> + developers allowed</dt> 
 
<dt><b>r</b>, <b>reporter</b>: <b>d</b> + reporters allowed</dt> 
 
<dt><b>g</b>, <b>guest</b>: <b>r</b> + guest allowed</dt> 

</dl> 
<dl> 
<dt>Unprotect</dt> 
<dd> <pre>  salsa --group js-team protect_branch node-mongodb master no
    </pre> </dd>
</dl> 
<dl> 
<dt><b>protected_branches</b></dt> 
<dd>List protected branches:  <pre>  salsa --group js-team protected_branches node-mongodb
    </pre> </dd> 
<dt><b>push_repo</b></dt> 
<dd>Create a new project from a local Debian source directory configured with git. <p><b>push_repo</b> executes the following steps:</p> </dd>
</dl> <dl> 
<dt>gets project name using debian/changelog file;</dt> 
 
<dt>launches <b>git remote add upstream ...</b>;</dt> 
 
<dt>launches <b>create_project</b>;</dt> 
 
<dt>pushes local repository.</dt> 

</dl> <p>Examples:</p>

<pre>  salsa --user yadd push_repo ./test
  salsa --group js-team --kgb --irc-channel=devscripts push_repo .
</pre> <dl> 
<dt><b>rename_branch</b></dt> 
<dd>Rename branch given in <b>--source-branch</b> with name given in <b>--dest-branch</b>. You can use <b>--no-fail</b>, <b>--all</b> and <b>--all-archived</b> options here.</dd> 
<dt><b>rename_branches</b></dt> 
<dd>Rename several branches at once in a given project. The first argument is the project name, followed by branch mappings. The default branch is detected automatically and updated if renamed.  <pre>  salsa rename_branches my-project master:debian/latest debian/master:debian/unstable
    </pre> <p>You can use <b>--no-wait</b> to avoid waiting for the changes to be reflected on the server, and <b>--no-fail</b> to continue even if a branch rename fails.</p>  <pre>  salsa rename_branches --no-wait --no-fail my-project master:debian/latest
    </pre> <p>You can use <b>--dep14</b> to use DEP-14 default branch mappings.</p>  <pre>  salsa rename_branches --dep14 my-project
    </pre> </dd> 
<dt><b>file</b></dt> 
<dd>Manipulate repository files on Salsa.  <pre>  salsa file &lt;get|create|edit|delete|create_or_edit&gt; &lt;project_name&gt; &lt;file_path&gt; [options]
    </pre> </dd>
</dl> <dl> 
<dt><b>get</b></dt> 
<dd>Retrieves the content of a file from a repository.  <pre>  salsa file get my-project README.md --ref my-branch
    </pre> </dd> 
<dt><b>create</b></dt> 
<dd>Creates a new file in a repository.  <pre>  salsa file create my-project README.md --content-from-file path/to/README.md --branch my-branch --commit-message &quot;Add README&quot;
    </pre> </dd> 
<dt><b>edit</b></dt> 
<dd>Edits an existing file in a repository.  <pre>  salsa file edit my-project README.md --content-from-file path/to/README.md --branch my-branch --commit-message &quot;Update README&quot;
    </pre> </dd> 
<dt><b>delete</b></dt> 
<dd>Deletes a file from a repository.  <pre>  salsa file delete my-project README.md --branch my-branch --commit-message &quot;Remove README&quot;
    </pre> </dd> 
<dt><b>create_or_edit</b></dt> 
<dd>Creates a new file or edits an existing file in a repository.  <pre>  salsa file create_or_edit my-project README.md --content-from-file path/to/README.md --branch my-branch --commit-message &quot;Update README&quot;
    </pre> </dd>
</dl> 
<dl> 
<dt><b>search_projects</b> or <b>search_repo</b> or <b>search</b></dt> 
<dd>Search for a project using given string. Shows name, owner ID and other information.  <pre>  salsa search_projects devscripts
  salsa search_projects debian/devscripts
  salsa search_projects 18475
    </pre> </dd> 
<dt><b>update_projects</b> or <b>update_repo</b></dt> 
<dd>Configure projects using parameters given to command line. A project name has to be given unless <b>--all</b> or <b>--all-archived</b> is set. Prefer to use <b>update_safe</b>.  <pre>  salsa --user yadd --tagpending --kgb --irc=devscripts update_projects test
  salsa --group js-team update_projects --all
  salsa --group js-team --rename-head update_projects test1 test2 test3
  salsa update_projects js-team/node-mongodb --kgb --irc debian-js
    </pre> <p>By default when using <b>--all</b>, salsa will fail on first error. If you want to continue, set <b>--no-fail</b>. In this case, salsa will display a warning for each project that has fail but continue with next project. Then to see full errors, set <b>--verbose</b>.</p> </dd> 
<dt><b>update_safe</b></dt> 
<dd>Launch <b>check_projects</b> and ask before launching <b>update_projects</b> (unless <b>--yes</b>).  <pre>  salsa --user yadd --tagpending --kgb --irc=devscripts update_safe test
  salsa --group js-team update_safe --all
  salsa --group js-team --rename-head update_safe test1 test2 test3
  salsa update_safe js-team/node-mongodb --kgb --irc debian-js
    </pre> </dd> 
<dt><b>update_watch5</b></dt> 
<dd>Update &quot;debian/watch&quot; file for each given project to version 5. <p>Options <b>--all</b> and <b>--debian-branch</b> are usable here.</p> </dd> 
<dt><b>update_gbp_conf</b></dt> 
<dd>Update debian/gbp.conf with the branches discovered on the server. The first argument is the project name.  <pre>  salsa update_gbp_conf my-project
    </pre> </dd> 
<dt><b>path</b></dt> 
<dd>Little subcommand to get salsa path from a local git repo:  <pre>  salsa path
  salsa path ./directory
    </pre> </dd>
</dl> <h3>Other</h3>
<dl> 
<dt><b>purge_cache</b></dt> 
<dd>Empty local cache.</dd>
</dl> <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>--chdir</b> or <b>-C</b></dt> 
<dd>Change directory before launching command:  <pre>  salsa --chdir ~/debian checkout debian/libapache2-mod-fcgid
    </pre> </dd> 
<dt><b>--cache-file</b></dt> 
<dd>File to store cached values. An empty value disables cache. Default: &quot;~/.cache/salsa.json&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_CACHE_FILE</b></p> </dd> 
<dt><b>--no-cache</b></dt> 
<dd>Disable cache usage. Same as <b>--cache-file ''</b></dd> 
<dt><b>--conf-file</b> or <b>--conffile</b></dt> 
<dd>Add or replace default configuration files. This can only be used as the first option given on the command-line. Default: &quot;/etc/devscripts.conf&quot; and &quot;~/.devscripts&quot;.</dd>
</dl> <dl> 
<dt>replace:</dt> 
<dd> <pre>  salsa --conf-file test.conf &lt;command&gt;...
  salsa --conf-file test.conf --conf-file test2.conf  &lt;command&gt;...
    </pre> </dd> 
<dt>add:</dt> 
<dd> <pre>  salsa --conf-file +test.conf &lt;command&gt;...
  salsa --conf-file +test.conf --conf-file +test2.conf  &lt;command&gt;...
    </pre> <p>If one <b>--conf-file</b> has no &quot;+&quot;, default configuration files are ignored.</p> </dd>
</dl> 
<dl> 
<dt><b>--no-conf</b> or <b>--noconf</b></dt> 
<dd>Don't read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>--group</b></dt> 
<dd>Team to use. Use &quot;salsa search_groups name&quot; to find it. <p>If you want to use a subgroup, you have to set its full path:</p>  <pre>  salsa --group perl-team/modules/packages check_projects lemonldap-ng
    </pre> <p>&quot;.devscripts&quot; value: <b>SALSA_GROUP</b></p> <p>Be careful when you use <b>SALSA_GROUP</b> in your &quot;.devscripts&quot; file. Every <b>salsa</b> command will be executed in group space, for example if you want to propose a little change in a project using <b>salsa fork</b> + <b>salsa merge_request</b>, this &quot;fork&quot; will be done in group space unless you set a <b>--user</b>/<b>--user-id</b>. Prefer to use an alias in your &quot;.bashrc&quot; file. Example:</p>  <pre>  alias jsteam_admin=&quot;salsa --group js-team&quot;
    </pre> <p>or</p>  <pre>  alias jsteam_admin=&quot;salsa --conf-file ~/.js.conf
    </pre> <p>or to use both .devscripts and .js.conf:</p>  <pre>  alias jsteam_admin=&quot;salsa --conf-file +~/.js.conf
    </pre> <p>then you can fix <b>SALSA_GROUP</b> in &quot;~/.js.conf&quot;</p> <p>To enable bash completion for your alias, add this in your .bashrc file:</p>  <pre>  _completion_loader salsa
  complete -F _salsa_completion jsteam_admin
    </pre> </dd> 
<dt><b>--group-id</b></dt> 
<dd>Group ID to use. Use &quot;salsa search_groups name&quot; to find it. <p>&quot;.devscripts&quot; value: <b>SALSA_GROUP_ID</b></p> <p>Be careful when you use <b>SALSA_GROUP_ID</b> in your &quot;.devscripts&quot; file. Every <b>salsa</b> command will be executed in group space, for example if you want to propose a little change in a project using <b>salsa fork</b> + <b>salsa merge_request</b>, this &quot;fork&quot; will be done in group space unless you set a <b>--user</b>/<b>--user-id</b>. Prefer to use an alias in your &quot;.bashrc&quot; file. Example:</p>  <pre>  alias jsteam_admin=&quot;salsa --group-id 2666&quot;
    </pre> <p>or</p>  <pre>  alias jsteam_admin=&quot;salsa --conf-file ~/.js.conf
    </pre> <p>then you can fix <b>SALSA_GROUP_ID</b> in &quot;~/.js.conf&quot;.</p> </dd> 
<dt><b>--help</b></dt> 
<dd>Displays this manpage.</dd> 
<dt><b>--info</b> or <b>-i</b></dt> 
<dd>Prompt before sensible changes. <p>&quot;.devscripts&quot; value: <b>SALSA_INFO</b> (yes/no)</p> </dd> 
<dt><b>--path</b></dt> 
<dd>Repository path. Default to group or user path. <p>&quot;.devscripts&quot; value: <b>SALSA_REPO_PATH</b></p> </dd> 
<dt><b>--token</b></dt> 
<dd>Token value (see above).</dd> 
<dt><b>--token-file</b></dt> 
<dd>File to find token (see above).</dd> 
<dt><b>--user</b></dt> 
<dd>Username to use. If neither <b>--group</b>, <b>--group-id</b>, <b>--user</b> or <b>--user-id</b> is set, salsa uses current user ID (corresponding to salsa private token).</dd> 
<dt><b>--user-id</b></dt> 
<dd>User ID to use. Use &quot;salsa search_users name&quot; to find one. If neither <b>--group</b>, <b>--group-id</b>, <b>--user</b> or <b>--user-id</b> is set, salsa uses current user ID (corresponding to salsa private token). <p>&quot;.devscripts&quot; value: <b>SALSA_USER_ID</b></p> </dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>--yes</b></dt> 
<dd>Never ask for consent. <p>&quot;.devscripts&quot; value: <b>SALSA_YES</b> (yes/no)</p> </dd>
</dl> <h3>List/search project options</h3>
<dl> 
<dt><b>--archived</b>, <b>--no-archived</b></dt> 
<dd>Instead of looking to active projects, list or search in archived projects. Note that you can't have both archived and unarchived projects in the same request. Default: no <i>(ie --no-archived)</i>. <p>&quot;.devscripts&quot; value: <b>SALSA_ARCHIVED</b> (yes/no)</p> </dd>
</dl> <h3>Update/create project options</h3>
<dl> 
<dt><b>--all</b>, <b>--all-archived</b></dt> 
<dd>When set, all projects of group/user are affected by command. <b>--all</b> will filter all active projects, whereas <b>--all-archived</b> will include active and archived projects.</dd>
</dl> <dl> 
<dt><b>--skip</b>, <b>--no-skip</b></dt> 
<dd>Ignore project with <b>--all</b> or <b>--all-achived</b>. Example:  <pre>  salsa update_projects --tagpending --all --skip qa --skip devscripts
    </pre> <p>To set multiples values, use spaces. Example:</p>  <pre>  SALSA_SKIP=qa devscripts
    </pre> <p>Using <b>--no-skip</b> will ignore any projects to be skipped and include them.</p> <p>&quot;.devscripts&quot; value: <b>SALSA_SKIP</b></p> </dd> 
<dt><b>--skip-file</b></dt> 
<dd>Ignore projects in this file (1 project per line).  <pre>  salsa update_projects --tagpending --all --skip-file ~/.skip
    </pre> <p>&quot;.devscripts&quot; value: <b>SALSA_SKIP_FILE</b></p> </dd>
</dl> 
<dl> 
<dt><b>--build-timeout</b></dt> 
<dd>The maximum amount of time, in seconds, that a job can run. Default: 3600 (60 minutes).  <pre>  salsa update_safe myrepo --build-timeout 3600
    </pre> <p>&quot;.devscripts&quot; value: <b>SALSA_BUILD_TIMEOUT</b></p> </dd> 
<dt><b>--avatar-path</b></dt> 
<dd>Path to an image for the project's avatar. If path value contains &quot;%p&quot;, it is replaced by project name. <p>&quot;.devscripts&quot; value: <b>SALSA_AVATAR_PATH</b></p> </dd> 
<dt><b>--ci-config-path</b></dt> 
<dd>Configure configuration file path of GitLab CI. Default: empty. Example:  <pre>  salsa update_safe --ci-config-path recipes/debian.yml@salsa-ci-team/pipeline debian/devscripts
    </pre> <p>&quot;.devscripts&quot; value: <b>SALSA_CI_CONFIG_PATH</b></p> </dd> 
<dt><b>--desc</b>, <b>--no-desc</b></dt> 
<dd>Configure a project's description using pattern given in <b>desc-pattern</b>. <p>&quot;.devscripts&quot; value: <b>SALSA_DESC</b> (yes/no)</p> </dd> 
<dt><b>--desc-pattern</b></dt> 
<dd>Project's description pattern. &quot;%p&quot; is replaced by project's name, while &quot;%P&quot; is replaced by project's name given in command (may contains full path). Default: &quot;Debian package %p&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_DESC_PATTERN</b></p> </dd> 
<dt><b>--email</b>, <b>--no-email</b>, <b>--disable-email</b></dt> 
<dd>Enable, ignore or disable email-on-push. <p>&quot;.devscripts&quot; value: <b>SALSA_EMAIL</b> (yes/ignore/no, default: ignore)</p> </dd> 
<dt><b>--email-recipient</b></dt> 
<dd>Email-on-push recipient. Can be multi valued:  <pre>  $ salsa update_safe myrepo \
        --email-recipient foo@foobar.org \
        --email-recipient bar@foobar.org
    </pre> <p>If recipient value contains &quot;%p&quot;, it is replaced by project name.</p> <p>&quot;.devscripts&quot; value: <b>SALSA_EMAIL_RECIPIENTS</b> (use spaces to separate multiples recipients)</p> </dd> 
<dt><b>--analytics</b></dt> 
<dd>Set analytics feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_ANALYTICS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--auto-devops</b></dt> 
<dd>Set auto devops feature. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_AUTO_DEVOPS</b> (yes/no, default: yes)</p> </dd> 
<dt><b>--container</b></dt> 
<dd>Set container feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_CONTAINER</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--environments</b></dt> 
<dd>Set environments feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_ENVIRONMENTS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--feature-flags</b></dt> 
<dd>Set feature flags feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_FEATURE_FLAGS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--forks</b></dt> 
<dd>Set forking a project feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_FORKS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--infrastructure</b></dt> 
<dd>Set infrastructure feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_INFRASTRUCTURE</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--issues</b></dt> 
<dd>Set issues feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_ISSUES</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--jobs</b></dt> 
<dd>Set jobs feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_JOBS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--lfs</b></dt> 
<dd>Set Large File Storage (LFS) feature. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_LFS</b> (yes/no, default: yes)</p> </dd> 
<dt><b>--mr</b></dt> 
<dd>Set merge requests feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_MR</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--monitor</b></dt> 
<dd>Set monitor feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_MONITOR</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--packages</b></dt> 
<dd>Set packages feature. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_PACKAGES</b> (yes/no, default: yes)</p> </dd> 
<dt><b>--pages</b></dt> 
<dd>Set pages feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_PAGES</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--releases</b></dt> 
<dd>Set releases feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_RELEASES</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--enable-remove-source-branch</b>, <b>--disable-remove-source-branch</b></dt> 
<dd>Enable or disable deleting source branch option by default for all new merge requests. <p>&quot;.devscripts&quot; value: <b>SALSA_REMOVE_SOURCE_BRANCH</b> (yes/no, default: yes)</p> </dd> 
<dt><b>--repo</b></dt> 
<dd>Set the project's repository feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_REPO</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--request-access</b></dt> 
<dd>Allow users to request member access. <p>&quot;.devscripts&quot; value: <b>SALSA_REQUEST_ACCESS</b> (yes/no)</p> </dd> 
<dt><b>--requirements</b></dt> 
<dd>Set requirements feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_REQUIREMENTS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--security-compliance</b></dt> 
<dd>Enable or disabled Security and Compliance feature. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_SECURITY_COMPLIANCE</b> (yes/no)</p> </dd> 
<dt><b>--service-desk</b></dt> 
<dd>Allow service desk feature. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_SERVICE_DESK</b> (yes/no)</p> </dd> 
<dt><b>--snippets</b></dt> 
<dd>Set snippets feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_SNIPPETS</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--wiki</b></dt> 
<dd>Set wiki feature with permissions. <p>&quot;.devscripts&quot; value: <b>SALSA_ENABLE_WIKI</b> (yes/private/no, default: yes)</p> </dd> 
<dt><b>--irc-channel</b></dt> 
<dd>IRC channel for KGB or Irker. Can be used more than one time only with <b>--irker</b>. <p><b>Important</b>: channel must not include the first &quot;#&quot;. If salsa finds a channel starting with &quot;#&quot;, it will consider that the channel starts with 2 &quot;#&quot;!</p> <p>&quot;.devscript&quot; value: <b>SALSA_IRC_CHANNEL</b></p> <p>Multiple values must be space separated.</p> <p>Since configuration files are read using <b>sh</b>, be careful when using &quot;#&quot;: you must enclose the channel with quotes, else <b>sh</b> will consider it as a comment and will ignore this value.</p> </dd> 
<dt><b>--irker</b>, <b>--no-irker</b>, <b>--disable-irker</b></dt> 
<dd>Enable, ignore or disable Irker service. <p>&quot;.devscripts&quot; value: <b>SALSA_IRKER</b> (yes/ignore/no, default: ignore)</p> </dd> 
<dt><b>--irker-host</b></dt> 
<dd>Irker host. Default: ruprecht.snow-crash.org. <p>&quot;.devscripts&quot; value: <b>SALSA_IRKER_HOST</b></p> </dd> 
<dt><b>--irker-port</b></dt> 
<dd>Irker port. Default: empty (default value). <p>&quot;.devscripts&quot; value: <b>SALSA_IRKER_PORT</b></p> </dd> 
<dt><b>--kgb</b>, <b>--no-kgb</b>, <b>--disable-kgb</b></dt> 
<dd>Enable, ignore or disable KGB webhook. <p>&quot;.devscripts&quot; value: <b>SALSA_KGB</b> (yes/ignore/no, default: ignore)</p> </dd> 
<dt><b>--kgb-options</b></dt> 
<dd>List of KGB enabled options (comma separated). Default: issues_events, merge_requests_events, note_events, pipeline_events, push_events, tag_push_events, wiki_page_events, enable_ssl_verification  <pre>  $ salsa update_safe debian/devscripts --kgb --irc-channel devscripts \
    --kgb-options 'merge_requests_events,issues_events,enable_ssl_verification'
    </pre> <p>List of available options: confidential_comments_events, confidential_issues_events, confidential_note_events, enable_ssl_verification, issues_events, job_events, merge_requests_events, note_events, pipeline_events, tag_push_events, wiki_page_events</p> <p>&quot;.devscripts&quot; value: <b>SALSA_KGB_OPTIONS</b></p> </dd> 
<dt><b>--no-fail</b></dt> 
<dd>Don't stop on error when using <b>update_projects</b> with <b>--all</b> or <b>--all-archived</b> when set to yes. <p>&quot;.devscripts&quot; value: <b>SALSA_NO_FAIL</b> (yes/no, default: no)</p> </dd> 
<dt><b>--no-wait</b></dt> 
<dd>Don't wait for the server to confirm the changes. <p>&quot;.devscripts&quot; value: <b>SALSA_NO_WAIT</b> (yes/no, default: no)</p> </dd> 
<dt><b>--rename-head</b>, <b>--no-rename-head</b></dt> 
<dd>Rename HEAD branch given by <b>--source-branch</b> into <b>--dest-branch</b> and change &quot;default branch&quot; of project. Works only with <b>update_projects</b>. <p>&quot;.devscripts&quot; value: <b>SALSA_RENAME_HEAD</b> (yes/no)</p> </dd>
</dl> <dl> 
<dt><b>--source-branch</b></dt> 
<dd>Default: &quot;master&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_SOURCE_BRANCH</b></p> </dd> 
<dt><b>--dest-branch</b></dt> 
<dd>Default: &quot;debian/latest&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_DEST_BRANCH</b></p> </dd>
</dl> 
<dl> 
<dt><b>--tagpending</b>, <b>--no-tagpending</b>, <b>--disable-tagpending</b></dt> 
<dd>Enable, ignore or disable &quot;tagpending&quot; webhook. <p>&quot;.devscripts&quot; value: <b>SALSA_TAGPENDING</b> (yes/ignore/no, default: ignore)</p> </dd> 
<dt><b>--debian-branch</b></dt> 
<dd>Set the branch to update for <b>update_watch5</b> command. Default to project's default branch.</dd> 
<dt><b>--dep14</b></dt> 
<dd>Use DEP-14 default branch mappings for &quot;rename_branches&quot; command. <p>&quot;.devscripts&quot; value: <b>SALSA_DEP14</b> (yes/no)</p> </dd> 
<dt><b>--branch</b></dt> 
<dd>Branch to use for &quot;file&quot; command.</dd> 
<dt><b>--ref</b></dt> 
<dd>Ref to use for &quot;file get&quot; command.</dd> 
<dt><b>--commit-message</b></dt> 
<dd>Commit message to use for &quot;file&quot; command.</dd> 
<dt><b>--content-from-file</b></dt> 
<dd>File to read content from, for the &quot;file&quot; command.</dd>
</dl> <h3>Pipeline schedules</h3>
<dl> 
<dt><b>--schedule-desc</b></dt> 
<dd>Description of the pipeline schedule.</dd> 
<dt><b>--schedule-ref</b></dt> 
<dd>Branch or tag name that is triggered.</dd> 
<dt><b>--schedule-cron</b></dt> 
<dd>Cron schedule. Example:  <pre>  0 1 * * *.
    </pre> </dd> 
<dt><b>--schedule-tz</b></dt> 
<dd>Time zone to run cron schedule. Default: UTC.</dd> 
<dt><b>--schedule-enable</b>, <b>--schedule-disable</b></dt> 
<dd>Enable/disable the pipeline schedule to run. Default: disabled.</dd> 
<dt><b>--schedule-run</b></dt> 
<dd>Trigger <b>--schedule-desc</b> scheduled pipeline to run immediately. Default: false.</dd> 
<dt><b>--schedule-delete</b></dt> 
<dd>Delete <b>--schedule-desc</b> pipeline schedule.</dd>
</dl> <h3>CI status options</h3>
<dl> 
<dt><b>--retry-failed-pipelines</b></dt> 
<dd>Ask to GitLab to retry pipelines that have failed.</dd>
</dl> <h3>Merge requests options</h3>
<dl> 
<dt><b>--mr-title</b></dt> 
<dd>Title for merge request. Default: last commit title.</dd> 
<dt><b>--mr-desc</b></dt> 
<dd>Description of new MR. Default:</dd>
</dl> <dl> 
<dt>empty if <b>--mr-title</b> is set</dt> 
 
<dt>last commit description if any</dt> 

</dl> 
<dl> 
<dt><b>--mr-dst-branch</b> (or second command line argument)</dt> 
<dd>Destination branch. Default: &quot;master&quot;.</dd> 
<dt><b>--mr-dst-project</b> (or first command line argument)</dt> 
<dd>Destination project. Default: project from which the current project was forked; or, if not found, &quot;upstream&quot; value found using <b>git remote --verbose show</b>; or using source project. <p>If <b>--mr-dst-project</b> is set to <b>same</b>, salsa will use source project as destination.</p> </dd> 
<dt><b>--mr-src-branch</b></dt> 
<dd>Source branch. Default: current branch.</dd> 
<dt><b>--mr-src-project</b></dt> 
<dd>Source project. Default: current project found using <b>git remote --verbose show</b>.</dd> 
<dt><b>--mr-allow-squash</b>, <b>--no-mr-allow-squash</b></dt> 
<dd>Allow upstream project to squash your commits, this is the default. <p>&quot;.devscripts&quot; value: <b>SALSA_MR_ALLOW_SQUASH</b> (yes/no)</p> </dd> 
<dt><b>--mr-remove-source-branch</b>, <b>--no-mr-remove-source-branch</b></dt> 
<dd>Remove source branch if merge request is accepted. Default: no. <p>&quot;.devscripts&quot; value: <b>SALSA_MR_REMOVE_SOURCE_BRANCH</b> (yes/no)</p> </dd>
</dl> <h3>Options to manage other GitLab instances</h3>
<dl> 
<dt><b>--api-url</b></dt> 
<dd>GitLab API. Default: &lt;https://salsa.debian.org/api/v4&gt;. <p>&quot;.devscripts&quot; value: <b>SALSA_API_URL</b></p> </dd> 
<dt><b>--git-server-url</b></dt> 
<dd>Default: &quot;git@salsa.debian.org:&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_GIT_SERVER_URL</b></p> </dd> 
<dt><b>--irker-server-url</b></dt> 
<dd>Default: &quot;ircs://irc.oftc.net:6697/&quot;. <p>&quot;.devscripts&quot; value: <b>SALSA_IRKER_SERVER_URL</b></p> </dd> 
<dt><b>--kgb-server-url</b></dt> 
<dd>Default: &lt;https://kgb.debian.net/webhook/?channel=&gt;. <p>&quot;.devscripts&quot; value: <b>SALSA_KGB_SERVER_URL</b></p> </dd> 
<dt><b>--tagpending-server-url</b></dt> 
<dd>Default: &lt;https://webhook.salsa.debian.org/tagpending/&gt;. <p>&quot;.devscripts&quot; value: <b>SALSA_TAGPENDING_SERVER_URL</b></p> </dd>
</dl>
<p><i>Configuration file example</i></p>
<p>Example to use salsa with &lt;https://gitlab.ow2.org&gt; (group &quot;lemonldap-ng&quot;):</p>

<pre>  SALSA_TOKEN=`cat ~/.ow2-gitlab-token`
  SALSA_API_URL=https://gitlab.ow2.org/api/v4
  SALSA_GIT_SERVER_URL=git@gitlab.ow2.org:
  SALSA_GROUP_ID=34
</pre>
<p>Then to use it, add something like this in your &quot;.bashrc&quot; file:</p>

<pre>  alias llng_admin='salsa --conffile ~/.salsa-ow2.conf'
</pre> <h2>SEE ALSO</h2>
<p><b>dpt-salsa</b></p> <h2>AUTHOR</h2>
<p>Xavier Guimard &lt;yadd@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2018, Xavier Guimard &lt;yadd@debian.org&gt;</p>
<p>It contains code formerly found in dpt-salsa <i>(pkg-perl-tools)</i> copyright 2018, gregor herrmann &lt;gregoa@debian.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

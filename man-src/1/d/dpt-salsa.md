---
title: "dpt-salsa(1)"
name: "dpt-salsa"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-salsa/"
description: "dpt-salsa – manage repositories and members of the perl-team on salsa.debian.org"
---

<p>dpt-salsa – manage repositories and members of the perl-team on salsa.debian.org</p> <h2>SYNOPSIS</h2>
<pre><code>dpt salsa [--help|--man|--json|--verbose|--all|--attic] subcommand [parameters]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt-salsa</b> is basically a wrapper around GitLab::API::v4, similar to <b>gitlab-api-v4</b>(1), with various variables regarding <i>salsa.debian.org</i> and the <i>modules</i> subgroup of the <i>perl-team</i> group already preset and typical method calls encapsulated.</p>
<p>It offers subcommands to manage repositories and members of the <i>modules</i> subgroup with hopefully less typing then calling the API manually each time.</p>
<p>Make sure to check the &quot;CONFIGURATION&quot; section below if you use <b>dpt-salsa</b> for the first time.</p> <h2>SUBCOMMANDS</h2> <h3>for managing repositories</h3>
<p><i>pushrepo</i></p>
<p>Creates a new repository in the <i>modules</i> subgroup (with createrepo() and configurerepo()) and pushes the local repository.</p>
<p><i>createrepo repositoryname</i></p>
<p>Creates a new empty repository in the <i>modules</i> subgroup and calls configurerepo().</p>
<p>Parameters:</p>
<dl> 
<dt>repositoryname</dt> 
<dd>Name of the repository to be added; usually the package name. Required.</dd>
</dl>
<p><i>configurerepo repositoryid|repositoryname [--verbose]</i></p>
<p>Sets up the default webhooks and services for one repository.</p>
<p>Parameters:</p>
<dl> 
<dt>repositoryid|repositoryname</dt> 
<dd>The repository to be configured. Either its id (\d+) or name (\w+). Required.</dd>
</dl>
<p>Silent on success unless &quot;--verbose&quot; is given.</p>
<p><i>configurerepo --all [--attic] [--verbose] [--parallel N] [-j N]</i></p>
<p>Sets up the default webhooks and services for all active (or, with &quot;--attic&quot;, archived) repositories.</p>
<p>Silent on success unless &quot;--verbose&quot; is given.</p>
<p>With &quot;--parallel&quot; Parallel::ForkManager is employed for parallelism.</p>
<p><i>changerepo repositoryid|repositoryname &quot;name&quot;|&quot;description&quot; </i><i>&quot;parameter&quot;</i></p>
<p>Changes the name (and the path) or the description of a repository.</p>
<p>Parameters:</p>
<dl> 
<dt>repositoryid|repositoryname</dt> 
<dd>The repository to be configured. Either its id (\d+) or name (\w+). Required.</dd> 
<dt>&quot;name&quot;|&quot;description&quot;</dt> 
<dd>What should be changed? The &quot;name&quot; or the &quot;description&quot; of the repository. Required.</dd> 
<dt>parameter</dt> 
<dd>The new name or description. Required.</dd>
</dl>
<p><i>deleterepo repositoryid|repositoryname</i></p>
<p>Delete a repository (a.k.a project).</p>
<p>Parameters:</p>
<dl> 
<dt>repositoryid|repositoryname</dt> 
<dd>The repository to be deleted. Either its id (\d+) or name (\w+). Required.</dd>
</dl>
<p><i>listrepos [--json] [--attic]</i></p>
<p>Show all active (or, with &quot;--attic&quot;, archived) repositories in the <i>modules</i> subgroup.</p>
<p>If used with &quot;--all&quot;, returns repository ids and does not output anything; for internal use.</p>
<p><i>kgb repositoryid|repositoryname|--all [--attic] --on|--off</i></p>
<p>Install (&quot;--on&quot;) or remove (&quot;--off&quot;) the KGB IRC notification webhook for the given, all active (&quot;--all&quot;), or all archived (&quot;--attic&quot;) repositories.</p>
<p>&quot;--on&quot; removes any legacy hooks (plain http, explicit port number) and replaces them with the canonical one. If the repository already uses the right hook, &quot;--on&quot; does nothing.</p>
<p>Parameters:</p>
<dl> 
<dt>repositoryid|repositoryname</dt> 
<dd>The repository to be configured. Either its id (\d+) or name (\w+). Required unless &quot;--all&quot; is used.</dd>
</dl>
<p><i>toattic|fromattic repositoryid|repositoryname</i></p>
<p>Moves a repository to/from the <i>attic</i> sub-group of the <i>modules</i> sub-group. Useful when a package is removed from the archive or added back.</p>
<p>Probably needs appropriate permissions.</p> <h3>for managing users</h3>
<p><i>adduser username|userid [access_level]</i></p>
<p>Adds a user to the <i>modules</i> subgroup of the <i>perl-team</i> group.</p>
<p>Parameters:</p>
<dl> 
<dt>username|userid</dt> 
<dd>The user to be added. Either their id (\d+) or their username (\w+). Required.</dd> 
<dt>access_level</dt> 
<dd>One of <i>GitLab</i>'s access levels: no_access, guest, reporter, developer, maintainer, owner. Optional, defaults to &quot;maintainer&quot;.</dd>
</dl>
<p><i>removeuser username|userid</i></p>
<p>Removes a user from the <i>modules</i> subgroup of the <i>perl-team</i> group.</p>
<p>Parameters:</p>
<dl> 
<dt>username|userid</dt> 
<dd>The user to be removed. Either their id (\d+) or their username (\w+). Required.</dd>
</dl>
<p><i>changeuser access_level username|userid|--all</i></p>
<p>Change the access level of one or all user(s) in the <i>modules</i> subgroup of the <i>perl-team</i> group.</p>
<p>Parameters:</p>
<dl> 
<dt>access_level</dt> 
<dd>One of <i>GitLab</i>'s access levels: guest, reporter, developer, maintainer, owner. Required.</dd> 
<dt>username|userid</dt> 
<dd>The user whose access level is to be changed. Either their id (\d+) or their username (\w+). Required, unless &quot;--all&quot; is used.</dd>
</dl>
<p><i>listmembers [--json]</i></p>
<p>Show all members of the <i>modules</i> subgroup of the <i>perl-team</i> group.</p>
<p>If used with &quot;--all&quot;, returns user ids and does not output anything; for internal use.</p> <h3>others</h3>
<p><i>mrconfig [--parallel N] [-j N]</i></p>
<p>Helper for creating</p>
<ul> <li>a <i>.mrconfig.packages</i> file in the local clone of &quot;meta.git&quot; for all active packages of the <i>modules</i> subgroup of the <i>perl-team</i> group. Also writes to stdout which can be included from <i>.mrconfig</i>.</li> <li><i>.lastactivity/PKGNAME</i> files in the local clone of &quot;meta.git&quot; for all active packages of the <i>modules</i> subgroup of the <i>perl-team</i> group which are then used by <b>compare-lastactivity</b> in <i>.mrconfig</i>.</li>
</ul>
<p>With &quot;--parallel&quot; Parallel::ForkManager is employed for parallelism.</p>
<p>Additionally, the option will also output a list of repositories that potentially have not been configured with <b>dpt-salsa</b>.</p>
<p><i>current_user [--json]</i></p>
<p>Outputs information about the user whose <i>GitLab</i> token is used.</p>
<p><i>help</i></p>
<p>Same as option <i>--help</i>.</p>
<p><i>version [--json]</i></p>
<p>Returns the version of the <i>GitLab</i> instance running on <i>salsa.debian.org</i>.</p>
<p>This subcommand is pretty useless, the only excuse for its existence is the ability to test if everything is working fine.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
<dd>Show short help.</dd> 
<dt>--man</dt> 
<dd>Show complete manpage.</dd> 
<dt>--all</dt> 
<dd>Act on all users or repositories, not a single named one. Only for specific subcommands, as noted in their description.</dd> 
<dt>--attic</dt> 
<dd>Act on archived repositories instead of active ones. Only for specific subcommands, as noted in their description.</dd> 
<dt>--json</dt> 
<dd>Format output as JSON instead of human-targeted text. Only for specific subcommands, as noted in their description.</dd> 
<dt>--verbose</dt> 
<dd>Print output for otherwise silent and potentially long-running commands. Only for specific subcommands, as noted in their description.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>dpt-salsa</b> uses the following environment variables, set either directly or via <i>~/.dpt.conf</i> / <i>~/.config/dpt.conf</i>:</p>
<dl> 
<dt>DPT_SALSA_PRIVATE_TOKEN</dt> 
<dd>required, no default, obviously <p>These tokens are created at &lt;https://salsa.debian.org/-/user_settings/personal_access_tokens&gt;. Note that the token needs <b>api</b> and <b>read_user</b> scope permissions.</p> </dd> 
<dt>DPT_SALSA_API_URL</dt> 
<dd>optional, default: https://salsa.debian.org/api/v4</dd> 
<dt>DPT_SALSA_PERL_TEAM_PATH</dt> 
<dd>optional, default: perl-team</dd> 
<dt>DPT_SALSA_PERL_TEAM_ID</dt> 
<dd>optional, default: 2663</dd> 
<dt>DPT_SALSA_PERL_TEAM_INTERPRETER_PATH</dt> 
<dd>optional, default: perl-team/interpreter</dd> 
<dt>DPT_SALSA_PERL_TEAM_INTERPRETER_ID</dt> 
<dd>optional, default: 2664</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_PATH</dt> 
<dd>optional, default: perl-team/modules</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_ID</dt> 
<dd>optional, default: 2665</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_PACKAGES_PATH</dt> 
<dd>optional, default: perl-team/modules/packages</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_PACKAGES_ID</dt> 
<dd>optional, default: 2666</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_ATTIC_PATH</dt> 
<dd>optional, default: perl-team/modules/attic</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_ATTIC_ID</dt> 
<dd>optional, default: 2667</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_META_PATH</dt> 
<dd>optional, default: perl-team/modules/meta</dd> 
<dt>DPT_SALSA_PERL_TEAM_MODULES_META_ID</dt> 
<dd>optional, default: 13881</dd> 
<dt>DPT_SALSA_PERL_TEAM_PAGES_PATH</dt> 
<dd>optional, default: perl-team/perl-team.pages.debian.net</dd> 
<dt>DPT_SALSA_PERL_TEAM_PAGES_ID</dt> 
<dd>optional, default: 11266</dd> 
<dt>DPT_SALSA_PERL_TEAM_SCRIPTS_PATH</dt> 
<dd>optional, default: perl-team/scripts</dd> 
<dt>DPT_SALSA_PERL_TEAM_SCRIPTS_ID</dt> 
<dd>optional, default: 13429</dd> 
<dt>DPT_PACKAGES</dt> 
<dd>only used by the <b>mrconfig</b> subcommand, no default; most probably already set for use with other <b>dpt</b> commands.</dd>
</dl>
<p>Cf. <b>dpt-config</b>(5).</p>
<p>By default, the output of some subcommands uses colors, unless STDOUT is not a tty or the environment variables CLICOLOR or NO_COLOR are set to false or true, respectively.</p> <h2>SEE ALSO</h2>
<p>&lt;https://salsa.debian.org/perl-team&gt;</p>
<p>GitLab::API::v4</p>
<p>&lt;https://docs.gitlab.com/ce/api/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2018-2025, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>Released under the same terms as Perl itself, i.e. Artistic or GPL-1+.</p>

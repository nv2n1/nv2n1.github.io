---

title: "yarnpkg(1)"
name: "yarnpkg"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yarnpkg/"
description: "yarn – Yarn: Fast, reliable, and secure dependency management"
---

<p>yarn – Yarn: Fast, reliable, and secure dependency management</p> <h2>DESCRIPTION</h2>
<p>Yarn Package Manager - 4.0.1</p>
<dl> 
 
<dd>yarn &lt;command&gt;</dd>
</dl>
<p>General commands</p>
<dl> 
 
<dd>yarn add [--json] [-F,--fixed] [-E,--exact] [-T,--tilde] [-C,--caret] [-D,--dev] [-P,--peer] [-O,--optional] [--prefer-dev] [-i,--interactive] [--cached] [--mode #0] ...</dd> 
 
<dd>add dependencies to the project</dd> 
 
<dd>yarn bin [-v,--verbose] [--json] [name]</dd> 
 
<dd>get the path to a binary script</dd> 
 
<dd>yarn cache clean [--mirror] [--all]</dd> 
 
<dd>remove the shared cache files</dd> 
 
<dd>yarn config [--no-defaults] [--json] ...</dd> 
 
<dd>display the current configuration</dd> 
 
<dd>yarn config get [--why] [--json] [--no-redacted] &lt;name&gt;</dd> 
 
<dd>read a configuration settings</dd> 
 
<dd>yarn config set [--json] [-H,--home] &lt;name&gt; &lt;value&gt;</dd> 
 
<dd>change a configuration settings</dd> 
 
<dd>yarn config unset [-H,--home] &lt;name&gt;</dd> 
 
<dd>unset a configuration setting</dd> 
 
<dd>yarn dedupe [-s,--strategy #0] [-c,--check] [--json] [--mode #0] ...</dd> 
 
<dd>deduplicate dependencies with overlapping ranges</dd> 
 
<dd>yarn dlx [-p,--package #0] [-q,--quiet] &lt;command&gt; ...</dd> 
 
<dd>run a package in a temporary environment</dd> 
 
<dd>yarn exec &lt;commandName&gt; ...</dd> 
 
<dd>execute a shell script</dd> 
 
<dd>yarn explain [--json] [code]</dd> 
 
<dd>explain an error code</dd> 
 
<dd>yarn explain peer-requirements [hash]</dd> 
 
<dd>explain a set of peer requirements</dd> 
 
<dd>yarn info [-A,--all] [-R,--recursive] [-X,--extra #0] [--cache] [--dependents] [--manifest] [--name-only] [--virtuals] [--json] ...</dd> 
 
<dd>see information related to packages</dd> 
 
<dd>yarn init [-p,--private] [-w,--workspace] [-i,--install] [-n,--name #0]</dd> 
 
<dd>create a new package</dd> 
 
<dd>yarn install [--json] [--immutable] [--immutable-cache] [--refresh-lockfile] [--check-cache] [--check-resolutions] [--inline-builds] [--mode #0]</dd> 
 
<dd>install the project dependencies</dd> 
 
<dd>yarn link [-A,--all] [-p,--private] [-r,--relative] ...</dd> 
 
<dd>connect the local project to another one</dd> 
 
<dd>yarn node ...</dd> 
 
<dd>run node with the hook already setup</dd> 
 
<dd>yarn npm audit [-A,--all] [-R,--recursive] [--environment #0] [--json] [--no-deprecations] [--severity #0] [--exclude #0] [--ignore #0]</dd> 
 
<dd>perform a vulnerability audit against the installed packages</dd> 
 
<dd>yarn pack [--install-if-needed] [-n,--dry-run] [--json] [-o,--out #0]</dd> 
 
<dd>generate a tarball from the active workspace</dd> 
 
<dd>yarn patch [-u,--update] [--json] &lt;package&gt;</dd> 
 
<dd>prepare a package for patching</dd> 
 
<dd>yarn patch-commit [-s,--save] &lt;patchFolder&gt;</dd> 
 
<dd>generate a patch out of a directory</dd> 
 
<dd>yarn rebuild ...</dd> 
 
<dd>rebuild the project's native packages</dd> 
 
<dd>yarn remove [-A,--all] [--mode #0] ...</dd> 
 
<dd>remove dependencies from the project</dd> 
 
<dd>yarn run [--inspect] [--inspect-brk] [-T,--top-level] [-B,--binaries-only] [--require #0] &lt;scriptName&gt; ...</dd> 
 
<dd>run a script defined in the package.json</dd> 
 
<dd>yarn set resolution [-s,--save] &lt;descriptor&gt; &lt;resolution&gt;</dd> 
 
<dd>enforce a package resolution</dd> 
 
<dd>yarn set version [--yarn-path] [--only-if-needed] &lt;version&gt;</dd> 
 
<dd>lock the Yarn version used by the project</dd> 
 
<dd>yarn set version from sources [--path #0] [--repository #0] [--branch #0] [--plugin #0] [-n,--dry-run] [--no-minify] [-f,--force] [--skip-plugins]</dd> 
 
<dd>build Yarn from master</dd> 
 
<dd>yarn stage [-c,--commit] [-r,--reset] [-n,--dry-run]</dd> 
 
<dd>add all yarn files to your vcs</dd> 
 
<dd>yarn unlink [-A,--all] ...</dd> 
 
<dd>disconnect the local project from another one</dd> 
 
<dd>yarn unplug [-A,--all] [-R,--recursive] [--json] ...</dd> 
 
<dd>force the unpacking of a list of packages</dd> 
 
<dd>yarn up [-i,--interactive] [-F,--fixed] [-E,--exact] [-T,--tilde] [-C,--caret] [-R,--recursive] [--mode #0] ...</dd> 
 
<dd>upgrade dependencies across the project</dd> 
 
<dd>yarn why [-R,--recursive] [--json] [--peers] &lt;package&gt;</dd> 
 
<dd>display the reason why a package is needed</dd>
</dl>
<p>Constraints-related commands</p>
<dl> 
 
<dd>yarn constraints [--fix] [--json]</dd> 
 
<dd>check that the project constraints are met</dd> 
 
<dd>yarn constraints query [--json] &lt;query&gt;</dd> 
 
<dd>query the constraints fact database</dd> 
 
<dd>yarn constraints source [-v,--verbose]</dd> 
 
<dd>print the source code for the constraints</dd>
</dl>
<p>Interactive commands</p>
<dl> 
 
<dd>yarn search</dd> 
 
<dd>open the search interface</dd> 
 
<dd>yarn upgrade-interactive</dd> 
 
<dd>open the upgrade interface</dd>
</dl>
<p>Npm-related commands</p>
<dl> 
 
<dd>yarn npm info [-f,--fields #0] [--json] ...</dd> 
 
<dd>show information about a package</dd> 
 
<dd>yarn npm login [-s,--scope #0] [--publish] [--always-auth]</dd> 
 
<dd>store new login info to access the npm registry</dd> 
 
<dd>yarn npm logout [-s,--scope #0] [--publish] [-A,--all]</dd> 
 
<dd>logout of the npm registry</dd> 
 
<dd>yarn npm publish [--access #0] [--tag #0] [--tolerate-republish] [--otp #0]</dd> 
 
<dd>publish the active workspace to the npm registry</dd> 
 
<dd>yarn npm tag add &lt;package&gt; &lt;tag&gt;</dd> 
 
<dd>add a tag for a specific version of a package</dd> 
 
<dd>yarn npm tag list [--json] [package]</dd> 
 
<dd>list all dist-tags of a package</dd> 
 
<dd>yarn npm tag remove &lt;package&gt; &lt;tag&gt;</dd> 
 
<dd>remove a tag from a package</dd> 
 
<dd>yarn npm whoami [-s,--scope #0] [--publish]</dd> 
 
<dd>display the name of the authenticated user</dd>
</dl>
<p>Plugin-related commands</p>
<dl> 
 
<dd>yarn plugin check [--json]</dd> 
 
<dd>find all third-party plugins that differ from their own spec</dd> 
 
<dd>yarn plugin import [--checksum] &lt;name&gt;</dd> 
 
<dd>download a plugin</dd> 
 
<dd>yarn plugin import from sources [--path #0] [--repository #0] [--branch #0] [--no-minify] [-f,--force] &lt;name&gt;</dd> 
 
<dd>build a plugin from sources</dd> 
 
<dd>yarn plugin list [--json]</dd> 
 
<dd>list the available official plugins</dd> 
 
<dd>yarn plugin remove &lt;name&gt;</dd> 
 
<dd>remove a plugin</dd> 
 
<dd>yarn plugin runtime [--json]</dd> 
 
<dd>list the active plugins</dd>
</dl>
<p>Release-related commands</p>
<dl> 
 
<dd>yarn version [-d,--deferred] [-i,--immediate] &lt;strategy&gt;</dd> 
 
<dd>apply a new version to the current package</dd> 
 
<dd>yarn version apply [--all] [--dry-run] [--prerelease] [-R,--recursive] [--json]</dd> 
 
<dd>apply all the deferred version bumps at once</dd> 
 
<dd>yarn version check [-i,--interactive]</dd> 
 
<dd>check that all the relevant packages have been bumped</dd>
</dl>
<p>Workspace-related commands</p>
<dl> 
 
<dd>yarn workspace &lt;workspaceName&gt; &lt;commandName&gt; ...</dd> 
 
<dd>run a command within the specified workspace</dd> 
 
<dd>yarn workspaces focus [--json] [--production] [-A,--all] ...</dd> 
 
<dd>install a single workspace and its dependencies</dd> 
 
<dd>yarn workspaces foreach [--from #0] [-A,--all] [-R,--recursive] [-W,--worktree] [-v,--verbose] [-p,--parallel] [-i,--interlaced] [-j,--jobs #0] [-t,--topological] [--topological-dev] [--include #0] [--exclude #0] [--no-private] [--since] [-n,--dry-run] &lt;commandName&gt; ...</dd> 
 
<dd>run a command on all workspaces</dd> 
 
<dd>yarn workspaces list [--since] [-R,--recursive] [--no-private] [-v,--verbose] [--json]</dd> 
 
<dd>list all available workspaces</dd>
</dl>
<p>You can also print more details about any of these commands by calling them with the `-h,--help` flag right after the command name.</p>

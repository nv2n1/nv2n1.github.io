---
title: "bro-pkg(1)"
name: "bro-pkg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bro-pkg/"
description: "zkg – Zeek Package Manager"
---

<p>zkg – Zeek Package Manager</p>
<p>A command-line package manager for Zeek.</p>
 
<pre>usage: zkg [-h] [--version] [--configfile FILE | --user] [--verbose] [--extra-source NAME=URL]
           {test,install,bundle,unbundle,remove,uninstall,purge,refresh,upgrade,load,unload,pin,unpin,list,search,info,config,autoconfig,env,create,template}
           ...
</pre>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--configfile</b></dt> 
<dd>Path to Zeek Package Manager config file. Precludes --user. <p>See <i>Config File</i>.</p> </dd> 
<dt><b>--user=False</b></dt> 
<dd>Store all state in user's home directory. Precludes --configfile.</dd> 
<dt><b>--verbose=0<i>,</i><b> -v=0</b></b></dt> 
<dd>Increase program output for debugging. Use multiple times for more output (e.g. -vv).</dd> 
<dt><b>--extra-source</b></dt> 
<dd>Add an extra source.</dd>
</dl>
<p>Environment Variables:</p> <p><b>ZKG_CONFIG_FILE</b>:	Same as <b>--configfile</b> option, but has less precedence. <b>ZKG_DEFAULT_SOURCE</b>:	The default package source to use (normally <i>https://github.com/zeek/packages</i>). <b>ZKG_DEFAULT_TEMPLATE</b>:	The default package template to use (normally <i>https://github.com/zeek/package-template</i>).</p> <h2>COMMANDS</h2> <h3>test</h3>
<p>Runs the unit tests for the specified Zeek packages. In most cases, the &quot;zeek&quot; and &quot;zeek-config&quot; programs will need to be in PATH before running this command.</p>
 
<pre>usage: zkg test [-h] [--version VERSION] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--version</b></dt> 
<dd>The version of the package to test. Only one package may be specified at a time when using this flag. A version tag, branch name, or commit hash may be specified here. If the package name refers to a local git repo with a working tree, then its currently active branch is used. The default for other cases is to use the latest version tag, or if a package has none, the default branch, like &quot;main&quot; or &quot;master&quot;.</dd>
</dl>
<h3>install</h3>
<p>Installs packages from a configured package source or directly from a git URL. After installing, the package is marked as being &quot;loaded&quot; (see the <b>load</b> command).</p>
 
<pre>usage: zkg install [-h] [--skiptests] [--nodeps] [--nosuggestions] [--version VERSION] [--force]
                   [--user-var NAME=VAL]
                   package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--skiptests=False</b></dt> 
<dd>Skip running unit tests for packages before installation.</dd> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks putting your installed package collection into a broken or unusable state.</dd> 
<dt><b>--nosuggestions=False</b></dt> 
<dd>Skip automatically installing suggested packages.</dd> 
<dt><b>--version</b></dt> 
<dd>The version of the package to install. Only one package may be specified at a time when using this flag. A version tag, branch name, or commit hash may be specified here. If the package name refers to a local git repo with a working tree, then its currently active branch is used. The default for other cases is to use the latest version tag, or if a package has none, the default branch, like &quot;main&quot; or &quot;master&quot;.</dd> 
<dt><b>--force=False</b></dt> 
<dd>Don't prompt for confirmation or user variables.</dd> 
<dt><b>--user-var</b></dt> 
<dd>A user variable assignment. This avoids prompting for input and lets you provide a value when using --force. Use repeatedly as needed for multiple values.</dd>
</dl>
<h3>remove</h3>
<p>Unloads (see the <b>unload</b> command) and uninstalls a previously installed package.</p>
 
<pre>usage: zkg remove [-h] [--force] [--nodeps] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--force=False</b></dt> 
<dd>Skip the confirmation prompt.</dd> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks putting your installed package collection into a broken or unusable state.</dd>
</dl>
<p><b>NOTE:</b></p> <p>You may also say <b>uninstall</b>.</p><h3>purge</h3>
<p>Unloads (see the <b>unload</b> command) and uninstalls all previously installed packages.</p>
 
<pre>usage: zkg purge [-h] [--force]
</pre>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--force=False</b></dt> 
<dd>Skip the confirmation prompt.</dd>
</dl>
<h3>bundle</h3>
<p>This command creates a bundle file containing a collection of Zeek packages. If <b>--manifest</b> is used, the user supplies the list of packages to put in the bundle, else all currently installed packages are put in the bundle. A bundle file can be unpacked on any target system, resulting in a repeatable/specific set of packages being installed on that target system (see the <b>unbundle</b> command). This command may be useful for those that want to manage packages on a system that otherwise has limited network connectivity. E.g. one can use a system with an internet connection to create a bundle, transport that bundle to the target machine using whatever means are appropriate, and finally unbundle/install it on the target machine.</p>
 
<pre>usage: zkg bundle [-h] [--force] [--nodeps] [--nosuggestions] [--manifest MANIFEST [MANIFEST ...] --]
                  filename.bundle
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>filename.bundle</b></dt> 
<dd>The path of the bundle file to create. It will be overwritten if it already exists. Note that if --manifest is used before this filename is specified, you should use a double-dash, --, to first terminate that argument list.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--force=False</b></dt> 
<dd>Skip the confirmation prompt.</dd> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks creating a bundle of packages that is in a broken or unusable state.</dd> 
<dt><b>--nosuggestions=False</b></dt> 
<dd>Skip automatically bundling suggested packages.</dd> 
<dt><b>--manifest</b></dt> 
<dd>This may either be a file name or a list of packages to include in the bundle. If a file name is supplied, it should be in INI format with a single ``[bundle]`` section. The keys in that section correspond to package names and their values correspond to git version tags, branch names, or commit hashes. The values may be left blank to indicate that the latest available version should be used.</dd>
</dl>
<h3>unbundle</h3>
<p>This command unpacks a bundle file formerly created by the <b>bundle</b> command and installs all the packages contained within.</p>
 
<pre>usage: zkg unbundle [-h] [--replace] [--force] [--user-var NAME=VAL] filename.bundle
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>filename.bundle</b></dt> 
<dd>The path of the bundle file to install.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--replace=False</b></dt> 
<dd>Using this flag first removes all installed packages before then installing the packages from the bundle.</dd> 
<dt><b>--force=False</b></dt> 
<dd>Don't prompt for confirmation or user variables.</dd> 
<dt><b>--user-var</b></dt> 
<dd>A user variable assignment. This avoids prompting for input and lets you provide a value when using --force. Use repeatedly as needed for multiple values.</dd>
</dl>
<h3>refresh</h3>
<p>Retrieve latest package metadata from sources and checks whether any installed packages have available upgrades. Note that this does not actually upgrade any packages (see the <b>upgrade</b> command for that).</p>
 
<pre>usage: zkg refresh [-h] [--aggregate] [--fail-on-aggregate-problems] [--push]
                   [--sources SOURCES [SOURCES ...]]
</pre>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--aggregate=False</b></dt> 
<dd>Crawls the urls listed in package source zkg.index files and aggregates the metadata found in their zkg.meta (or legacy bro-pkg.meta) files. The aggregated metadata is stored in the local clone of the package source that zkg uses internally for locating package metadata. For each package, the metadata is taken from the highest available git version tag or the default branch, like &quot;main&quot; or &quot;master&quot;, if no version tags exist</dd> 
<dt><b>--fail-on-aggregate-problems=False</b></dt> 
<dd>When using --aggregate, exit with error when any packages trigger metadata problems. Normally such problems only cause a warning.</dd> 
<dt><b>--push=False</b></dt> 
<dd>Push all local changes to package sources to upstream repos</dd> 
<dt><b>--sources</b></dt> 
<dd>A list of package source names to operate on. If this argument is not used, then the command will operate on all configured sources.</dd>
</dl>
<h3>upgrade</h3>
<p>Uprades the specified package(s) to latest available version. If no specific packages are specified, then all installed packages that are outdated and not pinned are upgraded. For packages that are installed with <b>--version</b> using a git branch name, the package is updated to the latest commit on that branch, else the package is updated to the highest available git version tag.</p>
 
<pre>usage: zkg upgrade [-h] [--skiptests] [--nodeps] [--nosuggestions] [--force] [--user-var NAME=VAL]
                   [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--skiptests=False</b></dt> 
<dd>Skip running unit tests for packages before installation.</dd> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks putting your installed package collection into a broken or unusable state.</dd> 
<dt><b>--nosuggestions=False</b></dt> 
<dd>Skip automatically installing suggested packages.</dd> 
<dt><b>--force=False</b></dt> 
<dd>Don't prompt for confirmation or user variables.</dd> 
<dt><b>--user-var</b></dt> 
<dd>A user variable assignment. This avoids prompting for input and lets you provide a value when using --force. Use repeatedly as needed for multiple values.</dd>
</dl>
<h3>load</h3>
<p>The Zeek Package Manager keeps track of all packages that are marked as &quot;loaded&quot; and maintains a single Zeek script that, when loaded by Zeek (e.g. via <b>@load packages</b>), will load the scripts from all &quot;loaded&quot; packages at once. This command adds a set of packages to the &quot;loaded packages&quot; list.</p>
 
<pre>usage: zkg load [-h] [--nodeps] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>Name(s) of package(s) to load.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks putting your installed package collection into a broken or unusable state.</dd>
</dl>
<h3>unload</h3>
<p>The Zeek Package Manager keeps track of all packages that are marked as &quot;loaded&quot; and maintains a single Zeek script that, when loaded by Zeek, will load the scripts from all &quot;loaded&quot; packages at once. This command removes a set of packages from the &quot;loaded packages&quot; list.</p>
 
<pre>usage: zkg unload [-h] [--force] [--nodeps] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--force=False</b></dt> 
<dd>Skip the confirmation prompt.</dd> 
<dt><b>--nodeps=False</b></dt> 
<dd>Skip all dependency resolution/checks. Note that using this option risks putting your installed package collection into a broken or unusable state.</dd>
</dl>
<h3>pin</h3>
<p>Pinned packages are ignored by the <b>upgrade</b> command.</p>
 
<pre>usage: zkg pin [-h] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<h3>unpin</h3>
<p>Packages that are not pinned are automatically upgraded by the <b>upgrade</b> command</p>
 
<pre>usage: zkg unpin [-h] package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;.</dd>
</dl>
<h3>list</h3>
<p>Outputs a list of packages that match a given category.</p>
 
<pre>usage: zkg list [-h] [--nodesc] [--include-builtin] [{all,installed,not_installed,loaded,unloaded,outdated}]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>category</b></dt> 
<dd>Package category used to filter listing. <p>Possible choices: all, installed, not_installed, loaded, unloaded, outdated</p> </dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--nodesc=False</b></dt> 
<dd>Do not display description text, just the package name(s).</dd> 
<dt><b>--include-builtin=False</b></dt> 
<dd>Also output packages that Zeek has built-in. By default these are not shown.</dd>
</dl>
<h3>search</h3>
<p>Perform a substring search on package names and metadata tags. Surround search text with slashes to indicate it is a regular expression (e.g. <b>/text/</b>).</p>
 
<pre>usage: zkg search [-h] search_text [search_text ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>search_text</b></dt> 
<dd>The text(s) or pattern(s) to look for.</dd>
</dl>
<h3>info</h3>
<p>Shows detailed information/metadata for given packages. If the package is currently installed, additional information about the status of it is displayed. E.g. the installed version or whether it is currently marked as &quot;pinned&quot; or &quot;loaded.&quot;</p>
 
<pre>usage: zkg info [-h] [--version VERSION] [--nolocal] [--include-builtin] [--json] [--jsonpretty SPACES]
                [--allvers]
                package [package ...]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>package</b></dt> 
<dd>The name(s) of package(s) to operate on. The package may be named in several ways. If the package is part of a package source, it may be referred to by the base name of the package (last component of git URL) or its path within the package source. If two packages in different package sources have conflicting paths, then the package source name may be prepended to the package path to resolve the ambiguity. A full git URL may also be used to refer to a package that does not belong to a source. E.g. for a package source called &quot;zeek&quot; that has a package named &quot;foo&quot; located in &quot;alice/zkg.index&quot;, the following names work: &quot;foo&quot;, &quot;alice/foo&quot;, &quot;zeek/alice/foo&quot;. If a single name is given and matches one of the same categories as the &quot;list&quot; command, then it is automatically expanded to be the names of all packages which match the given category.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--version</b></dt> 
<dd>The version of the package metadata to inspect. A version tag, branch name, or commit hash and only one package at a time may be given when using this flag. If unspecified, the behavior depends on whether the package is currently installed. If installed, the metadata will be pulled from the installed version. If not installed, the latest version tag is used, or if a package has no version tags, the default branch, like &quot;main&quot; or &quot;master&quot;, is used.</dd> 
<dt><b>--nolocal=False</b></dt> 
<dd>Do not read information from locally installed packages. Instead read info from remote GitHub.</dd> 
<dt><b>--include-builtin=False</b></dt> 
<dd>Also output packages that Zeek has built-in. By default these are not shown.</dd> 
<dt><b>--json=False</b></dt> 
<dd>Output package information as JSON.</dd> 
<dt><b>--jsonpretty</b></dt> 
<dd>Optional number of spaces to indent for pretty-printed JSON output.</dd> 
<dt><b>--allvers=False</b></dt> 
<dd>When outputting package information as JSON, show metadata for all versions. This option can be slow since remote repositories may be cloned multiple times. Also, installed packages will show metadata only for the installed version unless the --nolocal option is given.</dd>
</dl>
<h3>config</h3>
<p>The default output of this command is a valid package manager config file that corresponds to the one currently being used, but also with any defaulted field values filled in. This command also allows for only the value of a specific field to be output if the name of that field is given as an argument to the command.</p>
 
<pre>usage: zkg config [-h] [{all,sources,user_vars,state_dir,script_dir,plugin_dir,bin_dir,zeek_dist}]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>config_param</b></dt> 
<dd>Name of a specific config file field to output. <p>Possible choices: all, sources, user_vars, state_dir, script_dir, plugin_dir, bin_dir, zeek_dist</p> </dd>
</dl>
<h3>autoconfig</h3>
<p>The output of this command is a valid package manager config file that is generated by using the <b>zeek-config</b> script that is installed along with Zeek. It is the suggested configuration to use for most Zeek installations. For this command to work, the <b>zeek-config</b> script must be in <b>PATH</b>, unless the --user option is given, in which case this creates a config that does not touch the Zeek installation.</p>
 
<pre>usage: zkg autoconfig [-h] [--force]
</pre>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--force=False</b></dt> 
<dd>Skip any confirmation prompt.</dd>
</dl>
<h3>env</h3>
<p>This command returns shell commands that, when executed, will correctly set <b>ZEEKPATH</b> and <b>ZEEK_PLUGIN_PATH</b> to use scripts and plugins from packages installed by the package manager. For this command to function properly, either have the <b>zeek-config</b> script (installed by zeek) in <b>PATH</b>, or have the <b>ZEEKPATH</b> and <b>ZEEK_PLUGIN_PATH</b> environment variables already set so this command can append package-specific paths to them.</p>
 
<pre>usage: zkg env [-h]
</pre>
<h3>create</h3>
<p>This command creates a new Zeek package in the directory provided via --packagedir. If this directory exists, zkg will not modify it unless you provide --force.</p>
 
<pre>usage: zkg create [-h] --packagedir DIR [--version VERSION] [--features FEATURE [FEATURE ...]]
                  [--template URL] [--force] [--user-var NAME=VAL]
</pre>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--packagedir</b></dt> 
<dd>Output directory into which to produce the new package. Required.</dd> 
<dt><b>--version</b></dt> 
<dd>The template version to use. A version tag, branch name, or commit hash may be specified here. If --template refers to a local git repo with a working tree, then zkg uses it as-is and the version is ignored. The default for other cases is to use the latest version tag, or if a template has none, the default branch, like &quot;main&quot; or &quot;master&quot;.</dd> 
<dt><b>--features</b></dt> 
<dd>Additional features to include in your package. Use the ``template info`` command for information about available features.</dd> 
<dt><b>--template</b></dt> 
<dd>By default, zkg uses its own package template. This makes it select an alternative.</dd> 
<dt><b>--force=False</b></dt> 
<dd>Don't prompt for confirmation or user variables.</dd> 
<dt><b>--user-var</b></dt> 
<dd>A user variable assignment. This avoids prompting for input and lets you provide a value when using --force. Use repeatedly as needed for multiple values.</dd>
</dl>
<h3>template info</h3>
<p>This command shows versions and supported features for a given package.</p>
 
<pre>usage: zkg template info [-h] [--json] [--jsonpretty SPACES] [--version VERSION] [URL]
</pre>
<dl> 
<dt><b>Positional arguments:</b></dt> 

</dl> <dl> 
<dt><b>URL</b></dt> 
<dd>URL of a package template repository, or local path to one. When not provided, the configured default template is used.</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>--json=False</b></dt> 
<dd>Output template information as JSON.</dd> 
<dt><b>--jsonpretty</b></dt> 
<dd>Optional number of spaces to indent for pretty-printed JSON output.</dd> 
<dt><b>--version</b></dt> 
<dd>The template version to report on. A version tag, branch name, or commit hash may be specified here. If the selected template refers to a local git repo, the version is ignored. The default for other cases is to use the latest version tag, or if a template has none, the default branch, like &quot;main&quot; or &quot;master&quot;.</dd>
</dl>
<h2>CONFIG FILE</h2>
<p>The <b>zkg</b> command-line tool uses an INI-format config file to allow users to customize their <i>Package Sources</i>, <i>Package</i> installation paths, Zeek executable/source paths, and other <b>zkg</b> options.</p>
<p>See the default/example config file below for explanations of the available options and how to customize them:</p> 
<pre># This is an example config file for zkg to explain what
# settings are possible as well as their default values.
# The order of precedence for how zkg finds/reads config files:
#
# (1) zkg --configfile=/path/to/custom/config
# (2) the ZKG_CONFIG_FILE environment variable
# (3) a config file located at $HOME/.zkg/config
# (4) if none of the above exist, then zkg uses builtin/default
#     values for all settings shown below
[sources]
# The default package source repository from which zkg fetches
# packages.  The default source may be removed, changed, or
# additional sources may be added as long as they use a unique key
# and a value that is a valid git URL.  The git URL may also use a
# suffix like &quot;@branch-name&quot; where &quot;branch-name&quot; is the name of a real
# branch to checkout (as opposed to the default branch, which is typically
# &quot;main&quot; or &quot;master&quot;). You can override the package source zkg puts
# in new config files (e.g. &quot;zkg autoconfig&quot;)  by setting the
# ZKG_DEFAULT_SOURCE environment variable.
zeek = https://github.com/zeek/packages
[paths]
# Directory where source repositories are cloned, packages are
# installed, and other package manager state information is
# maintained.  If left blank or with --user this defaults to
# $HOME/.zkg. In Zeek-bundled installations, it defaults to
# &lt;zeek_install_prefix&gt;/var/lib/zkg/.
state_dir =
# The directory where package scripts are copied upon installation.
# A subdirectory named &quot;packages&quot; is always created within the
# specified path and the package manager will copy the directory
# specified by the &quot;script_dir&quot; option of each package's zkg.meta
# (or legacy bro-pkg.meta) file there.
# If left blank or with --user this defaults to &lt;state_dir&gt;/script_dir.
# In Zeek-bundled installations, it defaults to
# &lt;zeek_install_prefix&gt;/share/zeek/site.
# If you decide to change this location after having already
# installed packages, zkg will automatically relocate them
# the next time you run any zkg command.
script_dir =
# The directory where package plugins are copied upon installation.
# A subdirectory named &quot;packages&quot; is always created within the
# specified path and the package manager will copy the directory
# specified by the &quot;plugin_dir&quot; option of each package's zkg.meta
# (or legacy bro-pkg.meta) file there.
# If left blank or with --user this defaults to &lt;state_dir&gt;/plugin_dir.
# In Zeek-bundled installations, it defaults to
# &lt;zeek_install_prefix&gt;/lib/zeek/plugins.
# If you decide to change this location after having already
# installed packages, zkg will automatically relocate them
# the next time you run any zkg command.
plugin_dir =
# The directory where executables from packages are linked into upon
# installation.  If left blank or with --user this defaults to &lt;state_dir&gt;/bin.
# In Zeek-bundled installations, it defaults to &lt;zeek_install_prefix&gt;/bin.
# If you decide to change this location after having already
# installed packages, zkg will automatically relocate them
# the next time you run any zkg command.
bin_dir =
# The directory containing Zeek distribution source code.  This is only
# needed when installing packages that contain Zeek plugins that are
# not pre-built. This value is generally not needed by most users other
# than plugin developers anymore.
zeek_dist =
[templates]
# The URL of the package template repository that the &quot;zkg create&quot; command
# will instantiate by default.
default = https://github.com/zeek/package-template
[user_vars]
# For any key in this section that is matched for value interpolation
# in a package's zkg.meta (or legacy bro-pkg.meta) file, the corresponding
# value is substituted during execution of the package's `build_command`.
# This section is typically automatically populated with the
# the answers supplied during package installation prompts
# and, as a convenience feature, used to recall the last-used settings
# during subsequent operations (e.g. upgrades) on the same package.
</pre>
<h2>AUTHOR</h2>
<p>The Zeek Project</p> <h2>COPYRIGHT</h2>
<p>2019, The Zeek Project</p>

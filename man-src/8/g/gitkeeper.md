---
title: "gitkeeper(8)"
name: "gitkeeper"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gitkeeper/"
description: "gitkeeper – Mirror files between git and an installed location."
---

<p>gitkeeper – Mirror files between git and an installed location.</p> <h2>SYNOPSIS</h2>
<p>gk [options] pull [host]</p><p>gk [options] push [host]</p><p>gk [options] export git-ref [host]</p><h2>DESCRIPTION</h2>
<p><b>gitkeeper</b> is a remote administration aid. It enables configuration files to be maintained locally, with a full history of changes, and synchronised on demand with a remote target system. This allows files to still be altered directly on the running system, if and/or when that is needed, with a simple method to get that all back in sync with the archived copy again later.</p>
<p>It uses <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) and <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) for all operations on the remote hosts. No special configuration beyond permission to use them is required. The use of an <b>ssh-agent</b> for managing remote logins may be an advantage though.</p>
<p>At its core, <b>gitkeeper</b> is really just a tool for managing bidirectional mirrors, of potentially sparse segments of the remote filesystem, so it's not strictly limited to being used for configuration files, nor is it strictly dependent upon <b><a href="/docs/linux/man/1-git/">git</a></b>(1) aside from the <b>export</b> option, but those are the primary uses that it was initially designed for.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>pull</b></dt> 
<dd>Pull files from the remote system into the local mirror. This will update the local directory content to match the live system, but it will not commit any files to git or change the local index state in any way. If you wish to commit changes imported in this way, you can just do that with normal git operations. <p>If the <i>host</i> parameter is not explicitly specified, then all defined hosts with names that do not begin with an '<b>@</b>' will be pulled.</p> </dd> 
<dt><b>push</b></dt> 
<dd>Push files from the local mirror to the remote system. This will push the state of the current working directory, regardless of whether the repository tree is currently clean or dirty. <p>If the <i>host</i> parameter is not explicitly specified, then all defined hosts with names that do not begin with an '<b>@</b>' will be pushed.</p> </dd> 
<dt><b>export</b></dt> 
<dd>Push files from a historical snapshot of the local mirror to the remote system. This will do a <b>git archive</b>(1) export of the given <i>git-ref</i> to a temporary directory, and then perform a <b>push</b> operation on that tree. It is equivalent to doing a <b>git checkout</b> of the desired ref, and then doing a <b>push</b> on that tree state, except it will respect any <b>gitattributes</b> you have set for what will be exported, and it will not change the current working directory state. <p>If the <i>host</i> parameter is not explicitly specified, then all hosts defined in the exported configuration will be pushed.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config</b> <i>file</i></dt> 
<dd>The file describing what should be mirrored and how. If not specified then <i>gk.conf</i> will be looked for in the directory that <b>gitkeeper</b> is invoked in. Usually this should be a relative path under that location, but an absolute path is permitted and may be useful in some circumstances. <p>If the <b>export</b> command is used, then this file is not read until after the export from git, and relative paths are resolved to files in the exported directory. This is usually what you want since the configuration from the exported snapshot will then be used. If you need to override that for some reason then you can use an absolute path to an alternate configuration file.</p> </dd> 
<dt><b>-l, --list</b></dt> 
<dd>Show the list of host aliases defined in the configuration file. If this is used with the <b>export</b> command, then the configuration of the exported snapshot will be shown.</dd> 
<dt><b>--init</b></dt> 
<dd>Create a skeleton configuration file. This is a convenience to get an initial configuration when bootstrapping a new mirror.</dd> 
<dt><b>-C, --chdir</b> <i>directory</i></dt> 
<dd>Change to the given directory before running <b>gitkeeper</b>. Normally you would just run it from the top level directory of the mirror, but this permits use from elsewhere in a similar way to what &quot;make -C directory&quot; allows.</dd> 
<dt><b>--destdir</b> <i>directory</i></dt> 
<dd>Prefix the remote paths to an alternate file system root. This always changes only the remote path, regardless of whether a <b>push</b> or <b>pull</b> operation is being performed. It acts like the &quot;DESTDIR&quot; option for &quot;make install&quot; and allows mirroring files to and from an alternative filesystem location but with the same subdirectory structure as what they would normally have. <p>You can use this to export files to a chroot, or to a temporary directory somewhere, so that they can be examined without replacing the real files on the remote system.</p> </dd> 
<dt><b>-u, --user</b></dt> 
<dd>Override the <b>remote_user</b> option from the configuration file for access to the remote host. There probably aren't many good reasons to ever use this option, it's a pretty blunt hammer which will override it everywhere, but it may be useful for exporting a mirror to some machine or location where it isn't usually expected to go.</dd> 
<dt><b>-n, --dry-run</b></dt> 
<dd>Don't actually copy any files, just show what would be done if this was a live run. If this is used with the <b>export</b> command, then the dry run will be performed on the requested snapshot.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show more detail about what is being done. This option may be passed multiple times to increase the level of verbosity even further. <p>If passed along with <b>--help</b> then more verbose documentation will be shown.</p> </dd> 
<dt><b>-?, --help</b></dt> 
<dd>Show this help, again.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The <b>gitkeeper</b> configuration file is expected to contain a single JSON Object, which will be parsed by perl's JSON::XS in its relaxed mode (which allows trailing commas after the final element of an array or object, and '#'-comments anywhere that whitespace would be permitted).</p> <h3>Global options</h3>
<p>There is only one required member of the top level object, though other options may also be specified there to be inherited as defaults if not overridden for a host or one of its sync sets.</p>
<dl> 
<dt><b>hosts</b></dt> 
<dd>The <b>hosts</b> member defines a JSON object in which each member is a host name alias that may be passed as the <i>host</i> parameter to <b>gitkeeper</b>. The alias names are not used for any other purpose than as the <i>host</i> identifier, and may be any JSON string value. No other options may be included directly in the <b>hosts</b> section. <p>If the host name begins with an '@' then that host will not be pulled or pushed by default when no host name is explicitly specified on the command line. Such hosts will only be used when they are explicitly named. This allows a subset of the hosts in a configuration file to be partitioned from each other, when operating on some host is an expensive but infrequent operation, or to allow the same set of local configuration files to be pushed to or pulled from multiple servers. This is useful when the same configuration is mirrored in multiple locations or when it may be staged before deployment (as is the case when testing is performed on a dev server before deploying to production).</p> </dd>
</dl>

<pre> {
    &quot;hosts&quot;: {
        &quot;host1&quot;: { ... },
        &quot;host2&quot;: { ... }
    }
 }
</pre> <h3>Per-host options</h3>
<p>There are two required members which must be specified directly for each host alias object. Other options may also be specified there which will override a global default for that host and be inherited as defaults for its sync sets, if not also overridden there.</p>
<dl> 
<dt><b>address</b></dt> 
<dd>The <b>address</b> member is a JSON string value, that defines the hostname or IP address used when connecting to the remote system. It must be a valid string that can be passed as the host part of a remote <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) path. It should not contain a <i>user</i> part (that should instead be set with the <b>remote_user</b> option), but may contain a port specification.</dd> 
<dt><b>sync</b></dt> 
<dd>The <b>sync</b> member is a JSON array of objects. It must contain at least one object, but there is no upper bound to the number which may be included. Each of the objects in the <b>sync</b> array define a mapping from a <b>remote_root</b> to a <b>local_root</b>, the paths which will be mirrored under those roots, and the <b>rsync</b> options which will be applied when transferring them.</dd>
</dl>

<pre> &quot;host1&quot;: {
    &quot;address&quot;: &quot;myhost.mydomain.org&quot;,
    &quot;sync&quot;:    [ { ... }, { ... } ]
 }
</pre> <h3>Sync set options</h3>
<p>Each object in the <b>sync</b> array has one required member that must be specified directly in it. Other options may also be specified there which will override the global and host defaults, and some of those options must also be defined in at least one of those places for each sync set.</p>
<dl> 
<dt><b>paths</b></dt> 
<dd>The <b>paths</b> member is an array of JSON string values which specify the files and/or directories under the <b>remote_root</b> which will be mirrored with their full directory structure. They may contain shell wildcards, but cannot contain brace expansions if the <b>rsync --protect-args</b> option is used. <p>They must all be relative paths (ie. they must not begin with a '/').</p> </dd>
</dl>

<pre> &quot;sync&quot;: [
    {
        &quot;paths&quot;: [ &quot;file1&quot;, &quot;dir1&quot;, &quot;dir2/subdir&quot;, &quot;dir3/*.conf&quot; ]
    }
 ]
</pre> <h3>Required options</h3>
<p>The following options must be defined for every sync set, though they may be configured in either the top level object as global defaults, in the host alias object for per-host defaults, or in the sync object itself.</p>
<dl> 
<dt><b>local_root</b></dt> 
<dd>A JSON string value that defines the local directory which remote <b>paths</b> will be mirrored under. This must be a relative path, which itself is rooted to the directory under which <b>gitkeeper</b> is invoked. <p>As a sanity check against accidents, this directory must already exist.</p> </dd> 
<dt><b>remote_root</b></dt> 
<dd>A JSON string value which defines the location on the remote system that the specified <b>paths</b> are relative to. This may be an absolute or relative path. A relative path will be rooted to the home directory of the <b>remote_user</b>. A value of &quot;&quot; may be used to specify the home directory of the <b>remote_user</b>.</dd>
</dl> <h3>Additional options</h3>
<p>The following options may be defined as global or per-host defaults, or set explicitly in each sync set. It is not an error for them not to be set, and a higher level default may be 'unset' by overriding it with an empty value.</p>
<dl> 
<dt><b>remote_user</b></dt> 
<dd>A JSON string which defines the username to use for access to the remote host. If not set, then the ssh default for the remote system will be used (as configured by .ssh/config or similar).</dd> 
<dt><b>rsync_opts</b></dt> 
<dd>A JSON array of string values containing options to be passed to all invocations of <b>rsync</b>, for both <b>push</b> and <b>pull</b> operations. No word splitting or shell quote stripping is done on the values used here, so each option must be its own array element. <p>Note that the <b>--relative</b> option is passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) by default for all invocations and does not need to be included in this set. If you really don't want that option for some reason, and understand the consequences of not passing it for this use, you can disable it with <b>--no-relative</b>, but there's probably no good reason to ever do that here.</p>  <pre> &quot;rsync_opts&quot;: [ &quot;--prune-empty-dirs&quot;,
                 &quot;--delete-excluded&quot;,
                 &quot;--filter=protect .s[a-w][a-z]&quot;
 ]
    </pre> </dd> 
<dt><b>rsync_pull_opts</b></dt> 
<dd>Similar to <b>rsync_opts</b> above, but options specified in this array are appended to those only for <b>pull</b> operations.</dd> 
<dt><b>rsync_push_opts</b></dt> 
<dd>Similar to <b>rsync_opts</b> above, but options specified in this array are appended to those only for <b>push</b> operations.</dd> 
<dt><b>rsync_include</b></dt> 
<dd>A JSON array of string values which will be passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) as <b>--include</b> options. This is a convenience which is equivalent to adding those to <b>rsync_opts</b> ie. the following configurations would be identical in their operation if no other ordering constraints for the filter rules applied.  <pre> &quot;rsync_opts&quot;:    [ &quot;--include=.s[a-w][a-z]/&quot; ]
 &quot;rsync_include&quot;: [ &quot;.s[a-w][a-z]/&quot; ]
    </pre> </dd> 
<dt><b>rsync_exclude</b></dt> 
<dd>A JSON array of string values which will be passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) as <b>--exclude</b> options. This is the same as <b>rsync_include</b> above, except for excludes.</dd> 
<dt><b>rsync_filter</b></dt> 
<dd>A JSON array of string values which will be passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) as <b>--filter</b> options. This is similar to the include and exclude options above, except it allows the full range of <b>rsync</b> filter rules to be used.</dd> 
<dt><b>rsync_pull_filter</b></dt> 
<dd>A JSON array of string values which will be passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) as <b>--filter</b> options (in addition to the include, exclude, and filter options above) only for <b>pull</b> operations.</dd> 
<dt><b>rsync_push_filter</b></dt> 
<dd>A JSON array of string values which will be passed to <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) as <b>--filter</b> options (in addition to the include, exclude, and filter options above) only for <b>push</b> operations.</dd> 
<dt><b>chown</b></dt> 
<dd>A JSON string value which will be passed to <b>rsync</b> as the <b>--chown</b> option for <b>push</b> operations to set file and directory ownership on the remote host. If this option is used, the <b>--owner</b> and <b>--group</b> options will automatically added too, otherwise it would have no effect. You must have superuser privilege on the remote host for this to work.  <pre> &quot;chown&quot;: &quot;root:bind&quot;
    </pre> </dd> 
<dt><b>chmod</b></dt> 
<dd>A JSON string value which will be passed to <b>rsync</b> as the <b>--chmod</b> option for <b>push</b> operations to set file and directory permissions on the remote host. If this option is used, the <b>--perms</b> option will automatically added too, otherwise it would have no effect. Valid values here are anything that the <b>rsync</b> option would accept.  <pre> &quot;chmod&quot;: &quot;D2755,F664&quot;
    </pre> </dd>
</dl> <h3>Pre- and Post- command hooks</h3>
<p>The following options may be used to execute arbitrary commands before and/or after a <b>pull</b> or <b>push</b> operation. The commands are executed on the local host, in the directory that <b>gitkeeper</b> was invoked in, as the user which <b>gitkeeper</b> was invoked as. They can be used to perform operations on the remote host by simply invoking <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) or similar themselves.</p>
<dl> 
<dt><b>pull_pre_command</b></dt> 
 
<dt><b>push_pre_command</b></dt> 
 
<dt><b>pull_post_command</b></dt> 
 
<dt><b>push_post_command</b></dt> 
<dd>A JSON array of string values containing the command to execute and the options to pass to it. This will be passed as an array to the perl <b>system()</b> command, so if the array contains multiple elements, then no word splitting or other shell interpretation will be performed. If it is a single string, then it will instead be passed to the local shell, with all the caveats that accompany doing that. <p>If the pre-command fails, then no transfer will take place. If the transfer fails for some reason then the post-command will not be executed.</p> <p>That might change later if we let this get more complex and begin passing status and other variables to the commands that are invoked, but at this stage, that isn't really needed for any current use we have, so I'm not going to complicate things now in anticipation of what later uses might require.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>./gk.conf</b></dt> 
<dd>The default configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git/">git</a></b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>gitkeeper</b> was written by Ron &lt;ron@debian.org&gt;.</p>

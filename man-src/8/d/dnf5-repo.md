---
title: "dnf5-repo(8)"
name: "dnf5-repo"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-repo/"
description: "dnf5-repo – Repo Command"
---

<p>dnf5-repo – Repo Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 repo &lt;subcommand&gt; [options] [&lt;repo-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>repo</b> command in <b>DNF5</b> offers several queries for getting information about repositories configured on the system.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List available repositories.</pre>  </dd> 
<dt><b><b>info</b></b></dt> 
<dd> <pre>Show detailed info about repositories.</pre>  </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--all</b></b></dt> 
<dd> <pre>Show information about all known repositories.</pre>  </dd> 
<dt><b><b>--enabled</b></b></dt> 
<dd> <pre>Show information only about enabled repositories.
This is the default behavior.</pre>  </dd> 
<dt><b><b>--disabled</b></b></dt> 
<dd> <pre>Show information only about disabled repositories.</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Show information in JSON format.
Similar information can be obtained with <b>dnf5 --dump-repo-config REPO_ID</b> command.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 repo info --all</b></b></dt> 
<dd> <pre>Print detailed info about all known repositories.</pre>  </dd> 
<dt><b><b>dnf5 repo list --disabled *-debuginfo</b></b></dt> 
<dd> <pre>Print disabled repositories related to debugging.</pre>  </dd> 
<dt><b><b>dnf5 config-manager setopt repo_id.enabled=0</b></b></dt> 
<dd> <pre>Persistently disable repository using the config-manager plugin command.
See <b>dnf5-config-manager(8)</b> for more details.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2> <dl> 
<dt>•</dt> 
<dd><b>dnf5 repo list --json</b> <p>The command returns a JSON array of objects, each describing one repository. Each object contains the following fields:</p> </dd>
</dl> <ul> <li><b>id</b> (string) - Repository ID.</li> <li><b>name</b> (string) - Repository name.</li> <li><b>is_enabled</b> (boolean) - Repository status, either <b>true</b> (enabled), or <b>false</b> (disabled).</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>dnf5 repo info --json</b> <p>The command returns a JSON array of objects, each describing one repository. Each object contains the following fields:</p> </dd>
</dl> <ul> <li><b>id</b> (string) - Repository ID.</li> <li><b>name</b> (string) - Repository name.</li> <li><b>is_enabled</b> (boolean) - Repository status, either <b>true</b> (enabled), or <b>false</b> (disabled).</li> <li><b>priority</b> (integer) - Repository priority.</li> <li><b>cost</b> (integer) - Repository cost.</li> <li><b>type</b> (string) - Repository type.</li> <li><b>exclude_pkgs</b> (array of strings) - List of excluded packages.</li> <li><b>include_pkgs</b> (array of strings) - List of included packages.</li> <li><b>timestamp</b> (integer) - Timestamp of the last metadata update, UNIX time.</li> <li><b>metadata_expire</b> (integer) - Metadata expiration time. If not set, value is taken from global config.</li> <li><b>skip_if_unavailable</b> (boolean) - Whether to skip the repository if it is unavailable.</li> <li><b>repo_file_path</b> (string) - Path to the repository file.</li> <li><b>base_url</b> (array of strings) - List of base URLs. They are “effective” base URLs, i.e., after expanding any variables included.</li> <li><b>metalink</b> (string) - Metalink URL.</li> <li><b>mirrorlist</b> (string) - Mirrorlist URL.</li> <li><b>gpg_key</b> (array of strings) - List of OpenPGP keys.</li> <li><b>repo_gpgcheck</b> (boolean) - Whether to perform GPG check of the repository metadata.</li> <li><b>pkg_gpgcheck</b> (boolean) - Whether to perform GPG check of the packages.</li> <li><b>available_pkgs</b> (integer) - Number of available packages in the repository.</li> <li><b>pkgs</b> (integer) - Number of packages in the repository.</li> <li><b>size</b> (integer) - Total size of packages in the repository, in bytes.</li> <li><b>content_tags</b> (array of strings) - List of content tags.</li> <li><b>distro_tags</b> (array of strings) - List of distro tags.</li> <li><b>revision</b> (string) - Repository revision.</li> <li><b>max_timestamp</b> (integer) - Maximum timestamp from repomd records; UNIX time.</li>
</ul>
<p>For more details about the fields, see the <b>REPO OPTIONS</b> section in dnf5.conf(5).</p> <h2>SEE ALSO</h2> <pre><b>dnf5(8)</b>, --dump-repo-config option
<b>dnf5.conf(5)</b>, Repo Options</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>

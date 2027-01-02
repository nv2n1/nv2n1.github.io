---
title: "dnf5daemon-dbus-api(8)"
name: "dnf5daemon-dbus-api"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5daemon-dbus-api/"
description: "dnf5daemon-dbus-api – DBus API Reference for Dnf5daemon"
---

<p>dnf5daemon-dbus-api – DBus API Reference for Dnf5daemon</p> <h2>SYNOPSIS</h2>
<p>D-Bus methods and arguments. Generated from D-Bus XMLs.</p><h2>DESCRIPTION</h2>
<p>Note: While most of the following methods can be invoked successfully by a regular user, authentication by an administrative user is required for some of them (e.g. <i>Goal.do_transaction()</i>, <i>Repo.confirm_key()</i>, <i>Repo.enable()</i>, <i>Repo.disable()</i>). This authentication is managed by calling <i>CheckAuthorization()</i> method of the <i>org.freedesktop.PolicyKit1.Authority</i> Polkit D-Bus interface. The <i>AllowUserInteraction</i> flag is set for this call, indicating that if an authentication agent is available, the call is blocked while the user is prompted to authenticate. A hardcoded timeout of 2 minutes is set for the user interaction.</p> <h2>INTERFACES</h2> <h3>org.rpm.dnf.v0.SessionManager interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.SessionManager</b></dt> 

</dl> <dl> 
<dt><b>method open_session(a{sv} options) -&gt; (o session_object_path)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- session configuration - an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>session_object_path</b> (<i>o</i>) -- object path to created Session object</dd>
</dl>
<p>Opens a new session.</p>
<p>Following configuration options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>load_system_repo: bool, default true</b></dt> 
<dd>If true information about currently installed packages is loaded.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>load_available_repos: bool, default true</b></dt> 
<dd>If true information about packages available in enabled repositories is loaded.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>config: map {string: string}</b></dt> 
<dd>Override configuration options.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>releasever: string</b></dt> 
<dd>Override releasever variable used for substitutions in repository configurations.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>locale: string</b></dt> 
<dd>Override server locale for this session. Affects language used in various error messages.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method close_session(o session_object_path) -&gt; (b success)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>session_object_path</b> (<i>o</i>) -- object path of session to close</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>success</b> (<i>b</i>) -- bool whether the requested session was successfully closed</dd>
</dl>
<p>Close session on given object path.</p>
<h3>org.rpm.dnf.v0.Base interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.Base</b></dt> 

</dl> <dl> 
<dt><b>method read_all_repos() -&gt; (b success)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>success</b> (<i>b</i>) -- <i>true</i> if repositories were successfully loaded, <i>false</i> otherwise.</dd>
</dl>
<p>Explicitly ask for loading repositories metadata.</p>

<dl> 
<dt><b>method clean_with_options(s cache_type, a{sv} options) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>cache_type</b> (<i>s</i>) -- cache type to clean up. Supported types are &quot;all&quot;, &quot;packages&quot;, &quot;metadata&quot;, &quot;dbcache&quot;, and &quot;expire-cache&quot;.</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- <i>true</i> if the cache was successfully cleaned, <i>false</i> otherwise.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains errors encountered while cleaning the cache.</li>
</ul>
<p>Remove or expire cached data.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method clean(s cache_type) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>cache_type</b> (<i>s</i>) -- cache type to clean up. Supported types are &quot;all&quot;, &quot;packages&quot;, &quot;metadata&quot;, &quot;dbcache&quot;, and &quot;expire-cache&quot;.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- <i>true</i> if the cache was successfully cleaned, <i>false</i> otherwise.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains errors encountered while cleaning the cache.</li>
</ul>
<p>Remove or expire cached data.</p>
<p>This is equivalent to call &quot;clean_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method reset() -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- <i>true</i> if the session was successfully reset, <i>false</i> otherwise.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains errors encountered while resetting the session</li>
</ul>
<p>Completely reset the session.</p>

<dl> 
<dt><b>signal download_add_new(o session_object_path, s download_id, s description, x total_to_download)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>download_id</b> (<i>s</i>) -- unique id of downloaded object (repo or package)</li> <li><b>description</b> (<i>s</i>) -- the description of the downloaded object</li> <li><b>total_to_download</b> (<i>x</i>) -- total bytes to download</li>
</ul>
<p>A new download has started.</p>

<dl> 
<dt><b>signal download_progress(o session_object_path, s download_id, x total_to_download, x downloaded)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>download_id</b> (<i>s</i>) -- unique id of downloaded object (repo or package)</li> <li><b>total_to_download</b> (<i>x</i>) -- total bytes to download</li> <li><b>downloaded</b> (<i>x</i>) -- bytes already downloaded</li>
</ul>
<p>Progress in downloading.</p>

<dl> 
<dt><b>signal download_mirror_failure(o session_object_path, s download_id, s message, s url, s metadata)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>download_id</b> (<i>s</i>) -- unique id of downloaded object (repo or package)</li> <li><b>message</b> (<i>s</i>) -- an error message</li> <li><b>url</b> (<i>s</i>) -- URL being downloaded</li> <li><b>metadata</b> (<i>s</i>) -- For repository metadata download contains metadata type</li>
</ul>
<p>Mirror failure during the download.</p>

<dl> 
<dt><b>signal download_end(o session_object_path, s download_id, u transfer_status, s message)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>download_id</b> (<i>s</i>) -- unique id of downloaded object (repo or package)</li> <li><b>transfer_status</b> (<i>u</i>) -- libdnf5::repo::DownloadCallbacks::TransferStatus (0 - successful, 1 - already exists, 2 - error)</li> <li><b>message</b> (<i>s</i>) -- error message in case of failed download</li>
</ul>
<p>Downloading has ended.</p>

<dl> 
<dt><b>signal repo_key_import_request(o session_object_path, s key_id, as user_ids, s key_fingerprint, s key_url, x timestamp)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>key_id</b> (<i>s</i>) -- OpenPGP key id</li> <li><b>user_ids</b> (<i>as</i>) -- User id</li> <li><b>key_fingerprint</b> (<i>s</i>) -- Fingerprint of the OpenPGP key</li> <li><b>key_url</b> (<i>s</i>) -- URL of the OpenPGP key</li> <li><b>timestamp</b> (<i>x</i>) -- timestamp when the key was created</li>
</ul>
<p>Request for repository key import confirmation.</p>

<dl> 
<dt><b>signal repo_key_imported(o session_object_path, s key_id, as user_ids, s key_fingerprint, s key_url, x timestamp)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>key_id</b> (<i>s</i>) -- OpenPGP key id</li> <li><b>user_ids</b> (<i>as</i>) -- User id</li> <li><b>key_fingerprint</b> (<i>s</i>) -- Fingerprint of the OpenPGP key</li> <li><b>key_url</b> (<i>s</i>) -- URL of the OpenPGP key</li> <li><b>timestamp</b> (<i>x</i>) -- timestamp when the key was created</li>
</ul>
<p>Informational signal emitted after a repository key was successfully imported.</p>
<h3>org.rpm.dnf.v0.rpm.Repo interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.rpm.Repo</b></dt> 

</dl> <dl> 
<dt><b>method list(a{sv} options) -&gt; (aa{sv} repositories)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>repositories</b> (<i>aa{sv}</i>) -- array of returned repositories with requested attributes</dd>
</dl>
<p>Get list of repositories that match to given filters.</p>
<p>Following options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>patterns: list of strings</b></dt> 
<dd>any repository with id matching to any of patterns is returned</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>repo_attrs: list of strings</b></dt> 
<dd>list of repository attributes that are returned</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>enable_disable: string (default &quot;enabled&quot;)</b></dt> 
<dd>When set to &quot;enabled&quot; or &quot;disabled&quot;, only enabled / disabled repositories are listed. Any other value means all repositories are returned.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method confirm_key_with_options(s key_id, b confirmed, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>key_id</b> (<i>s</i>) -- id of the key in question</li> <li><b>confirmed</b> (<i>b</i>) -- whether the key import is confirmed by user</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</li>
</ul>
<p>Confirm repository OpenPGP key import.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method confirm_key(s key_id, b confirmed) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>key_id</b> (<i>s</i>) -- id of the key in question</li> <li><b>confirmed</b> (<i>b</i>) -- whether the key import is confirmed by user</li>
</ul>
<p>Confirm repository OpenPGP key import.</p>
<p>This is equivalent to call &quot;confirm_key_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method enable_with_options(as repo_ids, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>repo_ids</b> (<i>as</i>) -- array of strings containing all repo ids to be enabled</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</li>
</ul>
<p>Enable repositories based on the list of given ids.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method enable(as repo_ids) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>repo_ids</b> (<i>as</i>) -- array of strings containing all repo ids to be enabled</dd>
</dl>
<p>Enable repositories based on the list of given ids.</p>
<p>This is equivalent to call &quot;enable_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method disable_with_options(as repo_ids, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>repo_ids</b> (<i>as</i>) -- array of strings containing all repo ids to be disabled</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</li>
</ul>
<p>Disable repositories based on the list of given ids.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method disable(as repo_ids) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>repo_ids</b> (<i>as</i>) -- array of strings containing all repo ids to be disabled</dd>
</dl>
<p>Disable repositories based on the list of given ids.</p>
<p>This is equivalent to call &quot;disable_with_options()&quot; with empty options.</p>
<h3>org.rpm.dnf.v0.rpm.Rpm interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.rpm.Rpm</b></dt> 

</dl> <dl> 
<dt><b>method list(a{sv} options) -&gt; (aa{sv} packages)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>packages</b> (<i>aa{sv}</i>) -- array of returned packages with requested attributes</dd>
</dl>
<p>Get list of packages that match to given filters. Since the method returns packages directly in the D-Bus method reply message, which has a limited size, there is a possibility that the requested package set size would exceed this limit. If you request a large number of packages and/or a great number of package attributes, please consider using the list_fd() method.</p>
<p>Following options and filters are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>package_attrs: list of strings</b></dt> 
<dd>list of package attributes that are returned. Supported attributes are name, epoch, version, release, arch, repo_id, from_repo_id, is_installed, install_size, download_size, buildtime, install_time, sourcerpm, summary, url, license, description, files, changelogs, provides, requires, requires_pre, conflicts, obsoletes, recommends, suggests, enhances, supplements, evr, nevra, full_nevra, reason, vendor, group.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_nevra: bool (default true)</b></dt> 
<dd>match patterns against available packages NEVRAs</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_provides: bool (default true)</b></dt> 
<dd>match patterns against available packages provides</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_filenames: bool (default true)</b></dt> 
<dd>match patterns against names of the files in available packages</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_binaries: bool (default true)</b></dt> 
<dd>match patterns against names of the binaries in <i>/usr/(s)bin</i> in available packages</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_src: bool (default true)</b></dt> 
<dd>include source rpms into the results</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>icase: bool (default true)</b></dt> 
<dd>ignore case while matching patterns</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>patterns: list of strings</b></dt> 
<dd>any package matching to any of patterns is returned</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>scope: string (default &quot;all&quot;)</b></dt> 
<dd>limit packages to one of &quot;all&quot;, &quot;installed&quot;, &quot;available&quot;, &quot;upgrades&quot;, &quot;upgradable&quot;</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>arch: list of strings</b></dt> 
<dd>limit the resulting set only to packages of given architectures</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>repo: list of strings</b></dt> 
<dd>limit the resulting set only to packages from given repositories</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>latest-limit: int</b></dt> 
<dd>limit the resulting set to only &lt;limit&gt; of latest packages for every name and architecture</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatprovides: list of strings</b></dt> 
<dd>limit the resulting set only to packages that provide any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatdepends: list of strings</b></dt> 
<dd>limit the resulting set only to packages that require, enhance, recommend, suggest or supplement any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatrequires: list of strings</b></dt> 
<dd>limit the resulting set only to packages that require any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatrecommends: list of strings</b></dt> 
<dd>limit the resulting set only to packages that recommend any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatenhances: list of strings</b></dt> 
<dd>limit the resulting set only to packages that enhance any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatsuggests: list of strings</b></dt> 
<dd>limit the resulting set only to packages that suggest any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatsupplements: list of strings</b></dt> 
<dd>limit the resulting set only to packages that supplement any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatobsoletes: list of strings</b></dt> 
<dd>limit the resulting set only to packages that obsolete any of given capabilities</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>whatconflicts: list of strings</b></dt> 
<dd>limit the resulting set only to packages that conflict with any of given capabilities</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method list_fd(a{sv} options, h file_descriptor) -&gt; (s transfer_id)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</li> <li><b>file_descriptor</b> (<i>h</i>) -- File descriptor opened for writing used to transfer data</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>transfer_id</b> (<i>s</i>) -- Identifier of this transfer. Used for signaling the end of transfer.</dd>
</dl>
<p>Retrieve a list of packages that match the provided filters. Packages are transmitted as a stream of JSON objects, with each JSON object representing one package as a dictionary. This stream is then written into the given file_descriptor. Unlike the list() method, this approach does not encounter issues with large output data. The server has a 30-second timeout during which it waits for the client to read data from the pipe if the pipe is full.</p>
<p>The same options as in list() method are supported.</p>

<dl> 
<dt><b>method install(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- an array of package specifications to be installed on the system</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify install behavior</li>
</ul>
<p>Mark packages specified by @pkg_specs for installation.</p>
<p>Following @options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>repo_ids: list of strings</b></dt> 
<dd>Identifiers of the repos from which the packages could be installed.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>skip_broken: boolean, default false</b></dt> 
<dd>Whether solver can skip packages with broken dependencies to resolve transaction</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>skip_unavailable: boolean, default false</b></dt> 
<dd>Whether nonexisting packages can be skipped.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method upgrade(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- an array of package specifications to be upgraded on the system</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify upgrade behavior</li>
</ul>
<p>Mark packages specified by @pkg_specs for upgrade.</p>
<p>Following @options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>repo_ids: list of strings</b></dt> 
<dd>Identifiers of the repos from which the packages could be upgraded.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method remove(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- an array of package specifications to be removed on the system</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify remove behavior</li>
</ul>
<p>Mark packages specified by @pkg_specs for removal.</p>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method distro_sync(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- array of package specifications to synchronize to the latest available versions</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify distro_sync behavior</li>
</ul>
<p>Following @options are supported:</p>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method downgrade(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- an array of package specifications to be downgraded on the system</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify downgrade behavior</li>
</ul>
<p>Mark packages specified by @pkg_specs for downgrade.</p>
<p>Following @options are supported:</p>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method reinstall(as pkg_specs, a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>pkg_specs</b> (<i>as</i>) -- an array of package specifications to be reinstalled on the system</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify reinstall behavior</li>
</ul>
<p>Mark packages specified by @pkg_specs for reinstall.</p>
<p>Following @options are supported:</p>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method system_upgrade(a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify system_upgrade behavior</dd>
</dl>
<p>Prepare a transaction for upgrade to the new distribution release. The prepared transaction should be executed during reboot (see <i>offline</i> option of the <i>do_transaction</i> method of the <i>Goal</i> interface). The method relies on the <i>releasever</i> option being correctly set to the new distribution release during the <i>open_session()</i> call.</p>
<p>Following @options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>mode: string (one of &quot;distrosync&quot;, &quot;upgrade&quot;, default is &quot;distrosync&quot;)</b></dt> 
<dd>By default the system_upgrade behaves like <i>dnf distro-sync</i>, always installing packages from the new release, even if they are older than the currently installed version. If set to &quot;upgrade&quot;, packages from the new release are not installed if they are older than what is currently installed (behave like <i>dnf upgrade</i>).</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>signal transaction_elem_progress(o session_object_path, s nevra, t processed, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package</li> <li><b>processed</b> (<i>t</i>) -- amount already processed</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Overall progress in transaction item processing. Called right before an item is processed.</p>

<dl> 
<dt><b>signal transaction_before_begin(o session_object_path, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>total</b> (<i>t</i>) -- number of elements in the rpm transaction</li>
</ul>
<p>Send right before the rpm transaction is run.</p>

<dl> 
<dt><b>signal transaction_after_complete(o session_object_path, b success)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>success</b> (<i>b</i>) -- true if the rpm transaction was completed successfully</li>
</ul>
<p>Send right after the rpm transaction run finished.</p>

<dl> 
<dt><b>signal transaction_action_start(o session_object_path, s nevra, u action, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package</li> <li><b>action</b> (<i>u</i>) -- one of the dnfdaemon::RpmTransactionItem::Actions enum</li> <li><b>total</b> (<i>t</i>) -- the disk space used/freed by the package after the action finishes</li>
</ul>
<p>Processing (installation or removal) of the package has started.</p>

<dl> 
<dt><b>signal transaction_action_progress(o session_object_path, s nevra, t processed, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package</li> <li><b>processed</b> (<i>t</i>) -- the portion of the package already installed/removed</li> <li><b>total</b> (<i>t</i>) -- the disk space used/freed by the package after the action finishes</li>
</ul>
<p>Progress in processing of the package. Note that there is a hardcoded limit that prevents sending more than one signal every 400 milliseconds to avoid overwhelming the user or D-Bus with excessive signals. For smaller packages there might be no progress signals or only the starting progress signal with @processed equal to 0.</p>

<dl> 
<dt><b>signal transaction_action_stop(o session_object_path, s nevra, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package</li> <li><b>total</b> (<i>t</i>) -- the disk space used/freed by the package after the action finishes</li>
</ul>
<p>Processing of the package has finished.</p>

<dl> 
<dt><b>signal transaction_script_start(o session_object_path, s nevra, u scriptlet_type)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package script belongs to</li> <li><b>scriptlet_type</b> (<i>u</i>) -- scriptlet type that started (pre, post,...)</li>
</ul>
<p>The scriptlet has started.</p>

<dl> 
<dt><b>signal transaction_script_stop(o session_object_path, s nevra, u scriptlet_type, t return_code)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package script belongs to</li> <li><b>scriptlet_type</b> (<i>u</i>) -- scriptlet type that started (pre, post,...)</li> <li><b>return_code</b> (<i>t</i>) -- return value of the script</li>
</ul>
<p>The scriptlet has successfully finished.</p>

<dl> 
<dt><b>signal transaction_script_error(o session_object_path, s nevra, u scriptlet_type, t return_code)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package script belongs to</li> <li><b>scriptlet_type</b> (<i>u</i>) -- scriptlet type that started (pre, post,...)</li> <li><b>return_code</b> (<i>t</i>) -- return value of the script</li>
</ul>
<p>The scriptlet has finished with an error.</p>

<dl> 
<dt><b>signal transaction_verify_start(o session_object_path, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Package files verification has started.</p>

<dl> 
<dt><b>signal transaction_verify_progress(o session_object_path, t processed, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>processed</b> (<i>t</i>) -- amount already processed</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Progress in processing of the package.</p>

<dl> 
<dt><b>signal transaction_verify_stop(o session_object_path, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Package files verification has finished.</p>

<dl> 
<dt><b>signal transaction_transaction_start(o session_object_path, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Preparation of transaction packages has started.</p>

<dl> 
<dt><b>signal transaction_transaction_progress(o session_object_path, t processed, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>processed</b> (<i>t</i>) -- amount already processed</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Progress in preparation of transaction packages.</p>

<dl> 
<dt><b>signal transaction_transaction_stop(o session_object_path, t total)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>total</b> (<i>t</i>) -- total to process</li>
</ul>
<p>Preparation of transaction packages has finished.</p>

<dl> 
<dt><b>signal transaction_unpack_error(o session_object_path, s nevra)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>session_object_path</b> (<i>o</i>) -- object path of the dnf5daemon session</li> <li><b>nevra</b> (<i>s</i>) -- full NEVRA of the package</li>
</ul>
<p>Error while unpacking the package.</p>

<dl> 
<dt><b>signal write_to_fd_finished(b success, s transfer_id, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- true if the transfer finished successfully</li> <li><b>transfer_id</b> (<i>s</i>) -- id of the finished transfer</li> <li><b>error_msg</b> (<i>s</i>) -- error message if the transfer was not successful.</li>
</ul>
<p>Notify the user that writing to the file descriptor with given transfer_id has finished and the descriptor has been closed.</p>
<h3>org.rpm.dnf.v0.Goal interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.Goal</b></dt> 

</dl> <dl> 
<dt><b>method resolve(a{sv} options) -&gt; (a(sssa{sv}a{sv}) transaction_items, u result)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify dependency resolving</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>transaction_items</b> (<i>a(sssa{sv}a{sv})</i>) -- array of (object_type, action, reason, {transaction_item_attributes}, {object}) tuples. object_type is one of libdnf5::transaction::TransactionItemType, action is one of libdnf5::transaction::TransactionItemAction, reason is one of libdnf5::transaction::TransactionItemReason enums. Each of these enums are represented as strings using corresponding libdnf5::transaction::*_to_string() methods. transaction_item_attributes is a map {attribute: value}. Currently &quot;reason_change_group_id&quot; attribute is used for target group id in case the action is ReasonChange and the reason Group, and &quot;replaces&quot; containing a vector of packages ids being replaced by this item. Finally the object is a map {attribute: value} and represents (according to object_type) package, group, environment, or module. These package attributes are returned: &quot;name&quot;, &quot;epoch&quot;, &quot;version&quot;, &quot;release&quot;, &quot;arch&quot;, &quot;repo_id&quot;, &quot;from_repo_id&quot;, &quot;package_size&quot;, &quot;install_size&quot;, &quot;evr&quot;, and &quot;reason&quot;. For groups the object contains &quot;groupid&quot; and &quot;name&quot; attributes.</li> <li><b>result</b> (<i>u</i>) -- problems detected during transaction resolving. Possible values are 0 - no problem, 1 - no problem, but some info / warnings are present or 2 - resolving failed.</li>
</ul>
<p>Resolve the transaction.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>allow_erasing: boolean, default false</b></dt> 
<dd>Whether removal of installed package is allowed to resolve the transaction.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method get_transaction_problems_string() -&gt; (as problems)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>problems</b> (<i>as</i>) -- array of strings containing all problems found during the transaction resolution.</dd>
</dl>
<p>Return all problems found during the transaction resolution as human readable messages.</p>

<dl> 
<dt><b>method get_transaction_problems() -&gt; (aa{sv} problems)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>problems</b> (<i>aa{sv}</i>) -- array of {key: value} maps</dd>
</dl>
<p>Return all problems found during the transaction resolution as structures. This is the list of problem keys: always present: action - see include/libdnf5/base/goal_elements.hpp: GoalAction problem - see include/libdnf5/base/goal_elements.hpp: GoalProblem optional: goal_job_settings - {string: variant}, settings used to resolve the goal spec - string, usually nevra of affected package additional_data - array of strings, more details on the problem solver_problems - problems reported by underlying libsolv</p>

<dl> 
<dt><b>method do_transaction(a{sv} options) -&gt; ()</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify transaction running</dd>
</dl>
<p>Perform the resolved transaction.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>comment: string</b></dt> 
<dd>Adds a comment to a transaction.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>offline: boolean, default false</b></dt> 
<dd>If true, the transaction will be prepared to run during the next reboot. Otherwise, it will run immediately.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>downloadonly: boolean, default false, since 5.2.16</b></dt> 
<dd>If true, only download the resolved package set without executing an RMP transaction. Along with the offline option, the offline transaction files are prepared, but the execution of the transaction is not initiated.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method cancel() -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- true if the cancellation was successfully requested</li> <li><b>error_msg</b> (<i>s</i>) -- error message if the cancellation was refused</li>
</ul>
<p>Cancel the transaction that was initiated by <i>do_transaction()</i>. The transaction can only be canceled during the package download phase. Once the RPM transaction has begun, cancellation is no longer permitted.</p>

<dl> 
<dt><b>method reset() -&gt; ()</b></dt> 
<dd>Reset the prepared rpm transaction. After this call the session is ready to perform another rpm transaction.</dd>
</dl>
<h3>org.rpm.dnf.v0.Offline interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.Offline</b></dt> 

</dl> <dl> 
<dt><b>method get_status() -&gt; (b pending, a{sv} transaction_status)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>pending</b> (<i>b</i>) -- boolean, true if there is a pending offline transaction</li> <li><b>transaction_status</b> (<i>a{sv}</i>) -- the status of the current offline dnf5 transaction</li>
</ul>
<p>Check whether there is an offline transaction configured for the next reboot initiated by dnf5 and return its status.</p>

<dl> 
<dt><b>method cancel_with_options(a{sv} options) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, returns <i>false</i> if there was an error during the transaction cancellation, or if the offline transaction was initiated by another tool than dnf5. Returns <i>true</i> if the offline transaction was successfully cancelled or if no offline transaction was configured.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while cancelling the transaction</li>
</ul>
<p>Cancel the dnf5 offline transaction configured for the next reboot. Offline updates scheduled by another tool are not cancelled.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method cancel() -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, returns <i>false</i> if there was an error during the transaction cancellation, or if the offline transaction was initiated by another tool than dnf5. Returns <i>true</i> if the offline transaction was successfully cancelled or if no offline transaction was configured.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while cancelling the transaction</li>
</ul>
<p>Cancel the dnf5 offline transaction configured for the next reboot. Offline updates scheduled by another tool are not cancelled.</p>
<p>This is equivalent to call &quot;cancel_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method clean_with_options() -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, returns <i>false</i> if there was an error during the transaction cleanup. Returns <i>true</i> if the offline transaction was successfully cleaned or if no offline transaction was configured.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while cleaning the transaction</li>
</ul>
<p>Cancel the dnf5 offline transaction configured for the next reboot and remove all stored offline transaction data, including downloaded packages. Offline updates scheduled by another tool are not affected.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method clean(a{sv} options) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>)</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, returns <i>false</i> if there was an error during the transaction cleanup. Returns <i>true</i> if the offline transaction was successfully cleaned or if no offline transaction was configured.</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while cleaning the transaction</li>
</ul>
<p>Cancel the dnf5 offline transaction configured for the next reboot and remove all stored offline transaction data, including downloaded packages. Offline updates scheduled by another tool are not affected.</p>
<p>This is equivalent to call &quot;clean_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method set_finish_action_with_options(s action, a{sv} options) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>action</b> (<i>s</i>) -- string, one of &quot;poweroff&quot;, or &quot;reboot&quot;. If set to &quot;poweroff&quot;, the system will be powered off after applying the offline transaction. Otherwise the system will reboot.</li> <li><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, true if the action was successfully set</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while setting the action</li>
</ul>
<p>Set the action that should be performed after the offline transaction is applied. If the <i>action</i> is &quot;poweroff&quot;, the system will be powered off, otherwise it will be rebooted (which is default). The call might fail in case there is no scheduled offline transaction, or the transaction was not scheduled using libdnf5.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method set_finish_action(s action) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>action</b> (<i>s</i>) -- string, one of &quot;poweroff&quot;, or &quot;reboot&quot;. If set to &quot;poweroff&quot;, the system will be powered off after applying the offline transaction. Otherwise the system will reboot.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, true if the action was successfully set</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while setting the action</li>
</ul>
<p>Set the action that should be performed after the offline transaction is applied. If the <i>action</i> is &quot;poweroff&quot;, the system will be powered off, otherwise it will be rebooted (which is default). The call might fail in case there is no scheduled offline transaction, or the transaction was not scheduled using libdnf5.</p>
<p>This is equivalent to call &quot;set_finish_action_with_options()&quot; with empty options.</p>

<dl> 
<dt><b>method schedule_for_next_boot(a{sv} options) -&gt; (b success, s error_msg)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs to modify the call behavior</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <ul> <li><b>success</b> (<i>b</i>) -- boolean, true if the offline transaction was successfully scheduled for the next boot</li> <li><b>error_msg</b> (<i>s</i>) -- string, contains error encountered while scheduling the transaction</li>
</ul>
<p>Schedule the prepared offline transaction for the next boot. This creates the magic symlink /system-update and sets the transaction status to &quot;ready&quot;. The system will not be rebooted; the caller is responsible for initiating the reboot when appropriate.</p>
<p>The call might fail if there is no offline transaction in the &quot;download-complete&quot; or &quot;ready&quot; state, or the transaction was not prepared using libdnf5.</p> <dl> 
<dt><b>Following @options are supported:</b></dt> 

</dl> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default true</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>
<h3>org.rpm.dnf.v0.comps.Group interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.comps.Group</b></dt> 

</dl> <dl> 
<dt><b>method list(a{sv} options) -&gt; (aa{sv} groups)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>groups</b> (<i>aa{sv}</i>) -- array of returned groups with requested attributes</dd>
</dl>
<p>Get list of groups that match to given filters.</p>
<p>Following options and filters are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>attributes: list of strings</b></dt> 
<dd>list of group attributes that are returned</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>match_group_id: bool (default true)</b></dt> 
<dd>match patterns against ids of the groups</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>match_group_name: bool (default false)</b></dt> 
<dd>match patterns against names of the groups</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>scope: string (default &quot;all&quot;)</b></dt> 
<dd>limit groups to one of &quot;all&quot;, &quot;installed&quot;, &quot;available&quot;</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_hidden: bool (default false)</b></dt> 
<dd>include hidden groups into the result</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>patterns: list of strings</b></dt> 
<dd>any group matching to any of patterns is returned</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>contains_pkgs: list of strings</b></dt> 
<dd>include only groups containing given packages</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>lang: string (default current locale)</b></dt> 
<dd>language code for translated_name and translated_description attributes</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>
<h3>org.rpm.dnf.v0.Advisory interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.Advisory</b></dt> 

</dl> <dl> 
<dt><b>method list(a{sv} options) -&gt; (aa{sv} advisories)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>advisories</b> (<i>aa{sv}</i>) -- array of returned advisories with requested attributes</dd>
</dl>
<p>Get list of security advisories that match to given filters.</p>
<p>Following options and filters are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>advisory_attrs: list of strings</b></dt> 
<dd>List of advisory attributes that are returned in <i>advisories</i> array. Supported attributes are &quot;advisoryid&quot;, &quot;name&quot;, &quot;title&quot;, &quot;type&quot;, &quot;severity&quot;, &quot;status&quot;, &quot;vendor&quot;, &quot;description&quot;, &quot;buildtime&quot;, &quot;message&quot;, &quot;rights&quot;, &quot;collections&quot;, and &quot;references&quot;.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>availability: string, default &quot;available&quot;</b></dt> 
<dd>Limit returned advisories based on their relation to installed packages. Accepted values are</dd>
</dl> <ul> <li>&quot;available&quot; to return only advisories containing newer versions of installed packages</li> <li>&quot;all&quot; - to return all advisories</li> <li>&quot;installed&quot; - to return only advisories containing equal or older versions of installed packages</li> <li>&quot;updates&quot; - to return only advisories containing newer versions of installed packages for which an update is available</li>
</ul>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>names: list of strings</b></dt> 
<dd>Consider only advisories with one of the given advisory identifiers. Values must be exact advisory IDs (e.g., &quot;FEDORA-2025-beb4c9a336&quot; or &quot;RHSA-2024:1234&quot;). Globs/wildcards and package names are not accepted in this option.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>types: list of strings</b></dt> 
<dd>Consider only advisories of given types. Possible types are &quot;security&quot;, &quot;bugfix&quot;, &quot;enhancement&quot;, and &quot;newpackage&quot;.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>contains_pkgs: list of strings</b></dt> 
<dd>Consider only advisories containing packages with names matching one of given glob patterns. Matching is performed against package base names (for example &quot;kernel&quot;, &quot;bash&quot;, &quot;buildah&quot;). NEVRA strings or name.arch forms are not supported.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>severities: list of strings</b></dt> 
<dd>Consider only advisories of given severity. Possible values are &quot;critical&quot;, &quot;important&quot;, &quot;moderate&quot;, &quot;low&quot;, and &quot;none&quot;.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>reference_bzs: list of strings</b></dt> 
<dd>Consider only advisories referencing given Bugzilla ticket ID. Expected values are numeric IDs, e.g. 123456.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>reference_cves: list of strings</b></dt> 
<dd>Consider only advisories referencing given CVE ID. Expected values are strings IDs in CVE format, e.g. CVE-2201-0123.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_bz: boolean, default False</b></dt> 
<dd>Consider only advisories referencing a Bugzilla ticket.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>with_cve: boolean, default False</b></dt> 
<dd>Consider only advisories referencing a CVE ticket.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>
<h3>org.rpm.dnf.v0.History interface</h3> <dl> 
<dt><b>interface org.rpm.dnf.v0.History</b></dt> 

</dl> <dl> 
<dt><b>method recent_changes(a{sv} options) -&gt; (a{saa{sv}} changeset)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>changeset</b> (<i>a{saa{sv}}</i>) -- a dictionary {&quot;&lt;type_of_change&gt;&quot;:[&lt;package&gt;,&lt;package&gt;,...]}</dd>
</dl>
<p>Get a list of packages that have been recently changed. The result represents the difference between the currently installed package set and the set at a given point in time.</p>
<p>The &quot;type_of_change&quot; key in the output dictionary can be one of the following: &quot;installed&quot;, &quot;removed&quot;, &quot;upgraded&quot;, or &quot;downgraded&quot;. The packages in the output are represented as dictionaries containing the requested set of attributes for the changed packages.</p>
<p>For installed, upgraded, and downgraded packages, the currently installed version is returned.</p>
<p>For upgraded and downgraded packages, the &quot;original_evr&quot; and &quot;original_arch&quot; attributes are also included, containing the package EVR and architecture before the change.</p>
<p>If requested, upgraded packages may also include an &quot;advisories&quot; list field, indicating the name of the updates that contain the upgraded (i.e., currently installed) version of the package. If the &quot;all_advisories&quot; option is set, advisories for all versions between the original and currently installed versions are also included.</p>
<p>For removed packages, only the name, arch, and evr of the removed version are provided.</p>
<p>All packages in the output include a &quot;transaction_time&quot; attribute (uint64, unix timestamp) indicating when the transaction that caused the change was completed.</p>
<p>Following options and filters are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>upgraded_packages: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include upgraded packages in the output.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>downgraded_packages: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include downgraded packages in the output.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>installed_packages: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include installed packages in the output.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>removed_packages: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include removed packages in the output.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>include_advisory: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include &quot;advisories&quot; to upgraded packages attributes.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>all_advisories: boolean, default &quot;false&quot;</b></dt> 
<dd>Only make sense with include_advisory=true. Include also advisories for all versions between the original and currently installed.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>package_attrs: list of strings, default [&quot;name&quot;, &quot;summary&quot;, &quot;evr&quot;, &quot;arch&quot;]</b></dt> 
<dd>List of package attributes that are returned for each changed package. Supported attributes are the same as in list() method of the Rpm interface.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>since: int64, unix timestamp</b></dt> 
<dd>Get changes since a given point in time.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>interactive: boolean, default false</b></dt> 
<dd>Set to &quot;true&quot;, when the operation is done by a user, thus user interaction like password prompts can be done.</dd>
</dl>
<p>Unknown options are ignored.</p>

<dl> 
<dt><b>method list(a{sv} options) -&gt; (aa{sv} transactions)</b></dt> 

</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<i>a{sv}</i>) -- an array of key/value pairs</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>transactions</b> (<i>aa{sv}</i>) -- array of transactions with their packages</dd>
</dl>
<p>Get a list of transactions from the history database. Each transaction includes metadata and categorized package changes.</p>
<p>The packages in each category are represented as dictionaries containing the requested set of attributes. For upgraded and downgraded packages, an &quot;original_evr&quot; attribute is included with the original package EVR.</p>
<p>Following options are supported:</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>limit: int64</b></dt> 
<dd>Maximum number of transactions to return.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>since: int64, unix timestamp</b></dt> 
<dd>Only return transactions completed after this time.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>reverse: boolean, default &quot;false&quot;</b></dt> 
<dd>If true, return oldest transactions first. Default is newest first.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>contains_pkgs: list of strings</b></dt> 
<dd>Filter to transactions containing packages with these names.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>transaction_attrs: list of strings, default [&quot;id&quot;, &quot;start&quot;, &quot;end&quot;, &quot;user_id&quot;, &quot;description&quot;, &quot;status&quot;]</b></dt> 
<dd>List of transaction attributes to include. Supported: id, start, end, user_id, description, status, releasever, comment.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>package_attrs: list of strings, default [&quot;name&quot;, &quot;arch&quot;, &quot;evr&quot;]</b></dt> 
<dd>List of package attributes to include. Supported: name, epoch, version, release, arch, evr, repo_id, action, reason.</dd>
</dl>
<dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>include_packages: boolean, default &quot;true&quot;</b></dt> 
<dd>Whether to include package lists (installed, removed, upgraded, downgraded).</dd>
</dl>
<p>Unknown options are ignored.</p>
<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>

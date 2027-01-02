---
title: "nvchecker-ini2toml(1)"
name: "nvchecker-ini2toml"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvchecker-ini2toml/"
description: "nvchecker – New version checker for software releases"
---

<p>nvchecker - New version checker for software releases</p>
<p><b>nvchecker</b> (short for <i>new version checker</i>) is for checking if a new version of some software has been released.</p>
<p>This is the version 2.0 branch. For the old version 1.x, please switch to the <b>v1.x</b> branch.</p>
 <h2>Dependency</h2> <ul> <li>Python 3.8+</li> <li>Python library: structlog, platformdirs, tomli (on Python &lt; 3.11)</li> <li>One of these Python library combinations (ordered by preference):</li>
</ul> <ul> <li>tornado + pycurl</li> <li>aiohttp</li> <li>httpx with http2 support (experimental; only latest version is supported)</li> <li>tornado</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>All commands used in your software version configuration files</dd>
</dl><h2>Install and Run</h2>
<p>To install:</p> 
<pre>pip3 install nvchecker
</pre>
<p>To use the latest code, you can also clone this repository and run:</p> 
<pre>python3 setup.py install
</pre>
<p>To see available options:</p> 
<pre>nvchecker --help
</pre>
<p>Run with one or more software version files:</p> 
<pre>nvchecker -c config_file.toml
</pre>
<p>A simple config file may look like:</p> 
<pre>[nvchecker]
source = &quot;github&quot;
github = &quot;lilydjwg/nvchecker&quot;
[python-toml]
source = &quot;pypi&quot;
pypi = &quot;toml&quot;
</pre>
<p>You normally will like to specify some &quot;version record files&quot;; see below.</p> <h3>JSON logging</h3>
<p>With <b>--logger=json</b> or <b>--logger=both</b>, you can get a structured logging for programmatically consuming. You can use <b>--json-log-fd=FD</b> to specify the file descriptor to send logs to (take care to do line buffering). The logging level option (<b>-l</b> or <b>--logging</b>) doesn't take effect with this.</p>
<p>The JSON log is one JSON string per line. The following documented events and fields are stable, undocumented ones may change without notice.</p> <dl> 
<dt><b>event=updated</b></dt> 
<dd>An update is detected. Fields <b>name</b>, <b>revision</b>, <b>old_version</b> and <b>version</b> are available. <b>old_version</b> may be <b>null</b> and <b>revision</b> may be absent.</dd> 
<dt><b>event=up-to-date</b></dt> 
<dd>There is no update. Fields <b>name</b> and <b>version</b> are available.</dd> 
<dt><b>event=no-result</b></dt> 
<dd>No version is detected. There may be an error. Fields <b>name</b> is available.</dd> 
<dt><b>level=error</b></dt> 
<dd>There is an error. Fields <b>name</b> and <b>exc_info</b> may be available to give further information.</dd>
</dl><h3>Upgrade from 1.x version</h3>
<p>There are several backward-incompatible changes from the previous 1.x version.</p> <dl> 
<dt>1.</dt> 
<dd>Version 2.x requires Python 3.7+ to run.</dd> 
<dt>2.</dt> 
<dd>The command syntax changes a bit. You need to use a <b>-c</b> switch to specify your software version configuration file (or use the default).</dd> 
<dt>3.</dt> 
<dd>The configuration file format has been changed from ini to toml &lt;https://toml.io/&gt;. You can use the <b>nvchecker-ini2toml</b> script to convert your old configuration files. However, comments and formatting will be lost, and some options may not be converted correctly.</dd> 
<dt>4.</dt> 
<dd>Several options have been renamed. <b>max_concurrent</b> to <b>max_concurrency</b>, and all option names have their <b>-</b> be replaced with <b>_</b>.</dd> 
<dt>5.</dt> 
<dd>All software configuration tables need a <b>source</b> option to specify which source is to be used rather than being figured out from option names in use. This enables additional source plugins to be discovered.</dd> 
<dt>6.</dt> 
<dd>The version record files have been changed to use JSON format (the old format will be converted on writing).</dd> 
<dt>7.</dt> 
<dd>The <b>vcs</b> source is removed. (It's available inside lilac &lt;https://github.com/archlinuxcn/lilac&gt; at the moment.) A <b>git</b> source is provided.</dd> 
<dt>8.</dt> 
<dd><b>include_tags_pattern</b> and <b>ignored_tags</b> are removed. Use List Options instead.</dd>
</dl><h2>Version Record Files</h2>
<p>Version record files record which version of the software you know or is available. They are a simple JSON object mapping software names to known versions.</p> <h3>The <b>nvtake</b> Command</h3>
<p>This command helps to manage version record files. It reads both old and new version record files, and a list of names given on the commandline. It then update the versions of those names in the old version record file.</p>
<p>This helps when you have known (and processed) some of the updated software, but not all. You can tell nvchecker that via this command instead of editing the file by hand.</p>
<p>This command will help most if you specify where you version record files are in your config file. See below for how to use a config file.</p> <h3>The <b>nvcmp</b> Command</h3>
<p>This command compares the <b>newver</b> file with the <b>oldver</b> one and prints out any differences as updates, e.g.:</p> 
<pre>$ nvcmp -c sample_source.toml
Sparkle Test App None -&gt; 2.0
test 0.0 -&gt; 0.1
</pre>
<h2>Configuration Files</h2>
<p>The software version source files are in toml &lt;https://toml.io/&gt; format. The <i>key name</i> is the name of the software. Following fields are used to tell nvchecker how to determine the current version of that software.</p>
<p>See sample_source.toml &lt;https://github.com/lilydjwg/nvchecker/blob/master/sample_config.toml&gt; for an example.</p> <h3>Configuration Table</h3>
<p>A special table named <b>__config__</b> provides some configuration options.</p>
<p>Relative path are relative to the source files, and <b>~</b> and environmental variables are expanded.</p>
<p>Currently supported options are:</p> <dl> 
<dt><b>oldver</b></dt> 
<dd>Specify a version record file containing the old version info.</dd> 
<dt><b>newver</b></dt> 
<dd>Specify a version record file to store the new version info.</dd> 
<dt><b>proxy</b></dt> 
<dd>The HTTP proxy to use. The format is <b>proto://host:port</b>, e.g. <b>http://localhost:8087</b>. Different backends have different level support for this, e.g. with <b>pycurl</b> you can use <b>socks5h://host:port</b> proxies.</dd> 
<dt><b>max_concurrency</b></dt> 
<dd>Max number of concurrent jobs. Default: 20.</dd> 
<dt><b>http_timeout</b></dt> 
<dd>Time in seconds to wait for HTTP requests. Default: 20.</dd> 
<dt><b>keyfile</b></dt> 
<dd>Specify a toml config file containing key (token) information. This file should contain a <b>keys</b> table, mapping key names to key values. See specific source for the key name(s) to use. <p>Sample <b>keyfile.toml</b>:</p> </dd>
</dl> 
<pre>[keys]
# https://github.com/settings/tokens
# scope: repo -&gt; public_repo
github = &quot;ghp_&lt;stripped&gt;&quot;
</pre>
<h3>Global Options</h3>
<p>The following options apply to every check sources. You can use them in any item in your configuration file.</p> <dl> 
<dt><b>prefix</b></dt> 
<dd>Strip the prefix string if the version string starts with it. Otherwise the version string is returned as-is. <p>If both <b>prefix</b> and <b>from_pattern</b>/<b>to_pattern</b> are used, <b>prefix</b> is applied first.</p> </dd> 
<dt><b>from_pattern, to_pattern</b></dt> 
<dd>Both are Python-compatible regular expressions. If <b>from_pattern</b> is found in the version string, it will be replaced with <b>to_pattern</b>. <p>If <b>from_pattern</b> is not found, the version string remains unchanged and no error is emitted.</p> </dd> 
<dt><b>missing_ok</b></dt> 
<dd>Suppress warnings and errors if a version checking module finds nothing. Not all sources support it.</dd> 
<dt><b>proxy</b></dt> 
<dd>The HTTP proxy to use. The format is <b>proto://host:port</b>, e.g. <b>http://localhost:8087</b>. Different backends have different level support for this, e.g. with <b>pycurl</b> you can use <b>socks5h://host:port</b> proxies. <p>Set it to <b>&quot;&quot;</b> (empty string) to override the global setting.</p> <p>This only works when the source implementation uses the builtin HTTP client, and doesn't work with the <b>aur</b> source because it's batched (however the global proxy config still applies).</p> </dd> 
<dt><b>user_agent</b></dt> 
<dd>The user agent string to use for HTTP requests.</dd> 
<dt><b>tries</b></dt> 
<dd>Try specified times when a network error occurs. Default is <b>1</b>. <p>This only works when the source implementation uses the builtin HTTP client.</p> </dd> 
<dt><b>httptoken</b></dt> 
<dd>A personal authorization token used to fetch the url with the <b>Authorization</b> header. The type of token depends on the authorization required.</dd>
</dl> <ul> <li>For Bearer token set : <b>Bearer &lt;Your_bearer_token&gt;</b></li> <li>For Basic token set : <b>Basic &lt;Your_base64_encoded_token&gt;</b></li>
</ul>
<p>In the keyfile add <b>httptoken_{name}</b> token.</p>
<dl> 
<dt><b>verify_cert</b></dt> 
<dd>Whether to verify the HTTPS certificate or not. Default is <b>true</b>.</dd>
</dl><h3>List Options</h3>
<p>The following options apply to sources that return a list. See individual source tables to determine whether they are supported.</p> <dl> 
<dt><b>include_regex</b></dt> 
<dd>Only consider version strings that match the given regex. The whole string should match the regex. Be sure to use <b>.*</b> when you mean it!</dd> 
<dt><b>exclude_regex</b></dt> 
<dd>Don't consider version strings that match the given regex. The whole string should match the regex. Be sure to use <b>.*</b> when you mean it! This option has higher precedence that <b>include_regex</b>; that is, if matched by this one, it's excluded even it's also matched by <b>include_regex</b>.</dd> 
<dt><b>sort_version_key</b></dt> 
<dd>Sort the version string using this key function. Choose among <b>parse_version</b>, <b>vercmp</b> and <b>awesomeversion</b>. Default value is <b>parse_version</b>. <b>parse_version</b> uses an old version of <b>pkg_resources.parse_version</b>. <b>vercmp</b> uses <b>pyalpm.vercmp</b>. <b>awesomeversion</b> uses awesomeversion &lt;https://github.com/ludeeus/awesomeversion&gt;.</dd> 
<dt><b>ignored</b></dt> 
<dd>Version strings that are explicitly ignored, separated by whitespace. This can be useful to avoid some known mis-named versions, so newer ones won't be &quot;overridden&quot; by the old broken ones.</dd>
</dl><h3>Search in a Webpage</h3> 
<pre>source = &quot;regex&quot;
</pre>
<p>Search through a specific webpage for the version string. This type of version finding has these fields:</p> <dl> 
<dt><b>url</b></dt> 
<dd>The URL of the webpage to fetch.</dd> 
<dt><b>encoding</b></dt> 
<dd>(<i>Optional</i>) The character encoding of the webpage, if <b>latin1</b> is not appropriate.</dd> 
<dt><b>regex</b></dt> 
<dd>A regular expression used to find the version string. <p>It can have zero or one capture group. The capture group or the whole match is the version string.</p> <p>When multiple version strings are found, the maximum of those is chosen.</p> </dd> 
<dt><b>post_data</b></dt> 
<dd>(<i>Optional</i>) When present, a <b>POST</b> request (instead of a <b>GET</b>) will be used. The value should be a string containing the full body of the request. The encoding of the string can be specified using the <b>post_data_type</b> option.</dd> 
<dt><b>post_data_type</b></dt> 
<dd>(<i>Optional</i>) Specifies the <b>Content-Type</b> of the request body (<b>post_data</b>). By default, this is <b>application/x-www-form-urlencoded</b>.</dd>
</dl><p>This source supports List Options.</p> <h3>Search in an HTTP header</h3> 
<pre>source = &quot;httpheader&quot;
</pre>
<p>Send an HTTP request and search through a specific header.</p> <dl> 
<dt><b>url</b></dt> 
<dd>The URL of the HTTP request.</dd> 
<dt><b>header</b></dt> 
<dd>(<i>Optional</i>) The header to look at. Default is <b>Location</b>. Another useful header is <b>Content-Disposition</b>.</dd> 
<dt><b>regex</b></dt> 
<dd>A regular expression used to find the version string. <p>It can have zero or one capture group. The capture group or the whole match is the version string.</p> <p>When multiple version strings are found, the maximum of those is chosen.</p> </dd> 
<dt><b>method</b></dt> 
<dd>(<i>Optional</i>) The HTTP method to use. Default is <b>HEAD</b>.</dd> 
<dt><b>follow_redirects</b></dt> 
<dd>(<i>Optional</i>) Whether to follow 3xx HTTP redirects. Default is <b>false</b>. If you are looking at a <b>Location</b> header, you shouldn't change this.</dd>
</dl><h3>Search with an HTML Parser</h3> 
<pre>source = &quot;htmlparser&quot;
</pre>
<p>Send an HTTP request and search through the body a specific xpath.</p> <dl> 
<dt><b>url</b></dt> 
<dd>The URL of the HTTP request.</dd> 
<dt><b>xpath</b></dt> 
<dd>An xpath expression used to find the version string.</dd> 
<dt><b>is_xml</b></dt> 
<dd>Set to <b>true</b> to use an XML parser instead of an HTML one.</dd> 
<dt><b>post_data</b></dt> 
<dd>(<i>Optional</i>) When present, a <b>POST</b> request (instead of a <b>GET</b>) will be used. The value should be a string containing the full body of the request. The encoding of the string can be specified using the <b>post_data_type</b> option.</dd> 
<dt><b>post_data_type</b></dt> 
<dd>(<i>Optional</i>) Specifies the <b>Content-Type</b> of the request body (<b>post_data</b>). By default, this is <b>application/x-www-form-urlencoded</b>.</dd>
</dl><p>This source can parse an RSS feed like this:</p> 
<pre>[ProxmoxVE]
source = &quot;htmlparser&quot;
url = &quot;https://my.proxmox.com/en/announcements/tag/proxmox-ve/rss&quot;
xpath = &quot;//item/title&quot;
is_xml = true
from_pattern = 'Proxmox VE ([\d.]+) released!'
to_pattern = '\1'
</pre>
<p><b>Note:</b></p> <p>An additional dependency &quot;lxml&quot; is required. You can use <b>pip install 'nvchecker[htmlparser]'</b>.</p><h3>Search with an JSON Parser (jq)</h3> 
<pre>source = &quot;jq&quot;
</pre>
<p>Send an HTTP request and search through the body with a specific <b>jq</b> filter.</p> <dl> 
<dt><b>url</b></dt> 
<dd>The URL of the HTTP request.</dd> 
<dt><b>filter</b></dt> 
<dd>An <b>jq</b> filter used to find the version string.</dd> 
<dt><b>post_data</b></dt> 
<dd>(<i>Optional</i>) When present, a <b>POST</b> request (instead of a <b>GET</b>) will be used. The value should be a string containing the full body of the request. The encoding of the string can be specified using the <b>post_data_type</b> option.</dd> 
<dt><b>post_data_type</b></dt> 
<dd>(<i>Optional</i>) Specifies the <b>Content-Type</b> of the request body (<b>post_data</b>). By default, this is <b>application/json</b>.</dd>
</dl><p>This source supports List Options.</p>
<p><b>Note:</b></p> <p>An additional dependency &quot;jq&quot; is required.</p><h3>Find with a Command</h3> 
<pre>source = &quot;cmd&quot;
</pre>
<p>Use a shell command line to get the version. The output is striped first, so trailing newlines do not bother.</p> <dl> 
<dt><b>cmd</b></dt> 
<dd>The command line to use. This will run with the system's standard shell (i.e. <b>/bin/sh</b>).</dd>
</dl><h3>Check AUR</h3> 
<pre>source = &quot;aur&quot;
</pre>
<p>Check Arch User Repository &lt;https://aur.archlinux.org/&gt; for updates. Per-item proxy setting doesn't work for this because several items will be batched into one request.</p> <dl> 
<dt><b>aur</b></dt> 
<dd>The package name in AUR. If empty, use the name of software (the <i>table name</i>).</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part.</dd> 
<dt><b>use_last_modified</b></dt> 
<dd>Append last modified time to the version.</dd>
</dl><h3>Check GitHub</h3> 
<pre>source = &quot;github&quot;
</pre>
<p>Check GitHub &lt;https://github.com/&gt; for updates. The version returned is in date format <b>%Y%m%d.%H%M%S</b>, e.g. <b>20130701.012212</b>, unless <b>use_latest_release</b>, <b>use_max_tag</b> or <b>use_max_release</b> is used. See below.</p> <dl> 
<dt><b>github</b></dt> 
<dd>The github repository, with author, e.g. <b>lilydjwg/nvchecker</b>.</dd> 
<dt><b>branch</b></dt> 
<dd>Which branch to track? Default: the repository's default.</dd> 
<dt><b>path</b></dt> 
<dd>Only commits containing this file path will be returned.</dd> 
<dt><b>host</b></dt> 
<dd>Hostname for self-hosted GitHub instance.</dd> 
<dt><b>use_latest_release</b></dt> 
<dd>Set this to <b>true</b> to check for the latest release on GitHub. <p>GitHub releases are not the same as git tags. You'll see big version names and descriptions in the release page for such releases, e.g. zfsonlinux/zfs's &lt;https://github.com/zfsonlinux/zfs/releases&gt;, and those small ones like nvchecker's &lt;https://github.com/lilydjwg/nvchecker/releases&gt; are only git tags that should use <b>use_max_tag</b> below.</p> <p>Will return the release's tag name instead of date. (For historical reasons it doesn't return the release name. See below to change.)</p> </dd> 
<dt><b>use_max_release</b></dt> 
<dd>Set this to <b>true</b> to check for the max release on GitHub. This option returns the largest one sorted by the <b>sort_version_key</b> option. Will return the tag name instead of date.</dd> 
<dt><b>use_release_name</b></dt> 
<dd>When <b>use_latest_release</b> or <b>use_max_release</b> is <b>true</b>, setting this to <b>true</b> will cause nvchecker to return the release name instead of the tag name.</dd> 
<dt><b>include_prereleases</b></dt> 
<dd>When <b>use_latest_release</b> or <b>use_max_release</b> is <b>true</b>, set this to <b>true</b> to take prereleases into account. <p>This returns the release names (not the tag names).</p> <p>This requires a token because it's using the v4 GraphQL API.</p> </dd> 
<dt><b>use_latest_tag</b></dt> 
<dd>Set this to <b>true</b> to check for the latest tag on GitHub. <p>This requires a token because it's using the v4 GraphQL API.</p> </dd> 
<dt><b>query</b></dt> 
<dd>When <b>use_latest_tag</b> is <b>true</b>, this sets a query for the tag. The exact matching method is not documented by GitHub.</dd> 
<dt><b>use_max_tag</b></dt> 
<dd>Set this to <b>true</b> to check for the max tag on GitHub. Unlike <b>use_max_release</b>, this option includes both annotated tags and lightweight ones, and return the largest one sorted by the <b>sort_version_key</b> option. Will return the tag name instead of date.</dd> 
<dt><b>token</b></dt> 
<dd>A personal authorization token used to call the API.</dd>
</dl><p>An authorization token may be needed in order to use <b>use_latest_tag</b>, <b>include_prereleases</b> or to request more frequently than anonymously.</p>
<p>To set an authorization token, you can set:</p> <ul> <li>the token option</li> <li>an entry in the keyfile for the host (e.g. <b>github.com</b>)</li> <li>an entry in your <b>netrc</b> file for the host</li>
</ul><p>This source supports List Options when <b>use_max_tag</b> or <b>use_max_release</b> is set.</p> <h3>Check Gitea</h3> 
<pre>source = &quot;gitea&quot;
</pre>
<p>Check Gitea &lt;https://gitea.com/&gt; for updates. The version returned is in date format <b>%Y%m%d</b>, e.g. <b>20130701</b>, unless <b>use_max_tag</b> is used. See below.</p> <dl> 
<dt><b>gitea</b></dt> 
<dd>The gitea repository, with author, e.g. <b>gitea/tea</b>.</dd> 
<dt><b>branch</b></dt> 
<dd>Which branch to track? Default: the repository's default.</dd> 
<dt><b>use_max_tag</b></dt> 
<dd>Set this to <b>true</b> to check for the max tag on Gitea. Will return the biggest one sorted by old <b>pkg_resources.parse_version</b>. Will return the tag name instead of date.</dd> 
<dt><b>use_latest_release</b></dt> 
<dd>Set this to <b>true</b> to check for the latest release name on gitea. <p>Gitea releases are not the same as git tags. You'll see big version names and descriptions in the release page for such releases, e.g. ciberandy/qiv's &lt;https://codeberg.org/ciberandy/qiv/releases&gt;</p> </dd> 
<dt><b>host</b></dt> 
<dd>Hostname for self-hosted Gitea instance.</dd> 
<dt><b>token</b></dt> 
<dd>Gitea authorization token used to call the API.</dd>
</dl><p>To set an authorization token, you can set:</p> <ul> <li>the token option</li> <li>an entry in the keyfile for the host (e.g. <b>gitea.com</b>)</li> <li>an entry in your <b>netrc</b> file for the host</li>
</ul><p>This source supports List Options when <b>use_max_tag</b> is set.</p> <h3>Check Gogs / Forgejo / Codeberg</h3>
<p>Please use the above &quot;gitea&quot; source. Gitea is a fork of Gogs &lt;https://gogs.io/&gt;. Forgejo &lt;https://forgejo.org/&gt; is a fork of Gitea. Codeberg is a code hosting provider that uses Forgejo. They share the same API endpoints nvchecker uses.</p>
<p>Alternatively, you can try the generic &quot;git&quot; source.</p> <h3>Check BitBucket</h3> 
<pre>source = &quot;bitbucket&quot;
</pre>
<p>Check BitBucket &lt;https://bitbucket.org/&gt; for updates. The version returned is in date format <b>%Y%m%d</b>, e.g. <b>20130701</b>, unless <b>use_max_tag</b> is used. See below.</p> <dl> 
<dt><b>bitbucket</b></dt> 
<dd>The bitbucket repository, with author, e.g. <b>lilydjwg/dotvim</b>.</dd> 
<dt><b>branch</b></dt> 
<dd>Which branch to track? Default: the repository's default.</dd> 
<dt><b>use_max_tag</b></dt> 
<dd>Set this to <b>true</b> to check for the max tag on BitBucket. Will return the biggest one sorted by old <b>pkg_resources.parse_version</b>. Will return the tag name instead of date.</dd> 
<dt><b>use_sorted_tags</b></dt> 
<dd>If <b>true</b>, tags are queried and sorted according to the <b>query</b> and <b>sort</b> keys. Will return the tag name instead of the date.</dd> 
<dt><b>query</b></dt> 
<dd>A query string use to filter tags when <b>use_sorted_tags</b> set (see here &lt;https://developer.atlassian.com/cloud/bitbucket/rest/intro/#querying&gt; for examples). The string does not need to be escaped.</dd> 
<dt><b>sort</b></dt> 
<dd>A field used to sort the tags when <b>use_sorted_tags</b> is set (see here &lt;https://developer.atlassian.com/cloud/bitbucket/rest/intro/#filtering&gt; for examples). Defaults to <b>-target.date</b> (sorts tags in descending order by date).</dd> 
<dt><b>max_page</b></dt> 
<dd>How many pages do we search for the max tag? Default is 3. This works when <b>use_max_tag</b> is set.</dd>
</dl><p>This source supports List Options when <b>use_max_tag</b> or <b>use_sorted_tags</b> is set.</p> <h3>Check GitLab</h3> 
<pre>source = &quot;gitlab&quot;
</pre>
<p>Check GitLab &lt;https://gitlab.com/&gt; for updates. The version returned is in date format <b>%Y%m%d</b>, e.g. <b>20130701</b>, unless <b>use_max_tag</b> is used. See below.</p> <dl> 
<dt><b>gitlab</b></dt> 
<dd>The gitlab repository, with author, e.g. <b>Deepin/deepin-music</b>.</dd> 
<dt><b>branch</b></dt> 
<dd>Which branch to track?</dd> 
<dt><b>use_max_tag</b></dt> 
<dd>Set this to <b>true</b> to check for the max tag on GitLab. Will return the biggest one sorted by old <b>pkg_resources.parse_version</b>. Will return the tag name instead of date.</dd> 
<dt><b>host</b></dt> 
<dd>Hostname for self-hosted GitLab instance.</dd> 
<dt><b>token</b></dt> 
<dd>GitLab authorization token used to call the API.</dd>
</dl><p>To set an authorization token, you can set:</p> <ul> <li>the token option</li> <li>an entry in the keyfile for the host (e.g. <b>gitlab.com</b>)</li> <li>an entry in your <b>netrc</b> file for the host</li>
</ul><p>This source supports List Options when <b>use_max_tag</b> is set.</p> <h3>Check PyPI</h3> 
<pre>source = &quot;pypi&quot;
</pre>
<p>Check PyPI &lt;https://pypi.python.org/&gt; for updates. Yanked releases are ignored.</p> <dl> 
<dt><b>pypi</b></dt> 
<dd>The name used on PyPI, e.g. <b>PySide</b>.</dd> 
<dt><b>use_pre_release</b></dt> 
<dd>Whether to accept pre release. Default is false.</dd>
</dl><p>This source supports List Options.</p>
<p><b>Note:</b></p> <p>An additional dependency &quot;packaging&quot; is required. You can use <b>pip install 'nvchecker[pypi]'</b>.</p><h3>Check RubyGems</h3> 
<pre>source = &quot;gems&quot;
</pre>
<p>Check RubyGems &lt;https://rubygems.org/&gt; for updates.</p> <dl> 
<dt><b>gems</b></dt> 
<dd>The name used on RubyGems, e.g. <b>sass</b>.</dd>
</dl><p>This source supports List Options.</p> <h3>Check NPM Registry</h3> 
<pre>source = &quot;npm&quot;
</pre>
<p>Check NPM Registry &lt;https://registry.npmjs.org/&gt; for updates.</p> <dl> 
<dt><b>npm</b></dt> 
<dd>The name used on NPM Registry, e.g. <b>coffee-script</b>.</dd>
</dl><p>To configure which registry to query, a source plugin option is available. You can specify like this:</p> 
<pre>[__config__.source.npm]
registry = &quot;https://registry.npm.taobao.org&quot;
</pre>
<h3>Check Hackage</h3> 
<pre>source = &quot;hackage&quot;
</pre>
<p>Check Hackage &lt;https://hackage.haskell.org/&gt; for updates.</p> <dl> 
<dt><b>hackage</b></dt> 
<dd>The name used on Hackage, e.g. <b>pandoc</b>.</dd>
</dl><h3>Check Maven</h3> 
<pre>source = &quot;maven&quot;
</pre>
<p>Check a Maven repository &lt;https://maven.apache.org/&gt; for updates.</p> <dl> 
<dt><b>repo</b></dt> 
<dd>URL of the repository to check (defaults to <b>https://repo1.maven.org/maven2</b>).</dd> 
<dt><b>group</b></dt> 
<dd>Group identifier for the coordinates.</dd> 
<dt><b>artifact</b></dt> 
<dd>Artifact identifier for the coordinates.</dd>
</dl><h3>Check CPAN</h3> 
<pre>source = &quot;cpan&quot;
</pre>
<p>Check MetaCPAN &lt;https://metacpan.org/&gt; for updates.</p> <dl> 
<dt><b>cpan</b></dt> 
<dd>The name used on CPAN, e.g. <b>YAML</b>.</dd>
</dl><h3>Check CRAN</h3> 
<pre>source = &quot;cran&quot;
</pre>
<p>Check CRAN &lt;https://cran.r-project.org/web/packages/&gt; for updates.</p> <dl> 
<dt><b>cran</b></dt> 
<dd>The name used on CRAN, e.g. <b>xml2</b>.</dd>
</dl><h3>Check Packagist</h3> 
<pre>source = &quot;packagist&quot;
</pre>
<p>Check Packagist &lt;https://packagist.org/&gt; for updates.</p> <dl> 
<dt><b>packagist</b></dt> 
<dd>The name used on Packagist, e.g. <b>monolog/monolog</b>.</dd>
</dl><h3>Check crates.io</h3> 
<pre>source = &quot;cratesio&quot;
</pre>
<p>Check crates.io &lt;https://crates.io/&gt; for updates. Yanked releases are ignored.</p> <dl> 
<dt><b>cratesio</b></dt> 
<dd>The crate name on crates.io, e.g. <b>tokio</b>.</dd> 
<dt><b>use_pre_release</b></dt> 
<dd>Whether to accept pre release. Default is false.</dd>
</dl><p>This source supports List Options.</p> <h3>Check Local Pacman Database</h3> 
<pre>source = &quot;pacman&quot;
</pre>
<p>This is used when you run <b>nvchecker</b> on an Arch Linux system and the program always keeps up with a package in your configured repositories for Pacman &lt;https://wiki.archlinux.org/title/Pacman&gt;.</p> <dl> 
<dt><b>pacman</b></dt> 
<dd>The package name to reference to.</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part.</dd>
</dl><h3>Check Arch Linux official packages</h3> 
<pre>source = &quot;archpkg&quot;
</pre>
<p>This enables you to track the update of Arch Linux official packages &lt;https://www.archlinux.org/packages/&gt;, without needing of pacman and an updated local Pacman databases.</p> <dl> 
<dt><b>archpkg</b></dt> 
<dd>Name of the Arch Linux package.</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part, only return part before <b>-</b>.</dd> 
<dt><b>provided</b></dt> 
<dd>Instead of the package version, return the version this package provides. Its value is what the package provides, and <b>strip_release</b> takes effect too. This is best used with libraries.</dd>
</dl><h3>Check Debian Linux official packages</h3> 
<pre>source = &quot;debianpkg&quot;
</pre>
<p>This enables you to track the update of Debian Linux official packages &lt;https://packages.debian.org&gt;, without needing of apt and an updated local APT database.</p> <dl> 
<dt><b>debianpkg</b></dt> 
<dd>Name of the Debian Linux source package.</dd> 
<dt><b>suite</b></dt> 
<dd>Name of the Debian release (jessie, wheezy, etc, defaults to sid)</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part.</dd>
</dl><h3>Check Ubuntu Linux official packages</h3> 
<pre>source = &quot;ubuntupkg&quot;
</pre>
<p>This enables you to track the update of Ubuntu Linux official packages &lt;https://packages.ubuntu.com/&gt;, without needing of apt and an updated local APT database.</p> <dl> 
<dt><b>ubuntupkg</b></dt> 
<dd>Name of the Ubuntu Linux source package.</dd> 
<dt><b>suite</b></dt> 
<dd>Name of the Ubuntu release (xenial, zesty, etc, defaults to None, which means no limit on suite)</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part.</dd>
</dl><h3>Check Repology</h3> 
<pre>source = &quot;repology&quot;
</pre>
<p>This enables you to track updates from Repology &lt;https://repology.org/&gt; (repology.org).</p> <dl> 
<dt><b>repology</b></dt> 
<dd>Name of the <b>project</b> to check.</dd> 
<dt><b>repo</b></dt> 
<dd>Check the version in this repo. This field is required.</dd> 
<dt><b>subrepo</b></dt> 
<dd>Check the version in this subrepo. This field is optional. When omitted all subrepos are queried.</dd>
</dl><p>This source supports List Options.</p> <h3>Check Anitya</h3> 
<pre>source = &quot;anitya&quot;
</pre>
<p>This enables you to track updates from Anitya &lt;https://release-monitoring.org/&gt; (release-monitoring.org).</p> <dl> 
<dt><b>anitya</b></dt> 
<dd><b>distro/package</b>, where <b>distro</b> can be a lot of things like &quot;fedora&quot;, &quot;arch linux&quot;, &quot;gentoo&quot;, etc. <b>package</b> is the package name of the chosen distribution.</dd> 
<dt><b>anitya_id</b></dt> 
<dd>The identifier of the project/package in anitya.</dd>
</dl><p>Note that either anitya or anitya_id needs to be specified, anitya_id is preferred when both specified.</p> <h3>Check Android SDK</h3> 
<pre>source = &quot;android_sdk&quot;
</pre>
<p>This enables you to track updates of Android SDK packages listed in <b>sdkmanager --list</b>.</p> <dl> 
<dt><b>android_sdk</b></dt> 
<dd>The package path prefix. This value is matched against the <b>path</b> attribute in all &lt;remotePackage&gt; nodes in an SDK manifest XML. The first match is used for version comparisons.</dd> 
<dt><b>repo</b></dt> 
<dd>Should be one of <b>addon</b> or <b>package</b>. Packages in <b>addon2-1.xml</b> use <b>addon</b> and packages in <b>repository2-1.xml</b> use <b>package</b>.</dd> 
<dt><b>channel</b></dt> 
<dd>Choose the target channel from one of <b>stable</b>, <b>beta</b>, <b>dev</b> or <b>canary</b>. This option also accepts a comma-separated list to pick from multiple channels. For example, the latest unstable version is picked with <b>beta,dev,canary</b>. The default is <b>stable</b>.</dd> 
<dt><b>host_os</b></dt> 
<dd>Choose the target OS for the tracked package from one of <b>linux</b>, <b>macosx</b>, <b>windows</b>. The default is <b>linux</b>. For OS-independent packages (e.g., Java JARs), this field is ignored.</dd>
</dl><p>This source supports List Options.</p> <h3>Check Sparkle framework</h3> 
<pre>source = &quot;sparkle&quot;
</pre>
<p>This enables you to track updates of macOS applications which using Sparkle framework &lt;https://sparkle-project.org/&gt;.</p> <dl> 
<dt><b>sparkle</b></dt> 
<dd>The url of the sparkle appcast.</dd> 
<dt><b>release_notes_language</b></dt> 
<dd>The language of release notes to return when localized release notes are available (defaults to <b>en</b> for English, the unlocalized release notes are used as a fallback)</dd>
</dl><h3>Check Pagure</h3> 
<pre>source = &quot;pagure&quot;
</pre>
<p>This enables you to check updates from Pagure &lt;https://pagure.io&gt;.</p> <dl> 
<dt><b>pagure</b></dt> 
<dd>The project name, optionally with a namespace.</dd> 
<dt><b>host</b></dt> 
<dd>Hostname of alternative instance like src.fedoraproject.org.</dd>
</dl><p>This source returns tags and supports List Options.</p> <h3>Check APT repository</h3> 
<pre>source = &quot;apt&quot;
</pre>
<p>This enables you to track the update of an arbitrary APT repository, without needing of apt and an updated local APT database.</p> <dl> 
<dt><b>pkg</b></dt> 
<dd>Name of the APT binary package.</dd> 
<dt><b>srcpkg</b></dt> 
<dd>Name of the APT source package.</dd> 
<dt><b>mirror</b></dt> 
<dd>URL of the repository.</dd> 
<dt><b>suite</b></dt> 
<dd>Name of the APT repository release (jessie, wheezy, etc)</dd> 
<dt><b>repo</b></dt> 
<dd>Name of the APT repository (main, contrib, etc, defaults to main)</dd> 
<dt><b>arch</b></dt> 
<dd>Architecture of the repository (i386, amd64, etc, defaults to amd64)</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part.</dd>
</dl><p>Note that either pkg or srcpkg needs to be specified (but not both) or the item name will be used as pkg.</p> <h3>Check RPM repository</h3> 
<pre>source = &quot;rpmrepo&quot;
</pre>
<p>This enables you to check latest package versions in an arbitrary RPM repository in <i>repomd</i> format used by package managers such as <b>dnf</b> (Fedora, RHEL, AlmaLinux etc.) or <b>zypper</b> (openSUSE) without the need for native RPM tools.</p> <dl> 
<dt><b>pkg</b></dt> 
<dd>Name of the RPM package (you can also use <b>rpmrepo</b> as with other sources, but <b>pkg</b> is preferred for clarity)</dd> 
<dt><b>repo</b></dt> 
<dd>URL of the repository (required, <b>repodata/repomd.xml</b> should be there)</dd> 
<dt><b>arch</b></dt> 
<dd>Architecture of the RPM package (<b>binary</b>, <b>src</b>, <b>any</b>, <b>x86_64</b>, <b>aarch64</b>, etc, defaults to <b>binary</b>)</dd>
</dl><p>This source supports List Options.</p>
<p><b>Note:</b></p> <p>An additional dependency &quot;lxml&quot; is required. You can use <b>pip install 'nvchecker[rpmrepo]'</b>.</p><h3>Check Git repository</h3> 
<pre>source = &quot;git&quot;
</pre>
<p>This enables you to check tags or branch commits of an arbitrary git repository, also useful for scenarios like a github project having too many tags.</p> <dl> 
<dt><b>git</b></dt> 
<dd>URL of the Git repository.</dd> 
<dt><b>use_commit</b></dt> 
<dd>Return a commit hash instead of tags.</dd> 
<dt><b>branch</b></dt> 
<dd>When <b>use_commit</b> is true, return the commit on the specified branch instead of the default one.</dd>
</dl><p>When this source returns tags (<b>use_commit</b> is not true) it supports List Options.</p> <h3>Check Mercurial repository</h3> 
<pre>source = &quot;mercurial&quot;
</pre>
<p>This enables you to check tags of an arbitrary mercurial (hg) repository.</p> <dl> 
<dt><b>mercurial</b></dt> 
<dd>URL of the Mercurial repository.</dd>
</dl><p>This source returns tags and supports List Options.</p> <h3>Check container registry</h3> 
<pre>source = &quot;container&quot;
</pre>
<p>This enables you to check tags of images on a container registry like Docker.</p> <dl> 
<dt><b>container</b></dt> 
<dd>The path (and tag) for the container image. For official Docker images, use namespace <b>library/</b> (e.g. <b>library/python</b>). <p>If no tag is given, it checks latest available tag (sort by tag name), otherwise, it checks the tag's update time.</p> </dd> 
<dt><b>registry</b></dt> 
<dd>The container registry host. Default: <b>docker.io</b></dd>
</dl><p><b>registry</b> and <b>container</b> are the host and the path used in the pull command. Note that the <b>docker</b> command allows omitting some parts of the container name while this plugin requires the full name. If the host part is omitted, use <b>docker.io</b>, and if there is no slash in the path, prepend <b>library/</b> to the path. Here are some examples:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Pull command</td> <td style="border-right-style: solid;">registry</td> <td>container</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">docker pull quay.io/prometheus/node-exporter</td> <td style="border-right-style: solid;">quay.io</td> <td>prometheus/node-exporter</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">docker pull quay.io/prometheus/node-exporter:master</td> <td style="border-right-style: solid;">quay.io</td> <td>prometheus/node-exporter:master</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">docker pull openeuler/openeuler</td> <td style="border-right-style: solid;">docker.io</td> <td>openeuler/openeuler</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">docker pull openeuler/openeuler:20.03-lts</td> <td style="border-right-style: solid;">docker.io</td> <td>openeuler/openeuler:20.03-lts</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">docker pull python</td> <td style="border-right-style: solid;">docker.io</td> <td>library/python</td> </tr> <tr> <td style="border-right-style: solid;">docker pull python:3.11</td> <td style="border-right-style: solid;">docker.io</td> <td>library/python:3.11</td> </tr>
</table>
<p>If no tag is given, this source returns tags and supports List Options.</p> <h3>Check ALPM database</h3> 
<pre>source = &quot;alpm&quot;
</pre>
<p>Check package updates in a local ALPM database.</p> <dl> 
<dt><b>alpm</b></dt> 
<dd>Name of the package.</dd> 
<dt><b>repo</b></dt> 
<dd>Name of the package repository in which the package resides. If not provided, nvchecker will use <b>repos</b> value, see below.</dd> 
<dt><b>repos</b></dt> 
<dd>An array of possible repositories in which the package may reside in, nvchecker will use the first repository which contains the package. If not provided, <b>core</b>, <b>extra</b> and <b>multilib</b> will be used, in that order.</dd> 
<dt><b>dbpath</b></dt> 
<dd>Path to the ALPM database directory. Default: <b>/var/lib/pacman</b>. You need to update the database yourself.</dd> 
<dt><b>strip_release</b></dt> 
<dd>Strip the release part, only return the part before <b>-</b>.</dd> 
<dt><b>provided</b></dt> 
<dd>Instead of the package version, return the version this package provides. Its value is what the package provides, and <b>strip_release</b> takes effect too. This is best used with libraries.</dd>
</dl><p><b>Note:</b></p> <p>An additional dependency &quot;pyalpm&quot; is required.</p><h3>Check ALPM files database</h3> 
<pre>source = &quot;alpmfiles&quot;
</pre>
<p>Search package files in a local ALPM files database. The package does not need to be installed. This can be useful for checking shared library versions if a package does not list them in its <b>provides</b>.</p> <dl> 
<dt><b>pkgname</b></dt> 
<dd>Name of the package.</dd> 
<dt><b>filename</b></dt> 
<dd>Regular expression for the file path. If it contains one matching group, that group is returned. Otherwise return the whole file path. Paths do not have an initial slash. For example, <b>usr/lib/libuv\\.so\\.([^.]+)</b> matches the major shared library version of libuv.</dd> 
<dt><b>repo</b></dt> 
<dd>Name of the package repository in which the package resides. If not provided, search all repositories.</dd> 
<dt><b>strip_dir</b></dt> 
<dd>Strip directory from the path before matching. Defaults to <b>false</b>.</dd> 
<dt><b>dbpath</b></dt> 
<dd>Path to the ALPM database directory. Default: <b>/var/lib/pacman</b>. You need to update the database yourself with <b>pacman -Fy</b>.</dd>
</dl><h3>Check Open Vsx</h3> 
<pre>source = &quot;openvsx&quot;
</pre>
<p>Check Open Vsx &lt;https://open-vsx.org/&gt; for updates.</p> <dl> 
<dt><b>openvsx</b></dt> 
<dd>The extension's Unique Identifier on open-vsx.org, e.g. <b>ritwickdey.LiveServer</b>.</dd>
</dl><h3>Check Visual Studio Code Marketplace</h3> 
<pre>source = &quot;vsmarketplace&quot;
</pre>
<p>Check Visual Studio Code Marketplace &lt;https://marketplace.visualstudio.com/vscode/&gt; for updates.</p> <dl> 
<dt><b>vsmarketplace</b></dt> 
<dd>The extension's Unique Identifier on marketplace.visualstudio.com/vscode, e.g. <b>ritwickdey.LiveServer</b>.</dd>
</dl><h3>Check Go packages and modules</h3> 
<pre>source = &quot;go&quot;
</pre>
<p>Check Go packages and modules &lt;https://pkg.go.dev/&gt; for updates.</p> <dl> 
<dt><b>go</b></dt> 
<dd>The name of Go package or module, e.g. <b>github.com/caddyserver/caddy/v2/cmd</b>.</dd>
</dl><h3>Check opam repository</h3> 
<pre>source = &quot;opam&quot;
</pre>
<p>This enables you to check latest package versions in an arbitrary <i>opam repository &lt;https://opam.ocaml.org/doc/Manual.html#Repositories&gt;</i> without the need for the opam command line tool.</p> <dl> 
<dt><b>pkg</b></dt> 
<dd>Name of the opam package</dd> 
<dt><b>repo</b></dt> 
<dd>URL of the repository (optional, the default <b>https://opam.ocaml.org</b> repository is used if not specified)</dd>
</dl><p>This source supports List Options.</p> <h3>Check Snapcraft</h3> 
<pre>source = &quot;snapcraft&quot;
</pre>
<p>This source allows you to check the latest package versions in the Snapcraft &lt;https://snapcraft.io&gt;.</p> <dl> 
<dt><b>snap</b></dt> 
<dd>Name of the snap package.</dd> 
<dt><b>channel</b></dt> 
<dd>Name of the channel.</dd>
</dl><h3>Combine others' results</h3> 
<pre>source = &quot;combiner&quot;
</pre>
<p>This source can combine results from other entries.</p> <dl> 
<dt><b>from</b></dt> 
<dd>A list of entry names to wait results for.</dd> 
<dt><b>format</b></dt> 
<dd>A format string to combine the results into the final string.</dd>
</dl><p>Example:</p> 
<pre>[entry-1]
source = &quot;cmd&quot;
cmd = &quot;echo 1&quot;
[entry-2]
source = &quot;cmd&quot;
cmd = &quot;echo 2&quot;
[entry-3]
source = &quot;combiner&quot;
from = [&quot;entry-1&quot;, &quot;entry-2&quot;]
format = &quot;$1-$2&quot;
</pre>
<h3>Manually updating</h3> 
<pre>source = &quot;manual&quot;
</pre>
<p>This enables you to manually specify the version (maybe because you want to approve each release before it gets to the script).</p> <dl> 
<dt><b>manual</b></dt> 
<dd>The version string.</dd>
</dl><h3>Extending</h3>
<p>It's possible to extend the supported sources by writing plugins. See plugin for documentation.</p>

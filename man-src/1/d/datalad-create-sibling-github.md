---
title: "datalad-create-sibling-github(1)"
name: "datalad-create-sibling-github"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create-sibling-github/"
description: "datalad create-sibling-github – create dataset sibling on GitHub.org (or an enterprise deployment)."
---

<p><b>datalad create-sibling-github</b> - create dataset sibling on GitHub.org (or an enterprise deployment).</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create-sibling-github [-h] [--dataset DATASET] [-r] [-R LEVELS] [-s NAME] [--existing {skip|error|reconfigure|replace}] [--github-login TOKEN] [--credential NAME] [--github-organization NAME] [--access-protocol {https|ssh|https-ssh}] [--publish-depends SIBLINGNAME] [--private] [--description DESCRIPTION] [--dryrun] [--dry-run] [--api URL] [--version] [&lt;org-name&gt;/]&lt;repo-(base)name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>GitHub is a popular commercial solution for code hosting and collaborative development. GitHub cannot host dataset content (but see LFS, http://handbook.datalad.org/r.html?LFS). However, in combination with other data sources and siblings, publishing a dataset to GitHub can facilitate distribution and exchange, while still allowing any dataset consumer to obtain actual data content from alternative sources.</p>
<p>In order to be able to use this command, a personal access token has to be generated on the platform (Account-&gt;Settings-&gt;Developer Settings-&gt;Personal access tokens-&gt;Generate new token).</p>
<p>This command can be configured with &quot;datalad.create-sibling-ghlike.extra-remote-settings.NETLOC.KEY=VALUE&quot; in order to add any local KEY = VALUE configuration to the created sibling in the local `.git/config` file. NETLOC is the domain of the Github instance to apply the configuration for. This leads to a behavior that is equivalent to calling datalad's ``siblings('configure', ...)``||``siblings configure`` command with the respective KEY-VALUE pair after creating the sibling. The configuration, like any other, could be set at user- or system level, so users do not need to add this configuration to every sibling created with the service at NETLOC themselves.</p>
<p>Changed in version 0.16 <br/> The API has been aligned with the some ``create-sibling-...`` <br/> commands of other GitHub-like services, such as GOGS, GIN, <br/> GitTea.</p>
<p>Deprecated in version 0.16 <br/> The ``--dryrun`` option will be removed in a future release, use <br/> the renamed ``--dry-run`` option instead. <br/> The ``--github-login`` option will be removed in a future <br/> release, use the ``--credential`` option instead. <br/> The ``--github-organization`` option will be <br/> removed in a future release, prefix the repository name with ``&lt;org&gt;/`` <br/> instead.</p> <h3>Examples</h3>
<p>Use a new sibling on GIN as a common data source that is auto- available when cloning from GitHub::</p>
<p> <br/> % datalad create-sibling-gin myrepo -s gin</p>
<p> <br/> # the sibling on GitHub will be used for collaborative work <br/> % datalad create-sibling-github myrepo -s github</p>
<p> <br/> # register the storage of the public GIN repo as a data source <br/> % datalad siblings configure -s gin --as-common-datasrc gin-storage</p>
<p> <br/> # announce its availability on github <br/> % datalad push --to github</p> <h2>OPTIONS</h2>
<dl> 
<dt>[&lt;org-name&gt;/]&lt;repo-(base)name&gt;</dt> 
<dd>repository name, optionally including an '&lt;organization&gt;/' prefix if the repository shall not reside under a user's namespace. When operating recursively, a suffix will be appended to this name for each subdataset. Constraints: value must be a string  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--dataset</b> <i>DATASET</i>, <b>-d</b> <i>DATASET</i></dt> 
<dd>dataset to create the publication target for. If not given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>-s</b> NAME, <b>--name</b> NAME</dt> 
<dd>name of the sibling in the local dataset installation (remote name). Constraints: value must be a string or value must be NONE [Default: 'github']</dd> 
<dt><b>--existing</b> {skip|error|reconfigure|replace}</dt> 
<dd>behavior when already existing or configured siblings are discovered: skip the dataset ('skip'), update the configuration ('reconfigure'), or fail ('error'). DEPRECATED DANGER ZONE: With 'replace', an existing repository will be irreversibly removed, re-initialized, and the sibling (re-)configured (thus implies 'reconfigure'). REPLACE could lead to data loss! In interactive sessions a confirmation prompt is shown, an exception is raised in non-interactive sessions. The 'replace' mode will be removed in a future release. Constraints: value must be one of ('skip', 'error', 'reconfigure', 'replace') [Default: 'error']</dd> 
<dt><b>--github-login</b> TOKEN</dt> 
<dd>Deprecated, use the credential parameter instead. If given must be a personal access token. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--credential</b> NAME</dt> 
<dd>name of the credential providing a personal access token to be used for authorization. The token can be supplied via configuration setting 'datalad.credential.&lt;name&gt;.token', or environment variable DATALAD_CREDENTIAL_&lt;NAME&gt;_TOKEN, or will be queried from the active credential store using the provided name. If none is provided, the host-part of the API URL is used as a name (e.g. 'https://api.github.com' -&gt; 'api.github.com'). Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--github-organization</b> NAME</dt> 
<dd>Deprecated, prepend a repo name with an '&lt;orgname&gt;/' prefix instead. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--access-protocol</b> {https|ssh|https-ssh}</dt> 
<dd>access protocol/URL to configure for the sibling. With 'https-ssh' SSH will be used for write access, whereas HTTPS is used for read access. Constraints: value must be one of ('https', 'ssh', 'https-ssh') [Default: 'https']</dd> 
<dt><b>--publish-depends</b> SIBLINGNAME</dt> 
<dd>add a dependency such that the given existing sibling is always published prior to the new sibling. This equals setting a configuration item 'remote.SIBLINGNAME.datalad-publish-depends'. This option can be given more than once to configure multiple dependencies. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--private</b></dt> 
<dd>if set, create a private repository.</dd> 
<dt><b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>Brief description, displayed on the project's page. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Deprecated. Use the renamed ``--dry-run`` parameter.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>if set, no repository will be created, only tests for sibling name collisions will be performed, and would-be repository names are reported for all relevant datasets.</dd> 
<dt><b>--api</b> URL</dt> 
<dd>URL of the GitHub instance API. Constraints: value must be a string or value must be NONE [Default: 'https://api.github.com']</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>

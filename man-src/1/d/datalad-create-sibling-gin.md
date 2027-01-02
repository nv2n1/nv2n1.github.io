---
title: "datalad-create-sibling-gin(1)"
name: "datalad-create-sibling-gin"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create-sibling-gin/"
description: "datalad create-sibling-gin – create a dataset sibling on a GIN site (with content hosting)"
---

<p><b>datalad create-sibling-gin</b> - create a dataset sibling on a GIN site (with content hosting)</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create-sibling-gin [-h] [--dataset DATASET] [-r] [-R LEVELS] [-s NAME] [--existing {skip|error|reconfigure|replace}] [--api URL] [--credential NAME] [--access-protocol {https|ssh|https-ssh}] [--publish-depends SIBLINGNAME] [--private] [--description DESCRIPTION] [--dry-run] [--version] [&lt;org-name&gt;/]&lt;repo-(base)name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>GIN (G-Node infrastructure) is a free data management system. It is a GitHub-like, web-based repository store and provides fine-grained access control to shared data. GIN is built on Git and git-annex, and can natively host DataLad datasets, including their data content!</p>
<p>This command uses the main GIN instance at https://gin.g-node.org as the default target, but other deployments can be used via the 'api' parameter.</p>
<p>An SSH key, properly registered at the GIN instance, is required for data upload via DataLad. Data download from public projects is also possible via anonymous HTTP.</p>
<p>In order to be able to use this command, a personal access token has to be generated on the platform (Account-&gt;Your Settings-&gt;Applications-&gt;Generate New Token).</p>
<p>This command can be configured with &quot;datalad.create-sibling-ghlike.extra-remote-settings.NETLOC.KEY=VALUE&quot; in order to add any local KEY = VALUE configuration to the created sibling in the local `.git/config` file. NETLOC is the domain of the Gin instance to apply the configuration for. This leads to a behavior that is equivalent to calling datalad's ``siblings('configure', ...)``||``siblings configure`` command with the respective KEY-VALUE pair after creating the sibling. The configuration, like any other, could be set at user- or system level, so users do not need to add this configuration to every sibling created with the service at NETLOC themselves.</p>
<p>New in version 0.16</p> <h3>Examples</h3>
<p>Create a repo 'myrepo' on GIN and register it as sibling 'mygin'::</p>
<p> <br/> % datalad create-sibling-gin myrepo -s mygin</p>
<p>Create private repos with name(-prefix) 'myrepo' on GIN for a dataset and all its present subdatasets::</p>
<p> <br/> % datalad create-sibling-gin myrepo -r --private</p>
<p>Create a sibling repo on GIN, and register it as a common data source in the dataset that is available regardless of whether the dataset was directly cloned from GIN::</p>
<p> <br/> % datalad create-sibling-gin myrepo -s gin <br/> # first push creates git-annex branch remotely and obtains annex UUID <br/> % datalad push --to gin <br/> % datalad siblings configure -s gin --as-common-datasrc gin-storage <br/> # announce availability (redo for other siblings) <br/> % datalad push --to gin</p> <h2>OPTIONS</h2>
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
<dd>name of the sibling in the local dataset installation (remote name). Constraints: value must be a string or value must be NONE [Default: 'gin']</dd> 
<dt><b>--existing</b> {skip|error|reconfigure|replace}</dt> 
<dd>behavior when already existing or configured siblings are discovered: skip the dataset ('skip'), update the configuration ('reconfigure'), or fail ('error'). DEPRECATED DANGER ZONE: With 'replace', an existing repository will be irreversibly removed, re-initialized, and the sibling (re-)configured (thus implies 'reconfigure'). REPLACE could lead to data loss! In interactive sessions a confirmation prompt is shown, an exception is raised in non-interactive sessions. The 'replace' mode will be removed in a future release. Constraints: value must be one of ('skip', 'error', 'reconfigure', 'replace') [Default: 'error']</dd> 
<dt><b>--api</b> URL</dt> 
<dd>URL of the GIN instance without an 'api/&lt;version&gt;' suffix. Constraints: value must be a string or value must be NONE [Default: 'https://gin.g-node.org']</dd> 
<dt><b>--credential</b> NAME</dt> 
<dd>name of the credential providing a personal access token to be used for authorization. The token can be supplied via configuration setting 'datalad.credential.&lt;name&gt;.token', or environment variable DATALAD_CREDENTIAL_&lt;NAME&gt;_TOKEN, or will be queried from the active credential store using the provided name. If none is provided, the host-part of the API URL is used as a name (e.g. 'https://api.github.com' -&gt; 'api.github.com'). Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--access-protocol</b> {https|ssh|https-ssh}</dt> 
<dd>access protocol/URL to configure for the sibling. With 'https-ssh' SSH will be used for write access, whereas HTTPS is used for read access. Constraints: value must be one of ('https', 'ssh', 'https-ssh') [Default: 'https-ssh']</dd> 
<dt><b>--publish-depends</b> SIBLINGNAME</dt> 
<dd>add a dependency such that the given existing sibling is always published prior to the new sibling. This equals setting a configuration item 'remote.SIBLINGNAME.datalad-publish-depends'. This option can be given more than once to configure multiple dependencies. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--private</b></dt> 
<dd>if set, create a private repository.</dd> 
<dt><b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>Brief description, displayed on the project's page. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--dry-run</b></dt> 
<dd>if set, no repository will be created, only tests for sibling name collisions will be performed, and would-be repository names are reported for all relevant datasets.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>

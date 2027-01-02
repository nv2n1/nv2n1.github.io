---
title: "datalad-create-sibling-gitlab(1)"
name: "datalad-create-sibling-gitlab"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-create-sibling-gitlab/"
description: "datalad create-sibling-gitlab – create dataset sibling at a GitLab site"
---

<p><b>datalad create-sibling-gitlab</b> - create dataset sibling at a GitLab site</p> <h2>SYNOPSIS</h2>
<pre><code>datalad create-sibling-gitlab [-h] [--site SITENAME] [--project NAME/LOCATION] [--layout {collection|flat}] [--dataset DATASET] [-r] [-R LEVELS] [-s NAME] [--existing {skip|error|reconfigure}] [--access {http|ssh|ssh+http}] [--publish-depends SIBLINGNAME] [--description DESCRIPTION] [--dryrun] [--dry-run] [--version] [PATH ...]</code></pre><h2>DESCRIPTION</h2>
<p>An existing GitLab project, or a project created via the GitLab web interface can be configured as a sibling with the siblings command. Alternatively, this command can create a GitLab project at any location/path a given user has appropriate permissions for. This is particularly helpful for recursive sibling creation for subdatasets. API access and authentication are implemented via python-gitlab, and all its features are supported. A particular GitLab site must be configured in a named section of a python-gitlab.cfg file (see https://python-gitlab.readthedocs.io/en/stable/cli-usage.html#configuration-file-format for details), such as::</p>
<p>[mygit] url = https://git.example.com api_version = 4 private_token = abcdefghijklmnopqrst</p>
<p>Subsequently, this site is identified by its name ('mygit' in the example above).</p>
<p>(Recursive) sibling creation for all, or a selected subset of subdatasets is supported with two different project layouts (see --layout):</p>
<p>&quot;flat&quot; All datasets are placed as GitLab projects in the same group. The project name of the top-level dataset follows the configured datalad.gitlab-SITENAME-project configuration. The project names of contained subdatasets extend the configured name with the subdatasets' s relative path within the root dataset, with all path separator characters replaced by '-'. This path separator is configurable (see Configuration). &quot;collection&quot; A new group is created for the dataset hierarchy, following the datalad.gitlab-SITENAME-project configuration. The root dataset is placed in a &quot;project&quot; project inside this group, and all nested subdatasets are represented inside the group using a &quot;flat&quot; layout. The root datasets project name is configurable (see Configuration).</p>
<p>GitLab cannot host dataset content. However, in combination with other data sources (and siblings), publishing a dataset to GitLab can facilitate distribution and exchange, while still allowing any dataset consumer to obtain actual data content from alternative sources.</p> <h3>Configuration</h3>
<p>Many configuration switches and options for GitLab sibling creation can be provided as arguments to the command. However, it is also possible to specify a particular setup in a dataset's configuration. This is particularly important when managing large collections of datasets. Configuration options are:</p>
<p>&quot;datalad.gitlab-default-site&quot; <br/> Name of the default GitLab site (see --site) &quot;datalad.gitlab-SITENAME-siblingname&quot; <br/> Name of the sibling configured for the local dataset that points <br/> to the GitLab instance SITENAME (see --name) &quot;datalad.gitlab-SITENAME-layout&quot; <br/> Project layout used at the GitLab instance SITENAME (see --layout) &quot;datalad.gitlab-SITENAME-access&quot; <br/> Access method used for the GitLab instance SITENAME (see --access) &quot;datalad.gitlab-SITENAME-project&quot; <br/> Project &quot;location/path&quot; used for a datasets at GitLab instance <br/> SITENAME (see --project). Configuring this is useful for deriving <br/> project paths for subdatasets, relative to superdataset. <br/> The root-level group (&quot;location&quot;) needs to be created beforehand via <br/> GitLab's web interface. &quot;datalad.gitlab-default-projectname&quot; <br/> The collection layout publishes (sub)datasets as projects <br/> with a custom name. The default name &quot;project&quot; can be overridden with <br/> this configuration. &quot;datalad.gitlab-default-pathseparator&quot; <br/> The flat and collection layout represent subdatasets with project names <br/> that correspond to their path within the superdataset, with the regular path separator replaced <br/> with a &quot;-&quot;: superdataset-subdataset. This configuration can be used to override <br/> this default separator.</p>
<p>This command can be configured with &quot;datalad.create-sibling-ghlike.extra-remote-settings.NETLOC.KEY=VALUE&quot; in order to add any local KEY = VALUE configuration to the created sibling in the local `.git/config` file. NETLOC is the domain of the Gitlab instance to apply the configuration for. This leads to a behavior that is equivalent to calling datalad's ``siblings('configure', ...)``||``siblings configure`` command with the respective KEY-VALUE pair after creating the sibling. The configuration, like any other, could be set at user- or system level, so users do not need to add this configuration to every sibling created with the service at NETLOC themselves.</p> <h2>OPTIONS</h2>
<dl> 
<dt>PATH</dt> 
<dd>selectively create siblings for any datasets underneath a given path. By default only the root dataset is considered.  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--site</b> SITENAME</dt> 
<dd>name of the GitLab site to create a sibling at. Must match an existing python-gitlab configuration section with location and authentication settings (see https://python-gitlab.readthedocs.io/en/stable/cli-usage.html#configuration). By default the dataset configuration is consulted. Constraints: value must be NONE or value must be a string</dd> 
<dt><b>--project</b> NAME/LOCATION</dt> 
<dd>project name/location at the GitLab site. If a subdataset of the reference dataset is processed, its project path is automatically determined by the LAYOUT configuration, by default. Users need to create the root-level GitLab group (NAME) via the webinterface before running the command. Constraints: value must be NONE or value must be a string</dd> 
<dt><b>--layout</b> {collection|flat}</dt> 
<dd>layout of projects at the GitLab site, if a collection, or a hierarchy of datasets and subdatasets is to be created. By default the dataset configuration is consulted. Constraints: value must be one of ('collection', 'flat')</dd> 
<dt><b>--dataset</b> <i>DATASET</i>, <b>-d</b> <i>DATASET</i></dt> 
<dd>reference or root dataset. If no path constraints are given, a sibling for this dataset will be created. In this and all other cases, the reference dataset is also consulted for the GitLab configuration, and desired project layout. If no dataset is given, an attempt is made to identify the dataset based on the current working directory. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>-s</b> NAME, <b>--name</b> NAME</dt> 
<dd>name to represent the GitLab sibling remote in the local dataset installation. If not specified a name is looked up in the dataset configuration, or defaults to the SITE name. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--existing</b> {skip|error|reconfigure}</dt> 
<dd>desired behavior when already existing or configured siblings are discovered. 'skip': ignore; 'error': fail, if access URLs differ; 'reconfigure': use the existing repository and reconfigure the local dataset to use it as a sibling. Constraints: value must be one of ('skip', 'error', 'reconfigure') [Default: 'error']</dd> 
<dt><b>--access</b> {http|ssh|ssh+http}</dt> 
<dd>access method used for data transfer to and from the sibling. 'ssh': read and write access used the SSH protocol; 'http': read and write access use HTTP requests; 'ssh+http': read access is done via HTTP and write access performed with SSH. Dataset configuration is consulted for a default, 'http' is used otherwise. Constraints: value must be one of ('http', 'ssh', 'ssh+http')</dd> 
<dt><b>--publish-depends</b> SIBLINGNAME</dt> 
<dd>add a dependency such that the given existing sibling is always published prior to the new sibling. This equals setting a configuration item 'remote.SIBLINGNAME.datalad-publish-depends'. This option can be given more than once to configure multiple dependencies. Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--description</b> <i>DESCRIPTION</i></dt> 
<dd>brief description for the GitLab project (displayed on the site). Constraints: value must be a string or value must be NONE</dd> 
<dt><b>--dryrun</b></dt> 
<dd>Deprecated. Use the renamed ``--dry-run`` parameter.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>if set, no repository will be created, only tests for name collisions will be performed, and would-be repository names are reported for all relevant datasets.</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>

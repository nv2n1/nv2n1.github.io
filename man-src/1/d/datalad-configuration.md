---
title: "datalad-configuration(1)"
name: "datalad-configuration"
section: "1"
letter: "d"
url: "/docs/linux/man/1-datalad-configuration/"
description: "datalad configuration – get and set dataset, dataset-clone-local, or global configuration"
---

<p><b>datalad configuration</b> - get and set dataset, dataset-clone-local, or global configuration</p> <h2>SYNOPSIS</h2>
<pre><code>datalad configuration [-h] [--scope {global|local|branch}] [-d DATASET] [-r] [-R LEVELS] [--version] [{dump|get|set|unset}] [name[=value] ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command works similar to git-config, but some features are not supported (e.g., modifying system configuration), while other features are not available in git-config (e.g., multi-configuration queries).</p>
<p>Query and modification of three distinct configuration scopes is supported:</p>
<p>- 'branch': the persistent configuration in .datalad/config of a dataset</p>
<dl> 
<dt><i>branch</i></dt> 
<dd>- 'local': a dataset clone's Git repository configuration in .git/config - 'global': non-dataset-specific configuration (usually in $USER/.gitconfig)</dd>
</dl>
<p>Modifications of the persistent 'branch' configuration will not be saved by this command, but have to be committed with a subsequent SAVE call.</p>
<p>Rules of precedence regarding different configuration scopes are the same as in Git, with two exceptions: 1) environment variables can be used to override any datalad configuration, and have precedence over any other configuration scope (see below). 2) the 'branch' scope is considered in addition to the standard git configuration scopes. Its content has lower precedence than Git configuration scopes, but it is committed to a branch, hence can be used to ship (default and branch-specific) configuration with a dataset.</p>
<p>Besides storing configuration settings statically via this command or ``git config``, DataLad also reads any DATALAD_* environment on process startup or import, and maps it to a configuration item. Their values take precedence over any other specification. In variable names ``_`` encodes a ``.`` in the configuration name, and ``__`` encodes a ``-``, such that ``DATALAD_SOME__VAR`` is mapped to ``datalad.some-var``. Additionally, a DATALAD_CONFIG_OVERRIDES_JSON environment variable is queried, which may contain configuration key-value mappings as a JSON-formatted string of a JSON-object::</p>
<p>DATALAD_CONFIG_OVERRIDES_JSON='{&quot;datalad.credential.example_com.user&quot;: &quot;jane&quot;, ...}'</p>
<p>This is useful when characters are part of the configuration key that cannot be encoded into an environment variable name. If both individual configuration variables *and* JSON-overrides are used, the former take precedent over the latter, overriding the respective *individual* settings from configurations declared in the JSON-overrides.</p>
<p>This command supports recursive operation for querying and modifying configuration across a hierarchy of datasets.</p> <h3>Examples</h3>
<p>Dump the effective configuration, including an annotation for common items::</p>
<p> <br/> % datalad configuration</p>
<p>Query two configuration items::</p>
<p> <br/> % datalad configuration get user.name user.email</p>
<p>Recursively set configuration in all (sub)dataset repositories::</p>
<p> <br/> % datalad configuration -r set my.config=value</p>
<p>Modify the persistent branch configuration (changes are not committed)::</p>
<p> <br/> % datalad configuration --scope branch set my.config=value</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>{dump|get|set|unset}</dt> 
<dd>which action to perform. Constraints: value must be one of ('dump', 'get', 'set', 'unset') [Default: 'dump']</dd> 
<dt>name[=value]</dt> 
<dd>configuration name (for actions 'get' and 'unset'), or name/value pair (for action 'set').  </dd> 
<dt><b>-h</b>, <b>--help</b>, <b>--help-np</b></dt> 
<dd>show this help message. --help-np forcefully disables the use of a pager for displaying the help message</dd> 
<dt><b>--scope</b> {global|local|branch}</dt> 
<dd>scope for getting or setting configuration. If no scope is declared for a query, all configuration sources (including overrides via environment variables) are considered according to the normal rules of precedence. For action 'get' only 'branch' and 'local' (which include 'global' here) are supported. For action 'dump', a scope selection is ignored and all available scopes are considered. Constraints: value must be one of ('global', 'local', 'branch')</dd> 
<dt><b>-d</b> <i>DATASET</i>, <b>--dataset</b> <i>DATASET</i></dt> 
<dd>specify the dataset to query or to configure. Constraints: Value must be a Dataset or a valid identifier of a Dataset (e.g. a path) or value must be NONE</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>if set, recurse into potential subdatasets.</dd> 
<dt><b>-R</b> LEVELS, <b>--recursion-limit</b> LEVELS</dt> 
<dd>limit recursion into subdatasets to the given number of levels. Constraints: value must be convertible to type 'int' or value must be NONE</dd> 
<dt><b>--version</b></dt> 
<dd>show the module and its version which provides the command</dd>
</dl> <h2>AUTHORS</h2><p> datalad is developed by The DataLad Team and Contributors &lt;team@datalad.org&gt;.</p>

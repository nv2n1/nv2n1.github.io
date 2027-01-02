---
title: "gcli(5)"
name: "gcli"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gcli/"
description: "gcli – gcli configuration file formats"
---

<p><code>gcli</code> – gcli configuration file formats</p> <h2>DESCRIPTION</h2>
<p><code>gcli</code> has two different configuration files. A user configuration file that contains default values for <code>gcli</code> and a repository-local configuration that contains sensible default values for a given repository. The latter is meant to be checked into the repository and provide these default values to other users as well.</p> <h3>User Configuration File</h3>
<p>The user configuration file is located in ${XDG_CONFIG_HOME}/gcli/config. On most systems this equal to ${HOME}/.config/gcli/config.</p>
<p>The user configuration file contains definitions for accounts as well as sensible default values for things like an editor.</p>
<p>The file is structured in sections, each section has a name and consists of a collection of key-value pairs. E.g.:</p> <pre>section-name {
	key1 = value 1
	key2 = value 2
}</pre> <p>There must be a section named “defaults” which may contain the following keys:</p>
<dl> 
<dt>editor</dt> 
<dd>Path to a default editor. This might be overridden by the environment variable <code>EDITOR</code>.</dd> 
<dt>pager</dt> 
<dd>Name of the default pager when interactively displaying large output. May be overridden by the environment variable <code>PAGER</code>. If none of the above are specified, <a href="/docs/linux/man/1-less/">less</a>(1) is used as a sane default pager.</dd> 
<dt>github-default-account</dt> 
<dd>Section name of a default GitHub account to use whenever the account is unspecified on the command line or in the environment. See <code>GCLI_ACCOUNT in</code> gcli(1).</dd> 
<dt>gitlab-default-account</dt> 
<dd>Section name of a default GitLab account to use whenever the account is unspecified on the command line or in the environment. See <code>GCLI_ACCOUNT in</code> gcli(1).</dd> 
<dt>gitea-default-account</dt> 
<dd>Section name of a default Gitea account to use whenever the account is unspecified on the command line or in the environment. See <code>GCLI_ACCOUNT in</code> gcli(1).</dd> 
<dt>disable-spinner</dt> 
<dd>Disable the progress spinner in the ui. <code>gcli</code> uses this when making requests. This can also be set, and overridden with the <code>GCLI_NOSPINNER</code> environment variable.</dd> 
<dt>render-markdown</dt> 
<dd>If gcli is compiled with liblowdown support for rendering, setting this value to “no” will disable markdown rendering and instead output the plain text.</dd> 
<dt>url-open-program</dt> 
<dd>Name of a program in the <code>PATH</code> to open URLs with. Defaults to <code>xdg-open</code> which uses your default web browser. Note that the program name may not contain any arguments. If you need to pass any arguments to the program you must write a wrapper script.</dd> 
<dt>restrict-pipelines-to-branch</dt> 
<dd>This setting makes the gcli-pipelines(1) subcommand behave slightly differently when listing branches. Setting this to ‘yes’ causes <code>gcli</code> to determine the currently checked out branch and queries only pipelines for this branch. See also gcli-pipelines(1).</dd> 
<dt>monitor-delay</dt> 
<dd>Specifies an integer refresh interval for the <code>monitor</code> action for the gcli-pipelines(1) subcommand in seconds.</dd>
</dl>
<p>All other sections define accounts for forges. Each of these account definitions have the account name as their section name and may have one or more of the following keys defined:</p>
<dl> 
<dt>forge-type</dt> 
<dd>The type of the forge. May be one of: <ul> <li>github</li> <li>gitlab</li> <li>gitea</li> <li>bugzilla</li> </ul> </dd> 
<dt>api-base</dt> 
<dd>(optional) Used to override the API base URL of the forge. This is useful for self-hosted instances. Depending on the “forge-type” the default values are: <table> <tr> <td><i>forge-type</i></td> <td><i>default value</i></td> </tr> <tr> <td>github</td> <td><a href="https://api.github.com">https://api.github.com</a></td> </tr> <tr> <td>gitlab</td> <td><a href="https://gitlab.com/api/v4">https://gitlab.com/api/v4</a></td> </tr> <tr> <td>gitea</td> <td><a href="https://codeberg.org/api/v1">https://codeberg.org/api/v1</a></td> </tr> <tr> <td>bugzilla</td> <td><a href="https://bugs.freebsd.org/bugzilla">https://bugs.freebsd.org/bugzilla</a></td> </tr> </table> </dd> 
<dt>account</dt> 
<dd>(optional) The username used to authenticate at the API.</dd> 
<dt>token</dt> 
<dd>(optional) A generated application token to use with this account. The gcli tutorial at <a href="https://herrhotzenplotz.de/gcli/tutorial">https://herrhotzenplotz.de/gcli/tutorial</a> has some documentation on how to generate thes tokens.</dd>
</dl> <h3>Repository Local Configuration File</h3>
<p>For repository-local configuration you can use a special configuration file. It contains definitions for gcli that are specific to the repository.</p>
<p>The Repository-local configuration file is located in the root directory of the repository and should be named .gcli.</p>
<p>It contains a list of key-value pairs. Allowed keys are:</p>
<dl> 
<dt>pr.base</dt> 
<dd>Name of a branch that the changes should be merged into by default. Usually this is one of <i>master</i>, <i>main</i> or <i>trunk</i>.</dd> 
<dt>pr.upstream</dt> 
<dd>Name of the upstream repository to submit the pull request to by default. This is a pair of the format “owner/repository”.</dd> 
<dt>pr.inhibit-delete-source-branch</dt> 
<dd>If defined and set to “yes” this will prevent the pull request source branch to get deleted when merging a pull request by default.</dd> 
<dt>forge-type</dt> 
<dd>When hosting on multiple forges this can be set to a type that will be used as a default when other overrides are unspecified. For possible values see the equivalent definition in User Configuration File.</dd>
</dl> <h2>EXAMPLES</h2> <h3>User Configuration File</h3>
<p>An example for the user configuration file consisting of both a GitHub and a GitLab account:</p> <pre>defaults {
	editor=/path/to/ganoooo/emacs
	pager=less
	github-default-account=herrhotzenplotz-gh
	gitlab-default-account=herrhotzenplotz-gitlab
}

herrhotzenplotz-gh {
	account=herrhotzenplotz
	token=foobar
	api-base=https://api.github.com
	forge-type=github
}

herrhotzenplotz-gl {
	account=herrhotzenplotz
	token=&lt;valid gitlab api token&gt;
	api-base=https://gitlab.com/api/v4
	forge-type=gitlab
}</pre> <p>Notice that this allows you to run gcli and force it to use a specific GitLab account. E.g.:</p> <pre>$ gcli -a herrhotzenplotz-gl issues -a</pre> <h3>Repository-Local Configuration file</h3>
<p>The .gcli file for the gcli project itself looks like this:</p> <pre>pr.upstream=herrhotzenplotz/gcli
pr.base=trunk
pr.inhibit-delete-source-branch=yes</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1), <a href="/docs/linux/man/1-less/">less</a>(1), <a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>

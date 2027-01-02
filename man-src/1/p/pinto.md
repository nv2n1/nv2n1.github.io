---
title: "pinto(1)"
name: "pinto"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinto/"
description: "pinto – Curate a custom repository of Perl modules"
---

<p>pinto – Curate a custom repository of Perl modules</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>  pinto --root=REPOSITORY_ROOT [global options] COMMAND [command options] [args]</code></pre><h2>DESCRIPTION</h2>
<p>pinto is a tool for creating and managing a custom CPAN-like repository of Perl modules. The purpose of such a repository is to provide a stable, curated stack of dependencies from which you can reliably build, test, and deploy your application using the standard Perl tool chain. pinto provides various commands for gathering and managing distribution dependencies within the repository, so that you can control precisely which dependencies go into your application.</p> <h2>COMMANDS</h2>
<p>pinto supports several commands that perform various operations on your repository, or report information about your repository. To get a listing of all the available commands:</p>

<pre>  $&gt; pinto commands
</pre>
<p>Each command has its own options and arguments. To get a brief summary:</p>

<pre>  $&gt; pinto help COMMAND
</pre>
<p>To see the complete manual for a command:</p>

<pre>  $&gt; pinto manual COMMAND
</pre> <h2>GLOBAL OPTIONS</h2>
<p>The following options are available for all commands.</p>
<dl> 
<dt>--root DIRECTORY | URI</dt> 
 
<dt>-r DIRECTORY | URI</dt> 
<dd>Specifies the root of your repository. This is mandatory for (almost) all commands unless you set it via the &quot;PINTO_REPOSITORY_ROOT&quot; environment variable. The root can be the path to a local directory or an equivalent &quot;file://&quot; URI. <p>The root can also be the URI where a pintod server is listening. Depending on your server configuration, you may need to specify the port number in the URI, which is usually 3111.</p> </dd> 
<dt>--color</dt> 
 
<dt>--colour</dt> 
 
<dt>--no-color</dt> 
 
<dt>--no-colour</dt> 
<dd>Enable or disable colorized command output. By default, color is enabled unless the output is being sent to a pipe or file. Set the &quot;PINTO_NO_COLOR&quot; environment variable to disable color by default.</dd> 
<dt>--password PASS</dt> 
 
<dt>-p PASS</dt> 
<dd>The password to use for server authentication. This is only relevant if using a remote repository. If the PASS is &quot;-&quot; then you will be prompted for a password.</dd> 
<dt>--quiet</dt> 
 
<dt>-q</dt> 
<dd>Report only fatal errors. This option silently overrides the &quot;--verbose&quot; options. Also suppresses the progress meter. <p>Note: The progress meter is always suppressed when using a remote repository. This will hopefully be fixed a future release.</p> </dd> 
<dt>--username NAME</dt> 
 
<dt>-u NAME</dt> 
<dd>The username to user for server authentication. This is only relevant if using a remote repository. Defaults to your current login.</dd> 
<dt>--verbose</dt> 
 
<dt>-v</dt> 
<dd>Display more diagnostic messages. This switch can be repeated multiple times for greater effect. Diagnostic messages are always sent to STDERR.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Each repository has a configuration file that lives inside the repository at <i>.pinto/config/pinto.ini</i>. This file is generated for you with default values when you create the repository. You can influence the initial value for some of the properties when you run the init command. Thereafter, you can change these properties by editing the configuraiton file directly.</p>
<p>The following configuration parameters are supported:</p>
<dl> 
<dt>sources = URL1 [URL2 URL3 ...]</dt> 
<dd>This is a space-delimited list of the URLs for the upstream repositories that this repository will pull archives from. These can point to CPAN mirrors, minicpan mirrors, or stacks within other Pinto repositories. Pinto will search the source repositories in the order they are listed here. The default value is &quot;http://cpan.perl.org http://backpan.perl.org&quot;.</dd> 
<dt>target_perl_version = X.X.X</dt> 
<dd>Sets the default &quot;target_perl_version&quot; property for all new stacks. Otherwise, all new stacks will target the version of perl that you first used to create the repository. You can always configure the target perl for each stack independently by using the props command.</dd> 
<dt>intermingle = 1 | 0</dt> 
<dd>If true, stacks will be allowed to &quot;intermingle&quot; distributions that have partially overlapping packages. This makes pinto behave like PAUSE which allows a package to remain in the index until it is replaced by a distribution containing the same package. Thus, it becomes possible to have an index that contains just &quot;some&quot; of the packages in a particular distribution. This typically occurrs when a package in a prior release is absent from a subsequent release. The default is false.</dd>
</dl>
<p><b>BEWARE:</b> The above configuration properties are global -- they affect every stack in the repository. They also have a major affect on how the repository behaves. For these reasons, it is generally unwise to change these parameters once you have established the repository and filled it with content. If you do change them, be sure and notify your team about it. Each stack also has some stack-specific configuration properties. Those can be shown or set using the props command.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables influence the behavior of pinto. If you have installed pinto as a stand-alone application as described in Pinto::Manual::Installing, then the best place to set these variables is in your <i>~/.pintorc</i> file.</p>
<dl> 
<dt>&quot;PINTO_REPOSITORY_ROOT&quot;</dt> 
<dd>Sets the default path or URL of the pinto repository, if the &quot;--root&quot; is not specified. The &quot;--root&quot; is required for almost all commands. So if you usually only work with one repository, then setting this can save you quite a bit of typing.</dd> 
<dt>&quot;PINTO_EDITOR&quot;</dt> 
<dd>Sets the path to editor application that will be used to compose log messages. If not set, defaults to &quot;VISUAL&quot; or &quot;EDITOR&quot;. If none of those are set, either &quot;nano&quot;, &quot;pico&quot;, or &quot;vi&quot; will be used (in that order).</dd> 
<dt>&quot;PINTO_NO_COLOR&quot;</dt> 
 
<dt>&quot;PINTO_NO_COLOUR&quot;</dt> 
<dd>If set to a true value, suppresses color in all command output.</dd> 
<dt>&quot;PINTO_PALETTE&quot;</dt> 
<dd>A comma-separated list of exactly three color names. Any name supported by Term::ANSIColor is allowed. These will be the colors that pinto uses to colorize various output. For example:  <pre>  PINTO_PALETTE='red, light blue, green on_white'
    </pre> <p>Listing too many or too few colors will cause an exception, as will using an invalid color name. For backward compatibility the variables &quot;PINTO_COLORS&quot; and &quot;PINTO_COLOURS&quot; can also be used (but they are deprecated).</p> </dd> 
<dt>&quot;PINTO_USERNAME&quot;</dt> 
<dd>Sets the default username when &quot;--username&quot; is not specified. This is only used for authentication with a pintod server. Defaults to your current shell username.</dd> 
<dt>&quot;PINTO_AUTHOR_ID&quot;</dt> 
<dd>Sets the default author identity when the &quot;--author&quot; option is not specified (currently, only used by the add command). Defaults to your current shell username. By PAUSE convention, all author id's are forced to uppercase.</dd> 
<dt>&quot;PINTO_PAGER&quot;</dt> 
<dd>Sets the path to the pager application that will be used to paginate output from each command. Defaults to &quot;PAGER&quot;. If none of these are set, then no pager is used.</dd> 
<dt>&quot;PINTO_PAGER_OPTIONS&quot;</dt> 
<dd>Sets the options that will be passed to the pager (if there is one). For example, you could use the &quot;-R&quot; option to instruct &quot;less&quot; to pass through the colors that pinto usually displays:  <pre>  export PINTO_PAGER_OPTIONS=-R
    </pre> <p>Most pagers have their own environment variables to control their default behavior. &quot;PINTO_PAGER_OPTIONS&quot; gives you a way to set defaults that are specific to when you are using it with pinto.</p> </dd> 
<dt>&quot;PINTO_DIFF_STYLE&quot;</dt> 
<dd>Sets the default style for diff reports. Valid styles are &quot;detailed&quot; and &quot;concise&quot;. The default is &quot;concise&quot;. For commands that produce diff reports, this can be overriden with the &quot;--diff-style&quot; option. This variable only has effect when using a local repository.</dd> 
<dt>&quot;PINTO_DEBUG&quot;</dt> 
<dd>If set to 1, pinto will emit more diagnostic messages to STDERR. If set to 2, pinto will emit even more diagnostic messages. This variable only has effect when using a local repository.</dd> 
<dt>&quot;PINTO_LOCKFILE_TIMEOUT&quot;</dt> 
<dd>Sets the timeout (in seconds) for obtaining a lock on the repository. The default is 50. This variable only has effect when using a local repository.</dd> 
<dt>&quot;PINTO_STALE_LOCKFILE_TIMEOUT&quot;</dt> 
<dd>Sets the timeout (in seconds) to consider a lock on the repository stale and expire it. The default is 0 (don't expire). This variable only has effect when using a local repository.</dd> 
<dt>&quot;PINTO_SHELL&quot;</dt> 
<dd>Sets the path to the command pinto will use for interactive shells (like with the look command). If this is not set, pinto defaults to either &quot;SHELL&quot; or &quot;COMSPEC&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pintod to allow remote access to your Pinto repository.</p>
<p>Pinto::Manual for general information on using Pinto.</p>
<p>Stratopan &lt;http://stratopan.com&gt; for hosting your Pinto repository in the cloud.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

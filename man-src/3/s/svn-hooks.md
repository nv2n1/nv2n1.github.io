---
title: "SVN::Hooks(3)"
name: "svn-hooks"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks/"
description: "SVN::Hooks – Framework for implementing Subversion hooks"
---

<p>SVN::Hooks – Framework for implementing Subversion hooks</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>A single script can implement several hooks:</p><pre><code>        #!/usr/bin/perl
        use SVN::Hooks;
        START_COMMIT {
            my ($repo_path, $username, $capabilities, $txn_name) = @_;
            # ...
        };
        PRE_COMMIT {
            my ($svnlook) = @_;
            # ...
        };
        run_hook($0, @ARGV);</code></pre><p>Or you can use already implemented hooks via plugins:</p><pre><code>        #!/usr/bin/perl
        use SVN::Hooks;
        use SVN::Hooks::DenyFilenames;
        use SVN::Hooks::DenyChanges;
        use SVN::Hooks::CheckProperty;
        ...
        run_hook($0, @ARGV);</code></pre><h2>INTRODUCTION</h2>
<p>In order to really understand what this is all about you need to understand Subversion &lt;http://subversion.apache.org/&gt; and its hooks. You can read everything about this in the svnbook, a.k.a. Version Control with Subversion, at &lt;http://svnbook.red-bean.com/nightly/en/index.html&gt;.</p>
<p>Subversion is a version control system, and as such it is used to keep historical revisions of files and directories. Each revision maintains information about all the changes introduced since the previous one: date, author, log message, files changed, files renamed, etc.</p>
<p>Subversion uses a client/server model. The server maintains the <b>repository</b>, which is the database containing all the historical information we talked about above. Users use a Subversion client tool to query and change the repository but also to maintain one or more <b>working areas</b>. A working area is a directory in the user machine containing a copy of a particular revision of the repository. The user can use the client tool to make all sorts of changes in his working area and to &quot;commit&quot; them all in an atomic operation that bumps the repository to a new revision.</p>
<p>A hook is a specifically named program that is called by the Subversion server during the execution of some operations. There are exactly nine hooks which must reside under the &quot;hooks&quot; directory in the repository. When you create a new repository, you get nine template files in this directory, all of them having the &quot;.tmpl&quot; suffix and helpful instructions inside explaining how to convert them into working hooks.</p>
<p>When Subversion is performing a commit operation on behalf of a client, for example, it calls the &quot;start-commit&quot; hook, then the &quot;pre-commit&quot; hook, and then the &quot;post-commit&quot; hook. The first two can gather all sorts of information about the specific commit transaction being performed and decide to reject it in case it doesn't comply to specified policies. The &quot;post-commit&quot; can be used to log or alert interested parties about the commit just done.</p>
<p>IMPORTANT NOTE from the svnbook: &quot;For security reasons, the Subversion repository executes hook programs with an empty environment---that is, no environment variables are set at all, not even $PATH (or %PATH%, under Windows). Because of this, many administrators are baffled when their hook program runs fine by hand, but doesn't work when run by Subversion. Be sure to explicitly set any necessary environment variables in your hook program and/or use absolute paths to programs.&quot;</p>
<p>Not even the current directory where the hooks run is specified by Subversion. However, the hooks executed by the SVN::Hooks framework run with their currect directory set to the repository's root directory in the server. This can be useful sometimes.</p>
<p>There are several useful hook scripts available elsewhere &lt;http://svn.apache.org/repos/asf/subversion/trunk/contrib/hook-scripts/&gt;, mainly for those three associated with the commit operation. However, when you try to combine the functionality of two or more of those scripts in a single hook you normally end up facing two problems.</p>
<dl> 
<dt><b>Complexity</b></dt> 
<dd>In order to integrate the funcionality of more than one script you have to write a driver script that's called by Subversion and calls all the other scripts in order, passing to them the arguments they need. Moreover, some of those scripts may have configuration files to read and you may have to maintain several of them.</dd> 
<dt><b>Inefficiency</b></dt> 
<dd>This arrangement is inefficient in two ways. First because each script runs as a separate process, which usually have a high startup cost because they are, well, scripts and not binaries. And second, because as each script is called in turn they have no memory of the scripts called before and have to gather the information about the transaction again and again, normally by calling the &quot;svnlook&quot; command, which spawns yet another process.</dd>
</dl>
<p>SVN::Hooks is a framework for implementing Subversion hooks that tries to solve these problems.</p>
<p>Instead of having separate scripts implementing different functionality you have a single script implementing all the funcionality you need either directly or using some of the existing plugins, which are implemented by Perl modules in the SVN::Hooks:: namespace. This single script can be used to implement all nine standard hooks, because each hook knows when to perform based on the context in which the script was called.</p> <h2>USAGE</h2>
<p>In the Subversion server, go to the &quot;hooks&quot; directory under the directory where the repository was created. You should see there the nine hook templates. Create a script there using the SVN::Hooks module.</p>

<pre>        $ cd /path/to/repo/hooks
        $ cat &gt;svn-hooks.pl &lt;&lt;END_OF_SCRIPT
        #!/usr/bin/perl
        use SVN::Hooks;
        run_hook($0, @ARGV);
        END_OF_SCRIPT
        $ chmod +x svn-hooks.pl
</pre>
<p>This script will serve for any hook. Create symbolic links pointing to it for each hook you are interested in. (You may create symbolic links for all nine hooks, but this will make Subversion call the script for all hooked operations, even for those that you may not be interested in. Nothing wrong will happen, but the server will be doing extra work for nothing.)</p>

<pre>        $ ln -s svn-hooks.pl start-commit
        $ ln -s svn-hooks.pl pre-commit
        $ ln -s svn-hooks.pl post-commit
        $ ln -s svn-hooks.pl pre-revprop-change
</pre>
<p>As is the script won't do anything. You have to implement some hooks or use some of the existing ones implemented as plugins. Either way, the script should end with a call to &quot;run_hooks&quot; passing to it the name with which it wass called ($0) and all the arguments it received (@ARGV).</p> <h3>Implementing Hooks</h3>
<p>Implement hooks using one of the nine hook <i>directives</i> below. Each one of them get a single block (anonymous function) as argument. The block will be called by &quot;run_hook&quot; with proper arguments, as indicated below. These arguments are the ones gotten from @ARGV, with the exception of the ones identified by &quot;SVN::Look&quot;. These are SVN::Look objects which can be used to grok detailed information about the repository and the current transaction. (Please, refer to the SVN::Look documentation to know how to use it.)</p>
<ul> <li>POST_COMMIT(SVN::Look)</li> <li>POST_LOCK(repos-path, username)</li> <li>POST_REVPROP_CHANGE(SVN::Look, username, property-name, action)</li> <li>POST_UNLOCK(repos-path, username)</li> <li>PRE_COMMIT(SVN::Look)</li> <li>PRE_LOCK(repos-path, path, username, comment, steal-lock-flag)</li> <li>PRE_REVPROP_CHANGE(SVN::Look, username, property-name, action)</li> <li>PRE_UNLOCK(repos-path, path, username, lock-token, break-unlock-flag)</li> <li>START_COMMIT(repos-path, username, capabilities, txn-name)</li>
</ul>
<p>This is an example of a script implementing two hooks:</p>

<pre>        #!/usr/bin/perl
        use SVN::Hooks;
        # ...
        START_COMMIT {
            my ($repos_path, $username, $capabilities, $txn_name) = @_;
            exists $committers{$username}
                or die &quot;User '$username' is not allowed to commit.\n&quot;;
            $capabilities =~ /mergeinfo/
                or die &quot;Your Subversion client does not support mergeinfo capability.\n&quot;;
        };
        PRE_COMMIT {
            my ($svnlook) = @_;
            foreach my $added ($svnlook-&gt;added()) {
                $added !~ /\.(exe|o|jar|zip)$/
                    or die &quot;Please, don't commit binary files such as '$added'.\n&quot;;
            }
        };
        run_hook($0, @ARGV);
</pre>
<p>Note that the hook directives resemble function definitions but they're not. They are function calls, and as such must end with a semi-colon.</p>
<p>Most of the &quot;start-commit&quot; and &quot;pre-*&quot; hooks are used to check some condition. If the condition holds, they must simply end without returning anything. Otherwise, they must &quot;die&quot; with a suitable error message.</p>
<p>Also note that each hook directive can be called more than once if you need to implement more than one specific hook. The hooks will run in the order they were defined.</p> <h3>Using Plugins</h3>
<p>There are several hooks already implemented as plugin modules under the namespace &quot;SVN::Hooks::&quot;, which you can use. The main ones are described succinctly below. Please, see their own documentation for more details.</p>
<dl> 
<dt>SVN::Hooks::AllowPropChange</dt> 
<dd>Allow only specified users make changes in revision properties.</dd> 
<dt>SVN::Hooks::CheckCapability</dt> 
<dd>Check if the Subversion client implements the required capabilities.</dd> 
<dt>SVN::Hooks::CheckJira</dt> 
<dd>Integrate Subversion with the JIRA &lt;http://www.atlassian.com/software/jira/&gt; ticketing system.</dd> 
<dt>SVN::Hooks::CheckLog</dt> 
<dd>Check if the log message in a commit conforms to a Regexp.</dd> 
<dt>SVN::Hooks::CheckMimeTypes</dt> 
<dd>Check if the files added to the repository have the &quot;svn:mime-type&quot; property set. Moreover, for text files, check if the properties &quot;svn:eol-style&quot; and &quot;svn:keywords&quot; are also set.</dd> 
<dt>SVN::Hooks::CheckProperty</dt> 
<dd>Check for specific properties for specific kinds of files.</dd> 
<dt>SVN::Hooks::CheckStructure</dt> 
<dd>Check if the files and directories being added to the repository conform to a specific structure.</dd> 
<dt>SVN::Hooks::DenyChanges</dt> 
<dd>Deny the addition, modification, or deletion of specific files and directories in the repository. Usually used to deny modifications in the &quot;tags&quot; directory.</dd> 
<dt>SVN::Hooks::DenyFilenames</dt> 
<dd>Deny the addition of files which file names doesn't comply with a Regexp. Usually used to disallow some characteres in the filenames.</dd> 
<dt>SVN::Hooks::Notify</dt> 
<dd>Sends notification emails after successful commits.</dd> 
<dt>SVN::Hooks::UpdateConfFile</dt> 
<dd>Allows you to maintain Subversion configuration files versioned in the same repository where they are used. Usually used to maintain the configuration file for the hooks and the repository access control file.</dd>
</dl>
<p>This is an example of a script using some plugins:</p>

<pre>        #!/usr/bin/perl
        use SVN::Hooks;
        use SVN::Hooks::CheckProperty;
        use SVN::Hooks::DenyChanges;
        use SVN::Hooks::DenyFilenames;
        # Accept only letters, digits, underlines, periods, and hifens
        DENY_FILENAMES(qr/[^-\/\.\w]/i);
        # Disallow modifications in the tags directory
        DENY_UPDATE(qr:^tags:);
        # OpenOffice.org documents need locks
        CHECK_PROPERTY(qr/\.(?:od[bcfgimpst]|ot[ghpst])$/i =&gt; 'svn:needs-lock');
        run_hook($0, @ARGV);
</pre>
<p>Those directives are implemented and exported by the hooks. Note that using hooks you don't need to be explicit about which one of the nine hooks will be triggered by the directives. This is on purpose, because some plugins can trigger more than one hook. The plugin documentation should tell you which hooks can be triggered so that you know which symbolic links you need to create in the <i>hooks</i> repository directory.</p> <h3>Configuration file</h3>
<p>Before calling the hooks, the function &quot;run_hook&quot; evaluates a file called <i>svn-hooks.conf</i> under the <i>conf</i> directory in the repository, if it exists. Hence, you can choose to put all the directives in this file and not in the script under the <i>hooks</i> directory.</p>
<p>The advantage of this is that you can then manage the configuration file with the &quot;SVN::Hooks::UpdateConfFile&quot; and have it versioned under the same repository that it controls.</p>
<p>One way to do this is to use this hook script:</p>

<pre>        #!/usr/bin/perl
        use SVN::Hooks;
        use SVN::Hooks::UpdateConfFile;
        use ...
        UPDATE_CONF_FILE(
            'conf/svn-hooks.conf' =&gt; 'svn-hooks.conf',
            validator             =&gt; [qw(/usr/bin/perl -c)],
            rotate                =&gt; 2,
        );
        run_hook($0, @ARGV);
</pre>
<p>Use this hook script and create a directory called <i>conf</i> at the root of the repository (besides the common <i>trunk</i>, <i>branches</i>, and <i>tags</i> directories). Add the <i>svn-hooks.conf</i> file under the <i>conf</i> directory. Then, whenever you commit a new version of the file, the pre-commit hook will validate it sintactically (&quot;/usr/bin/perl -c&quot;) and copy its new version to the <i>conf/svn-hooks.conf</i> file in the repository. (Read the SVN::Hooks::UpdateConfFile documentation to understand it in details.)</p>
<p>Being a Perl script, it's possible to get fancy with the configuration file, using variables, functions, and whatever. But for most purposes it consists just in a series of configuration directives.</p>
<p>Don't forget to end it with the &quot;1;&quot; statement, though, because it's evaluated with a &quot;do&quot; statement and needs to end with a true expression.</p>
<p>Please, see the plugins documentation to know about the directives.</p> <h2>PLUGIN DEVELOPER TUTORIAL</h2>
<p>Yet to do.</p> <h2>EXPORT</h2> <h3>run_hook</h3>
<p>This is responsible to invoke the right plugins depending on the context in which it was called.</p>
<p>Its first argument must be the name of the hook that was called. Usually you just pass $0 to it, since it knows to extract the basename of the parameter.</p>
<p>Its second argument must be the path to the directory where the repository was created.</p>
<p>The remaining arguments depend on the hook for which it's being called, like this:</p>
<ul> <li>start-commit repo-path user capabilities txn-name</li> <li>pre-commit repo-path txn</li> <li>post-commit repo-path rev</li> <li>pre-lock repo-path path user</li> <li>post-lock repo-path user</li> <li>pre-unlock repo-path path user</li> <li>post-unlock repo-path user</li> <li>pre-revprop-change repo-path rev user propname action</li> <li>post-revprop-change repo-path rev user propname action</li>
</ul>
<p>But as these are exactly the arguments Subversion passes when it calls the hooks, you usually call &quot;run_hook&quot; like this:</p>

<pre>        run_hook($0, @ARGV);
</pre> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/gnustavo/SVN-Hooks&gt;</p> <h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

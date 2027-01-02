---
title: "SVN::Hooks::UpdateConfFile(3)"
name: "svn-hooks-updateconffile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-updateconffile/"
description: "SVN::Hooks::UpdateConfFile – Maintain the repository configuration versioned."
---

<p>SVN::Hooks::UpdateConfFile – Maintain the repository configuration versioned.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin allows you to maintain the repository configuration files under version control.</p><p>The repository configuration is usually kept in the directory "conf" under the directory where the repository was created. In a brand new repository you see there the files "authz", "passwd", and "svnserve.conf". It's too bad that these important files are usually kept out of any version control system. This plugin tries to solve this problem allowing you to keep these files versioned under the same repository where they are used.</p><p>It's active in the "pre-commit" and the "post-commit" hooks.</p><p>It's configured by the following directive.</p><h3>UPDATE_CONF_FILE(FROM, TO, @ARGS)</h3><p>This directive makes that after a successful commit in which the file FROM, under version control, have been added or modified, its newest version is copied to TO.</p><p>FROM can be a string or a qr/Regexp/ specifying the file path relative to the repository's root (e.g. "trunk/src/version.c" or "qr:^conf/(\w+).conf$:").</p><p>TO must be a relative path indicating where the original file must be copied to below the "/repo/conf" directory in the server. It can be an explicit file name or a directory, in which case the basename of FROM is used as the name of the destination file. Non-existing directory components of TO are automatically created.</p><p>Note that if the path doesn't exist the hook assumes that it should be a file. To make sure it's understood as a directory you may end it with a forward slash (/).</p><p>If FROM is a qr/Regexp/, TO is evaluated as a string in order to allow for the interpolation of capture buffers from the regular expression. This is useful to map the copy operation to a different directory structure. For example, this configuration "qr:^conf/(\w+).conf$: =&gt; '$1.conf'" updates any .conf file in the repository conf directory.</p><p>The optional @ARGS must be a sequence of pairs like these:</p><dl> 
<dt>validator =&gt; ARRAY or CODE</dt> 
<dd>A validator is a function or a command (specified by an array of strings that will be passed to the shell) that will check the contents of FROM in the pre-commit hook to see if it's valid. If there is no validator, the contents are considered valid. <p>The function receives three arguments:</p> </dd>
</dl><dl> 
<dt>A string with the contents of FROM</dt> 
 
<dt>A string with the relative path to FROM in the repository</dt> 
 
<dt>An SVN::Look object representing the commit transaction</dt> 

</dl><p>The command is called with three arguments:</p><dl> 
<dt>The path to a temporary copy of FROM</dt> 
 
<dt>The relative path to FROM in the repository</dt> 
 
<dt>The path to the root of the repository in the server</dt> 

</dl><dl> 
<dt>generator =&gt; ARRAY or CODE</dt> 
<dd>A generator is a function or a command (specified by an array of strings that will be passed to the shell) that will transform the contents of FROM in the post-commit hook before copying it to TO. If there is no generator, the contents are copied as is. <p>The function receives the same three arguments as the validator's function above.</p> <p>The command is called with the same three arguments as the validator's command above.</p> </dd> 
<dt>actuator =&gt; ARRAY or CODE</dt> 
<dd>An actuator is a function or a command (specified by an array of strings that will be passed to the shell) that will be invoked after a successful commit of FROM in the post-commit hook. <p>The function receives the same three arguments as the validator's function above.</p> <p>The command is called with the same three arguments as the validator's command above.</p> </dd> 
<dt>rotate =&gt; NUMBER</dt> 
<dd>By default, after each successful commit the TO file is overwritten by the new contents of FROM. With this option, the last NUMBER versions of TO are kept on disk with numeric suffixes ranging from .0 to &quot;.NUMBER-1&quot;. This can be useful, for instance, in case you manage to commit a wrong authz file that denies any subsequent commit.</dd> 
<dt>remove =&gt; BOOL</dt> 
<dd>By default, if FROM is <b>deleted</b> in the commit, nothing happens to TO. If you want to have the file TO removed from the repository when FROM is deleted, set this option to a true value such as '1'.</dd>
</dl><pre><code>        UPDATE_CONF_FILE(
            'conf/authz' =&gt; 'authz',
            validator    =&gt; ['/usr/local/bin/svnauthcheck'],
            generator    =&gt; ['/usr/local/bin/authz-expand-includes'],
            actuator     =&gt; ['/usr/local/bin/notify-auth-change'],
            rotate       =&gt; 2,
        );
        UPDATE_CONF_FILE(
            'conf/svn-hooks.conf' =&gt; 'svn-hooks.conf',
            validator    =&gt; [qw(/usr/bin/perl -c)],
            actuator     =&gt; sub {
                                my ($contents, $file) = @_;
                                die "Can't use Gustavo here." if $contents =~ /gustavo/;
                            },
            rotate       =&gt; 2,
        );
        UPDATE_CONF_FILE(
            qr:/file(\n+)$:' =&gt; 'subdir/$1/file',
            rotate       =&gt; 2,
            remove       =&gt; 1,
        );</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

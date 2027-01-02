---
title: "SVN::Hooks::Generic(3)"
name: "svn-hooks-generic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-generic/"
description: "SVN::Hooks::Generic – Implement generic checks for all Subversion hooks."
---

<p>SVN::Hooks::Generic – Implement generic checks for all Subversion hooks.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin allows you to easily write generic checks for all Subversion standard hooks. It's deprecated. You should use the SVN::Hooks hook defining exported directives instead.</p><p>This module is configured by the following directive.</p><h3>GENERIC(HOOK =&gt; FUNCTION, HOOK =&gt; [FUNCTIONS], ...)</h3><p>This directive associates FUNCTION with a specific HOOK. You can make more than one association with a single directive call, or you can use multiple calls to make multiple associations. Moreover, you can associate a hook with a single function or with a list of functions (passing them as elements of an array). All functions associated with a hook will be called in an unspecified order with the same arguments.</p><p>Each hook must be associated with functions with a specific signature, i.e., the arguments that are passed to the function depends on the hook to which it is associated.</p><p>The hooks are specified by their standard names.</p><p>The function signatures are the following:</p><dl> 
<dt>post-commit(SVN::Look)</dt> 
 
<dt>post-lock(repos-path, username)</dt> 
 
<dt>post-revprop-change(SVN::Look, username, property-name, action)</dt> 
 
<dt>post-unlock(repos-path, username)</dt> 
 
<dt>pre-commit(SVN::Look)</dt> 
 
<dt>pre-lock(repos-path, path, username, comment, steal-lock-flag)</dt> 
 
<dt>pre-revprop-change(SVN::Look, username, property-name, action)</dt> 
 
<dt>pre-unlock(repos-path, path, username, lock-token, break-unlock-flag)</dt> 
 
<dt>start-commit(repos-path, username, capabilities, txt-name)</dt> 

</dl><p>The functions may perform whatever checks they want. If the checks succeed the function must simply return. Otherwise, they must die with a suitable error message, which will be sent back to the user performing the Subversion action which triggered the hook.</p><p>The sketch below shows how this directive could be used.</p><pre><code>        sub my_start_commit {
            my ($repo_path, $username, $capabilities, $txt_name) = @_;
            # ...
        }
        sub my_pre_commit {
            my ($svnlook) = @_;
            # ...
        }
        GENERIC(
            'start-commit' =&gt; \&amp;my_start_commit,
            'pre-commit'   =&gt; \&amp;my_pre_commit,
        );</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "B::Hooks::OP::Check(3)"
name: "b-hooks-op-check"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-hooks-op-check/"
description: "B::Hooks::OP::Check – Wrap OP check callbacks"
---

<p>B::Hooks::OP::Check – Wrap OP check callbacks</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>    # include "hook_op_check.h"
    STATIC OP *my_const_check_op (pTHX_ OP *op, void *user_data) {
        /* ... */
        return op;
    }
    STATIC hook_op_check_id my_hook_id = 0;
    void
    setup ()
        CODE:
            my_hook_id = hook_op_check (OP_CONST, my_const_check_op, NULL);
    void
    teardown ()
        CODE:
            hook_op_check_remove (OP_CONST, my_hook_id);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a C API for XS modules to hook into the callbacks of &quot;PL_check&quot;.</p>
<p>ExtUtils::Depends is used to export all functions for other XS modules to use. Include the following in your Makefile.PL:</p>

<pre>    my $pkg = ExtUtils::Depends-&gt;new('Your::XSModule', 'B::Hooks::OP::Check');
    WriteMakefile(
        ... # your normal makefile flags
        $pkg-&gt;get_makefile_vars,
    );
</pre>
<p>Your XS module can now include &quot;hook_op_check.h&quot;.</p> <h2>TYPES</h2> <h3>typedef OP *(*hook_op_check_cb) (pTHX_ OP *, void *);</h3>
<p>Type that callbacks need to implement.</p> <h3>typedef UV hook_op_check_id</h3>
<p>Type to identify a callback.</p> <h2>FUNCTIONS</h2> <h3>hook_op_check_id hook_op_check (opcode type, hook_op_check_cb cb, void *user_data)</h3>
<p>Register the callback &quot;cb&quot; to be called after the &quot;PL_check&quot; function for opcodes of the given &quot;type&quot;. &quot;user_data&quot; will be passed to the callback as the last argument. Returns an id that can be used to remove the callback later on.</p> <h3>void *hook_op_check_remove (opcode type, hook_op_check_id id)</h3>
<p>Remove the callback identified by &quot;id&quot;. Returns the user_data that the callback had.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=B-Hooks-OP-Check&gt; (or bug-B-Hooks-OP-Check@rt.cpan.org &lt;mailto:bug-B-Hooks-OP-Check@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Zefram &lt;zefram@fysh.org&gt;</li> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

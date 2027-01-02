---
title: "File::KDBX::Safe(3)"
name: "file-kdbx-safe"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-safe/"
description: "File::KDBX::Safe – Keep strings encrypted while in memory"
---

<p>File::KDBX::Safe – Keep strings encrypted while in memory</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Safe;
    $safe = File::KDBX::Safe-&gt;new;
    my $msg = 'Secret text';
    $safe-&gt;add(\$msg);
    # $msg is now undef, the original message no longer in RAM
    my $obj = { value =&gt; 'Also secret' };
    $safe-&gt;add($obj);
    # $obj is now { value =&gt; undef }
    say $safe-&gt;peek($msg);  # Secret text
    $safe-&gt;unlock;
    say $msg;               # Secret text
    say $obj-&gt;{value};      # Also secret</code></pre><h2>DESCRIPTION</h2>
<p>This module provides memory protection functionality. It keeps strings encrypted in memory and decrypts them as-needed. Encryption and decryption is done using a File::KDBX::Cipher::Stream.</p>
<p>A safe can protect one or more (possibly many) strings. When a string is added to a safe, it gets added to an internal list so it will be decrypted when the entire safe is unlocked.</p> <h2>ATTRIBUTES</h2> <h3>cipher</h3>
<pre>    $cipher = $safe-&gt;cipher;
</pre>
<p>Get the File::KDBX::Cipher::Stream protecting a safe.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $safe = File::KDBX::Safe-&gt;new(%attributes);
    $safe = File::KDBX::Safe-&gt;new(\@strings, %attributes);
</pre>
<p>Create a new safe for storing secret strings encrypted in memory.</p>
<p>If a cipher is passed, its stream will be reset.</p> <h3>clear</h3>
<pre>    $safe = $safe-&gt;clear;
</pre>
<p>Clear a safe, removing all store contents permanently. Returns itself to allow method chaining.</p> <h3>lock</h3> <h3>add</h3>
<pre>    $safe = $safe-&gt;lock(@strings);
    $safe = $safe-&gt;lock(\@strings);
</pre>
<p>Add one or more strings to the memory protection stream. Returns itself to allow method chaining.</p> <h3>lock_protected</h3> <h3>add_protected</h3>
<pre>    $safe = $safe-&gt;lock_protected(@strings);
    $safe = $safe-&gt;lock_protected(\@strings);
</pre>
<p>Add strings that are already encrypted. Returns itself to allow method chaining.</p>
<p><b>WARNING:</b> The cipher must be the same as was used to originally encrypt the strings. You must add already-encrypted strings in the order in which they were original encrypted or they will not decrypt correctly. You almost certainly do not want to add both unprotected and protected strings to a safe.</p> <h3>unlock</h3>
<pre>    $safe = $safe-&gt;unlock;
</pre>
<p>Decrypt all the strings. Each stored string is set to its original value, potentially overwriting any value that might have been set after locking the string (so you probably should avoid modification to strings while locked). The safe is implicitly cleared. Returns itself to allow method chaining.</p>
<p>This happens automatically when the safe is garbage-collected.</p> <h3>peek</h3>
<pre>    $string_value = $safe-&gt;peek($string);
    ...
    erase $string_value;
</pre>
<p>Peek into the safe at a particular string without decrypting the whole safe. A copy of the string is returned, and in order to ensure integrity of the memory protection you should erase the copy when you're done.</p>
<p>Returns &quot;undef&quot; if the given $string is not in memory protection.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

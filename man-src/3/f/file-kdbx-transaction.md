---
title: "File::KDBX::Transaction(3)"
name: "file-kdbx-transaction"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-transaction/"
description: "File::KDBX::Transaction – Make multiple database edits atomically"
---

<p>File::KDBX::Transaction – Make multiple database edits atomically</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>ATTRIBUTES</h2> <h3>object</h3>
<p>Get the object being transacted on.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $txn = File::KDBX::Transaction-&gt;new($object);
</pre>
<p>Construct a new database transaction for editing an object atomically.</p> <h3>commit</h3>
<pre>    $txn-&gt;commit;
</pre>
<p>Commit the transaction, making updates to the &quot;object&quot; permanent.</p> <h3>rollback</h3>
<pre>    $txn-&gt;rollback;
</pre>
<p>Roll back the transaction, throwing away any updates to the &quot;object&quot; made since the transaction began. This happens automatically when the transaction is released, unless it has already been committed.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

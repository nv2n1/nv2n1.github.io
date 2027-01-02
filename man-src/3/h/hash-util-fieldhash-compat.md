---
title: "Hash::Util::FieldHash::Compat(3)"
name: "hash-util-fieldhash-compat"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-util-fieldhash-compat/"
description: "Hash::Util::FieldHash::Compat – Use Hash::Util::FieldHash or ties, depending on availability"
---

<p>Hash::Util::FieldHash::Compat – Use Hash::Util::FieldHash or ties, depending on availability</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Hash::Util::FieldHash::Compat;
    # pretend you are using L&lt;Hash::Util::FieldHash&gt;
    # under older perls it'll be Tie::RefHash::Weak instead (slower, but same behavior)</code></pre><h2>DESCRIPTION</h2>
<p>Under older perls this module provides a drop-in compatible API to Hash::Util::FieldHash using perltie. When Hash::Util::FieldHash is available it will use that instead.</p>
<p>This way code requiring field hashes can benefit from fast, robust field hashes on Perl 5.10 and newer, but still run on older perls that don't ship with that module.</p>
<p>See Hash::Util::FieldHash for all the details of the API.</p> <h2>SEE ALSO</h2>
<p>Hash::Util::FieldHash, Tie::RefHash, Tie::RefHash::Weak.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Hash-Util-FieldHash-Compat&gt; (or bug-Hash-Util-FieldHash-Compat@rt.cpan.org &lt;mailto:bug-Hash-Util-FieldHash-Compat@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by יובל קוג'מן (Yuval Kogman).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

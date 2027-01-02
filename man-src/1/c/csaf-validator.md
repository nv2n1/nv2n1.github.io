---
title: "csaf-validator(1)"
name: "csaf-validator"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csaf-validator/"
description: "csaf-validator – CSAF Validator"
---

<p>csaf-validator – CSAF Validator</p> <h2>SYNOPSIS</h2>
<pre><code>    csaf-validator --file PATH
    csaf-validator [--help|--man|-v]
    Options:
      -f, --file PATH   CSAF document path
          --help        Brief help message
          --man         Full documentation
      -v, --version     Print version</code></pre><h2>DESCRIPTION</h2>
<p>&quot;csaf-validator&quot; CSAF Validator</p> <h2>EXAMPLES</h2>
<pre>    $ csaf-validator -f csaf-document.json
    [error] /document/tracking/revision_history: Sorted Revision History (6.1.14 - mandatory)
    [error] /document/tracking/version: Detected newer revision of document (6.1.16 - mandatory)
    $ cat csaf-document.json | csaf-validator
    [error] /product_tree/branches/0/branches/0/branches/name: Version Range in Product Version (6.1.31 - mandatory)
</pre> <h2>SEE ALSO</h2>
<p>csaf-rolie</p> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2023-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>

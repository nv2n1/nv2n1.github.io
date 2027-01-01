---
title: "Lintian::Spelling(3)"
name: "lintian-spelling"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-spelling/"
description: "Lintian::Spelling – Lintian spell checks shared between multiple scripts"
---

<p>Lintian::Spelling -- Lintian spell checks shared between multiple scripts</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Spelling qw(check_spelling);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to do some Lintian checks that need to be done in multiple places. There are certain low-level checks, such as validating a maintainer name and e-mail address or checking spelling, which apply in multiple situations and should be done in multiple checks scripts or in checks scripts and the Lintian front-end.</p>
<p>The functions provided by this module issue tags directly, usually either taking the tag name to issue as an argument or dynamically constructing the tag name based on function parameters. The caller is responsible for ensuring that all tags are declared in the relevant *.desc file with proper descriptions and other metadata. The possible tags issued by each function are described in the documentation for that function.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>check_spelling(TEXT,[ EXCEPTIONS,] CODEREF)</dt> 
<dd>Performs a spelling check of TEXT. Call CODEREF once for each unique misspelling with the following arguments:</dd>
</dl> <dl> 
<dt>The misspelled word/phrase</dt> 
 
<dt>The correct word/phrase</dt> 

</dl> <p>If EXCEPTIONS is given, it will be used as an array ref of exceptions. Any lowercase word appearing as a key of that array will never be considered a spelling mistake (exception being if it is a part of a multiword misspelling).</p>
<p>Returns the number of spelling mistakes found in TEXT.</p> <dl> 
<dt>check_spelling_picky(TEXT, CODEREF)</dt> 
<dd>Performs a spelling check of TEXT. Call CODEREF once for each unique misspelling with the following arguments:</dd>
</dl> <dl> 
<dt>The misspelled word/phrase</dt> 
 
<dt>The correct word/phrase</dt> 

</dl> <p>This method performs some pickier corrections - such as checking for common capitalization mistakes - which would are not included in check_spelling as they are not appropriate for some files, such as changelogs.</p>
<p>Returns the number of spelling mistakes found in TEXT.</p> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian. Based on code from checks scripts by Marc Brockschmidt and Richard Braakman.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>

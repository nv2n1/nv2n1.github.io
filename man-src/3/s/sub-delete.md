---
title: "Sub::Delete(3)"
name: "sub-delete"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-delete/"
description: "Sub::Delete – Perl module enabling one to delete subroutines"
---

<p>Sub::Delete – Perl module enabling one to delete subroutines</p> <h2>VERSION</h2>
<p>1.00003</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::Delete;
    sub foo {}
    delete_sub 'foo';
    eval 'foo();1' or die; # dies</code></pre><h2>DESCRIPTION</h2>
<p>This module provides one function, &quot;delete_sub&quot;, that deletes the subroutine whose name is passed to it. (To load the module without importing the function, write &quot;use Sub::Delete();&quot;.)</p>
<p>This does more than simply undefine the subroutine in the manner of &quot;undef &amp;foo&quot;, which leaves a stub that can trigger AUTOLOAD (and, consequently, won't work for deleting methods). The subroutine is completely obliterated from the symbol table (though there may be references to it elsewhere, including in compiled code).</p> <h2>PREREQUISITES</h2>
<p>This module requires perl 5.8.3 or higher.</p> <h2>LIMITATIONS</h2>
<p>If you take a reference to a glob containing a subroutine, and then delete the subroutine with &quot;delete_sub&quot;, you will find that the glob you referenced still has a subroutine in it. This is because &quot;delete_sub&quot; removes a glob, replaces it with another, and then copies the contents of the old glob into the new one, except for the &quot;CODE&quot; slot. (This is nearly impossible to fix without breaking constant::lexical.)</p> <h2>BUGS</h2>
<p>If you find any bugs, please report them to the author via e-mail.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Copyright (C) 2008-10 Father Chrysostomos (sprout at, um, cpan dot org)</p>
<p>This program is free software; you may redistribute or modify it (or both) under the same terms as perl.</p> <h2>SEE ALSO</h2>
<p>perltodo, which has &quot;delete &amp;sub&quot; listed as a possible future feature</p>
<p>Symbol::Glob and Symbol::Util, both of which predate this module (but I only discovered them recently), and which allow one to delete any arbitrary slot from a glob. Neither of them takes perl 5.10 constants into account, however. They also both differ from this module, in that a subroutine referenced in compiled code can no longer be called if deleted from its glob. The entire glob must be replaced (which this module does).</p>

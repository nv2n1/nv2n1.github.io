---
title: "ExtUtils::Constant::Utils(3)"
name: "extutils-constant-utils"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-constant-utils/"
description: "ExtUtils::Constant::Utils – helper functions for ExtUtils::Constant"
---

<p>ExtUtils::Constant::Utils – helper functions for ExtUtils::Constant</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::Constant::Utils qw (C_stringify);
    $C_code = C_stringify $stuff;</code></pre><h2>DESCRIPTION</h2>
<p>ExtUtils::Constant::Utils packages up utility subroutines used by ExtUtils::Constant, ExtUtils::Constant::Base and derived classes. All its functions are explicitly exportable.</p> <h2>USAGE</h2>
<dl> 
<dt>C_stringify NAME</dt> 
<dd>A function which returns a 7 bit ASCII correctly \ escaped version of the string passed suitable for C's &quot;&quot; or ''. It will die if passed Unicode characters.</dd> 
<dt>perl_stringify NAME</dt> 
<dd>A function which returns a 7 bit ASCII correctly \ escaped version of the string passed suitable for a perl &quot;&quot; string.</dd>
</dl> <h2>AUTHOR</h2>
<p>Nicholas Clark &lt;nick@ccl4.org&gt; based on the code in &quot;h2xs&quot; by Larry Wall and others</p>

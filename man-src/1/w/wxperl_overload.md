---
title: "wxperl_overload(1)"
name: "wxperl_overload"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxperl_overload/"
description: "wxperl_overload – create overload declarations for wxPerl extensions"
---

<p>wxperl_overload – create overload declarations for wxPerl extensions</p> <h2>SYNOPSIS</h2>
<pre><code>    # usually invoked from Makefile
    wxperl_overload &lt;.cpp file&gt; &lt;.h file&gt; files...
    wxperl_overload &lt;.cpp file&gt; &lt;.h file&gt; file.lst</code></pre><h2>DOCUMENTATION</h2>
<p>This script if usually invoked from an &quot;ExtUtils::MakeMaker&quot;-generated file by using &quot;WX_OVERLOAD&quot; in <i>Makefile.PL</i>.</p>
<p>Scans the files given on the command line or listed in the <i>.lst</i> file searching for wxPerl overload declarations. Writes a <i>.h</i> file with matching <i>.cpp</i> file containing the definition for wxPerl overload constants.</p>

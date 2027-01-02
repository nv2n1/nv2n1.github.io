---
title: "wml::std::tags(3)"
name: "wml-std-tags"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-std-tags/"
description: "wml::std::tags – Standard Support Tags"
---

<p>wml::std::tags – Standard Support Tags</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::std::tags
 #   Pass 2: advanced if constructs
 &lt;ifdef varname thenval elseval&gt;
 #   Pass 3: support tag
 &lt;perl&gt; ... &lt;/perl&gt;
 &lt;say&gt; ... &lt;/say&gt;
 #   Pass 4: support tag
 &lt;m4&gt; ... &lt;/m4&gt;
 #   Pass 4: symbols
 &lt;symbol name value&gt;
 &lt;symbol name undef&gt;
 #   Pass 5: diversions
 &lt;dump NAME&gt;
 &lt;enter NAME&gt; ... &lt;leave&gt;
 &lt;divert NAME&gt; ... &lt;/divert&gt;
 #   Pass 6: support tag
 &lt;asubst ...&gt; ... &lt;/asubst&gt;
 #   Client-Side JavaScript: support tag
 &lt;javascript [version=..] [language=..]
             [type=..] [src=...] [defer] [nohead] [nolang]&gt;
 ...
 &lt;/javascript&gt;
 #   Resynchronize line numbers for more accurate pass 3 warnings
 &lt;sync-lines&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file defines some standard support tags one needs all the time. All tags are self-explanatory and briefly mentioned in <b>wml_intro</b>(1), except the last two which are described below.</p> <h3><b></b><b>&quot;&lt;javascript&gt;&quot;</b><b>:</b></h3>
<p>This tag was primarily a shorthand for &quot;&lt;script type=&quot;text/javascript&quot; language=&quot;JavaScript&quot;&gt;&quot; but it has evolved. If the &quot;&lt;head&gt;&quot; tag is defined and is a complex macro, e.g. when calling &quot;wml::std::page&quot;, then Javascript code is automatically passed to this macro and should be diverted to the HEAD section of HTML documents. This diversion preserve lang slices in multi-lingual documents. Those features may be disabled by the ``nohead'' and ``nolang'' attributes.</p> <h3><b></b><b>&quot;&lt;sync-lines&gt;&quot;</b><b>:</b></h3>
<p>WML tries to print information on input file and line numbers when warnings or errors are reported in passes 2 and 3. Some special sentences containing file names and line numbers are inserted during pass 1. So pass 2 have an accurate knowledge of where warnings appear in input file. But it also filters it without preserving lines, so after pass 2 information is almost unusable. By putting &quot;&lt;sync-lines&gt;&quot; in input file, it forces pass 2 to resynchronize information on line numbers. So for debugging pass 3, it could be of some help to insert &quot;&lt;sync-lines&gt;&quot; before ePerl code.</p> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3, P4, P6
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b>wml</b>(1)</p>

---
title: "critcl_tcl9(3)"
name: "critcl_tcl9"
section: "3"
letter: "c"
url: "/docs/linux/man/3-critcl_tcl9/"
description: "critcl_tcl9 – How To Adapt Critcl Packages for Tcl 9"
---

<p>critcl_tcl9 – How To Adapt Critcl Packages for Tcl 9</p> <h2>DESCRIPTION</h2>
<p>Be welcome to the <i>C Runtime In Tcl</i> (short: <i>CriTcl</i>), a system for embedding and using C code from within <i>Tcl</i> [http://core.tcl-lang.org/tcl] scripts.</p>
<p>This guide contains notes and actions to take by writers of <i>CriTcl</i>-based packages to make their code workable for both Tcl 8.6 and 9.</p>
<dl> 
<dt>[1]</dt> 
<dd>Generally, if there is no interest in moving to Tcl 9, i.e. Tcl 8.[456] are the only supported runtimes, then just keep using <i>CriTcl</i> <b>3.2</b>. <p>The remainder of this document can be ignored.</p> </dd> 
<dt>[2]</dt> 
<dd>Use <i>CriTcl</i> version 3.3.1 <i>if, and only if</i> Tcl 9 support is wanted. <p>With some work this will then also provide backward compatibility with Tcl 8.6.</p> </dd> 
<dt>[3]</dt> 
<dd>Header &quot;<i>tcl.h</i>&quot; <p>Replace any inclusion of Tcl's public &quot;<i>tcl.h</i>&quot; header file in the package's C code with the inclusion of <i>CriTcl</i>'s new header file &quot;<i>tclpre9compat.h</i>&quot;.</p> <p>This includes &quot;<i>tcl.h</i>&quot; and further provides a set of compatibility definitions which make supporting both Tcl 8.6 and Tcl 9 in a single code base easier.</p> <p>The following notes assume that this compatibility layer is in place.</p> </dd> 
<dt>[4]</dt> 
<dd><b>critcl::tcl</b> <p>Before <i>CriTcl</i> 3.3.1 a single default (<b>8.4</b>) was used for the minimum Tcl version, to be overriden by an explicit <b>critcl::tcl</b> in the package code.</p> <p>Now the default is dynamic, based on the <i>runtime</i> version, i.e. <b>package provide Tcl</b>, <i>CriTcl</i> is run with/on.</p> <p>When running on Tcl 9 the new default is version <b>9</b>, and <b>8.6</b> else. <i>Note</i> how this other default was bumped up from <b>8.4</b>.</p> <p>As a consequence it is possible to</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Support just Tcl 8.4+, 8.5+, by having an explicit <b>critcl::tcl 8.x</b> in the package code. <p><i>Remember however</i>, it is better to simply stick with <i>CriTcl</i> <b>3.2</b> for this.</p> </dd> 
<dt>[2]</dt> 
<dd>Support just Tcl 9 by having an explicit <b>critcl::tcl 9</b> in the package code.</dd> 
<dt>[3]</dt> 
<dd>Support both Tcl 8.6 and Tcl 9 (but not 8.4/8.5) by leaving <b>critcl::tcl</b> out of the code and using the proper <b>tclsh</b> version to run <i>CriTcl</i> with.</dd>
</dl> <dl> 
<dt>[5]</dt> 
<dd>Code checking <p><i>CriTcl</i> 3.3.1 comes with a very basic set of code checks pointing out places where compatibility might or will be an issue.</p> <p>The implementation checks all inlined C code declared by <b>critcl::ccode</b>, <b>critcl::ccommand</b>, <b>critcl::cproc</b> (and related/derived commands), as well as the C companion files declared with <b>critcl::csources</b>.</p> <p>It is very basic because it simply greps the code line by line for a number of patterns and reports on their presence. The C code is not fully parsed. The check can and will report pattern found in C code comments, for example.</p> <p>The main patterns deal with functions affected by the change to <b>Tcl_Size</b>, the removal of old-style interpreter state handling, and command creation.</p> <p>A warning message is printed for all detections.</p> <p>This is disabled for the <b>Tcl_Size</b>-related pattern if the line also matches the pattern <b>*OK tcl9*</b>.</p> <p>In this way all places in the code already handled can be marked and excluded from the warnings.</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Interpreter State handling <p>Tcl 9 removed the type <b>Tcl_SavedResult</b> and its associated functions <b>Tcl_SaveResult</b>, <b>Tcl_RestoreResult</b>, and <b>Tcl_DiscardResult</b>.</p> <p>When a package uses this type and the related functions a rewrite is necessary.</p> <p>With Tcl 9 use of type <b>Tcl_InterpState</b> and its functions <b>Tcl_SaveInterpState</b>, <b>Tcl_RestoreInterpState</b>, and <b>Tcl_DiscardInterpState</b> is now required.</p> <p>As these were introduced with Tcl 8.5 the rewrite gives us compatibility with Tcl 8.6 for free.</p> </dd> 
<dt>[2]</dt> 
<dd><b>Tcl_Size</b> <p>One of the main changes introduced with Tcl 9 is the breaking of the 2G barrier for the number of bytes in a string, elements in a list, etc. In a lot of interfaces <b>int</b> was replaced with <b>Tcl_Size</b>, which is effectively <b>ptrdiff_t</b> behind the scenes.</p> <p>The &quot;<i>tclpre9compat.h</i>&quot; header mentioned above provides a suitable definition of <b>Tcl_Size</b> for <b>8.6</b>, i.e. maps it to <b>int</b>. This enables the package code to use <b>Tcl_Size</b> everywhere and still have it work for both Tcl 8.6 and 9.</p> <p>It is of course necessary to rewrite the package code to use <b>Tcl_Size</b>.</p> <p>The checker reports all lines in the C code using a function whose signature was changed to use <b>Tcl_Size</b> over <b>int</b>.</p> <p>Note that it is necessary to manually check the package code for places where a <b>%d</b> text formatting specification should be replaced with <b>TCL_SIZE_FMT</b>.</p> <p>I.e. all places where <b>Tcl_Size</b> values are formatted with <b>printf</b>-style functions a formatting string</p> </dd>
</dl> <pre>&quot;... %d ...&quot;</pre> <dl> 
<dt>has</dt> 

</dl> <pre>&quot;... &quot; TCL_SIZE_FMT &quot; ...&quot;</pre> <p>The macro <b>TCL_SIZE_FMT</b> is defined by Critcl's compatibility layer, as an extension of the <b>TCL_SIZE_MODIFIER</b> macro which only contains the formatting modifier to insert into a plain <b>%d</b> to handle <b>Tcl_Size</b> values.</p>
<p><i>Note</i> how the original formatting string is split into multiple strings. The C compiler will fuse these back together into a single string.</p>
<dl> 
<dt>[3]</dt> 
<dd>Command creation. <p>This is technically a part of the <b>Tcl_Size</b> changes.</p> <p>All places using <b>Tcl_CreateObjCommand</b> have to be rewritten to use <b>Tcl_CreateObjCommand2</b> instead, and the registered command functions to use <b>Tcl_Size</b> for their <i>objc</i> argument.</p> <p>The &quot;<i>tclpre9compat.h</i>&quot; header maps this back to the old function when compilation is done against Tcl 8.6.</p> <p><i>CriTcl</i> does this itself for the commands created via <b>critcl::ccommand</b>, <b>critcl::cproc</b>, and derived places (<b>critcl::class</b>).</p> </dd> 
<dt>[4]</dt> 
<dd>TIP 494. This TIP adds three semantic constants wrapping <b>-1</b> to Tcl 9 to make the meaning of code clearer. As part of this it also casts the constant to the proper type. They are:</dd>
</dl> <ul> <li><b>TCL_IO_FAILURE</b></li> <li><b>TCL_AUTO_LENGTH</b></li> <li><b>TCL_INDEX_NONE</b></li>
</ul> <p>Critcl's compatibility layer provides the same constants to Tcl 8.6.</p>
<p>Critcl's new checker highlights places where <b>TCL_AUTO_LENGTH</b> is suitable.</p>
<p>Doing this for the other two constants looks to require deeper and proper parsing of C code, which the checker does not do.</p> <h2>ADDITIONAL REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>https://wiki.tcl-lang.org/page/Porting+extensions+to+Tcl+9</i></dd> 
<dt>[2]</dt> 
<dd><i>https://wiki.tcl-lang.org/page/Tcl+9+functions+using+Tcl%5FSize</i></dd> 
<dt>[3]</dt> 
<dd><i>https://core.tcl-lang.org/tcl/wiki?name=Migrating%20scripts%20to%20Tcl%209</i></dd> 
<dt>[4]</dt> 
<dd><i>https://core.tcl-lang.org/tcl/wiki?name=Migrating%20C%20extensions%20to%20Tcl%209</i></dd>
</dl> <h2>AUTHORS</h2>
<p>Jean Claude Wippler, Steve Landers, Andreas Kupries</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report them at <i>https://github.com/andreas-kupries/critcl/issues</i>. Ideas for enhancements you may have for either package, application, and/or the documentation are also very welcome and should be reported at <i>https://github.com/andreas-kupries/critcl/issues</i> as well.</p> <h2>KEYWORDS</h2>
<p>C code, Embedded C Code, calling C code from Tcl, code generator, compile &amp; run, compiler, dynamic code generation, dynamic compilation, generate package, linker, on demand compilation, on-the-fly compilation</p> <h2>CATEGORY</h2>
<p>Glueing/Embedded C code</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jean-Claude Wippler
Copyright (c) Steve Landers
Copyright (c) 2011-2024 Andreas Kupries
</pre>

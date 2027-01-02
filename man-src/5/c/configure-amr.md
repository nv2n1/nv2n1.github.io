---
title: "configure.amr(5)"
name: "configure-amr"
section: "5"
letter: "c"
url: "/docs/linux/man/5-configure-amr/"
description: "configure.amr – configuration file for AMR"
---

<p><code>configure.amr</code> – configuration file for AMR</p> <h2>DESCRIPTION</h2>
<p>This file is used by amr(1) to autogenerate the Makefile.acr files and/or configure.acr files.</p> <h2>SYNTAX</h2>
<dl> 
<dt>CDIR path1 path2 ;</dt> <dd style="width: auto;"> </dd> 
<dt>CSOURCES foo.c bar.c ;</dt> <dd style="width: auto;"> </dd> 
<dt>CINCLUDES include1 include2 ;</dt> 
<dd>Include files used by the src files.</dd> 
<dt>CDEPS file1 file2;</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>acr(1) amr(1) acr-cat(1) configure.acr(5)</p> <h2>AUTHOR</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;</p>
<p>http://nopcode.org/wk.php/Acr</p>

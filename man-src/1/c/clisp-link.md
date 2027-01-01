---
title: "clisp-link(1)"
name: "clisp-link"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clisp-link/"
description: "clisp-link – link a new external module to CLISP[1]."
---

<p>clisp-link – link a new external module to <b></b><b>CLISP</b>[1].</p> <h2>SYNOPSIS</h2>
<p>clisp-link [create] [module] [file...]</p><p>clisp-link [add] [source] [destination] [module...]</p><p>clisp-link [run] [source] [module...]</p><p>clisp-link [install] [module...]</p><h2>DESCRIPTION</h2>
<p>This shell script operates on <b></b><b>CLISP</b>[1] module sets and linking sets:</p>

<p>•<b>create</b>s new module sets out of source files</p>

<p>•<b>add</b>s module sets to a linking set to produce a new linking set</p>

<p>•<b>run</b>s <b></b><b>CLISP</b>[1] with module sets added</p>

<p>•<i>Only in </i><i></i><b></b><b>CLISP</b>[1]<i> built </i><i></i><b>without</b><i> configure flag </i><i></i><b>--without-dynamic-modules</b><i>.</i></p><p><b>install</b>s new module sets for general use</p> <h2>OPTIONS</h2>
<p><b>create</b></p>
<p>The command</p> <pre>$ <b>clisp-link</b> <b>create</b> <i>module</i> <i>file</i> ...</pre> <p>creates a module set in <i>module</i> directory which refers (via symbolic links) to files <i>file</i>... The files are expected to be modules of their own.</p> <p><b>add</b></p>
<p>The command</p> <pre>$ <b>clisp-link</b> <b>add</b> <i>source</i> <i>destination</i> <i>module</i> ...</pre> <p>combines the linking set in directory <i>source</i> and the modules in directories <i>module</i>... to a new linking set, in the directory <i>destination</i> which is newly created.</p> <p><b>run</b></p>
<p>The command</p> <pre>$ <b>clisp-link</b> <b>run</b> <i>source</i> <i>module</i> ...</pre> <p>runs the linking set in directory <i>source</i>, with the modules in directories <i>module</i>... Unless <b></b><b>CLISP</b>[1] has been built with the configuration option <b>--without-dynamic-modules</b>, the loading will be performed using <b>SYS::DYNLOAD-MODULES</b>. Otherwise - this is much slower - a temporary linking set will be created and deleted afterwards.</p> <p><b>install</b></p>
<p><i>Only in </i><i></i><b></b><b>CLISP</b>[1]<i> built </i><i></i><b>without</b><i> configure flag </i><i></i><b>--without-dynamic-modules</b><i>.</i></p><p>The command</p>
 <pre>$ <b>clisp-link</b> <b>install</b> <i>module</i> ...</pre> <p>installs the modules in directories <i>module</i>... into <i>CUSTOM:*LIB-DIRECTORY*</i> or, if it is not writable to the user (e.g., if a system-wide <b></b><b>CLISP</b>[1] installation is used and the user does not have administrative privileges), into <i>CUSTOM:*USER-LIB-DIRECTORY*</i>.</p>
<p>Variable <i>CUSTOM:*USER-LIB-DIRECTORY*</i> is initially set to (<b></b><b>MERGE-PATHNAMES</b>[2] &quot;.clisp/&quot; (<b></b><b>USER-HOMEDIR-PATHNAME</b>[3])) if that directory exists, and can be reset in the RC file.</p>

<p><br/>
<b>Note</b>
<br/>
Do <b>not</b> add <i>CUSTOM:*USER-LIB-DIRECTORY*</i> to <i>CUSTOM:*LOAD-PATHS*</i> or under any element thereof. Use <b>REQUIRE</b> instead of <b>LOAD</b> to load dynamic modules.</p>
<p>For this command to work, each <i>module</i> directory must contain a Makefile with a <b>clisp-module-distrib</b> target which uses <b>LN</b> to distribute the files necessary to run the module into <b>destdir</b>. This is in addition to the general requirement that <b>link.sh</b> is present.</p> <h2>EXAMPLES</h2>
<p>See Section 32.2.6, “Example”.</p> <h2>FILES</h2>
<p><b>clisp-link</b> needs a “link kit” directory containing:</p>

<p>•&quot;modules.c&quot;</p>

<p>•&quot;clisp.h&quot;</p>
<p><b>clisp-link</b> expects to find these files in a subdirectory linkkit/ of the installation directory (i.e., <i>CUSTOM:*LIB-DIRECTORY*</i>) which it acquires by running</p>
 <pre>$ `dirname $0`/clisp <b>-b</b></pre> <p>This can be overridden by the <b>environment variable</b>[4] <b>CLISP_LINKKIT</b>.</p> <h2>SEE ALSO</h2>
<p>CLISP impnotes</p>
<p><a href="/docs/linux/man/1-clisp/">clisp</a>(1)</p> <h2>AUTHORS</h2>
<p><b>Bruno Haible</b> &lt;<b>http://www.haible.de/bruno/</b>&gt;</p>
<p>The original author and long-time maintainer.</p>
<p><b>Michael Stoll</b> &lt;<b>http://www.mathe2.uni-bayreuth.de/stoll/</b>&gt;</p>
<p>The original author.</p>
<p><b>Sam Steingold</b> &lt;<b>http://sds.podval.org/</b>&gt;</p>
<p>Co-maintainer since 1998.</p>
<p><b>Others</b></p>
<p>See <i>COPYRIGHT (file in the CLISP sources) </i> for the list of other contributors and the license.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1992-2024 Bruno Haible <br/> Copyright © 1998-2018 Sam Steingold</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>CLISP</b></dd>
</dl>
<p>http://clisp.org</p>
<dl> 
<dt> 2.</dt> 
<dd><b>MERGE-PATHNAMES</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_merge-pathnames.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>USER-HOMEDIR-PATHNAME</b></dd>
</dl>
<p>http://www.ai.mit.edu/projects/iiip/doc/CommonLISP/HyperSpec/Body/fun_user-homedir-pathname.html</p>
<dl> 
<dt> 4.</dt> 
<dd>environment variable</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/basedefs/V1_chap08.html</p>

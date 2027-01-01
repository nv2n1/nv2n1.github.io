---
title: "mtxrun-context(1)"
name: "mtxrun-context"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtxrun-context/"
description: "mtx-context – ConTeXt Process Management"
---

<p> mtx-context – ConTeXt Process Management</p> <h2>SYNOPSIS</h2>
<pre><code>mtxrun --script context [ OPTIONS ... ] [ FILENAMES ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ConTeXt Process Management</b></p> <h2>OPTIONS: BASIC</h2>
<dl> 
<dt><b>--run</b></dt> 
<dd>process (one or more) files (default action)</dd> 
<dt><b>--make</b></dt> 
<dd>create context formats</dd> 
<dt><b>--ctx=name</b></dt> 
<dd>use ctx file (process management specification)</dd> 
<dt><b>--noctx</b></dt> 
<dd>ignore ctx directives and flags</dd> 
<dt><b>--interface</b></dt> 
<dd>use specified user interface (default: en)</dd> 
<dt><b>--autopdf</b></dt> 
<dd>close pdf file in viewer and start pdf viewer afterwards</dd> 
<dt><b>--purge</b></dt> 
<dd>purge files either or not after a run (--pattern=...)</dd> 
<dt><b>--purgeall</b></dt> 
<dd>purge all files either or not after a run (--pattern=...)</dd> 
<dt><b>--usemodule=list</b></dt> 
<dd>load the given module or style, normally part of the distribution</dd> 
<dt><b>--environment=list</b></dt> 
<dd>load the given environment file first (document styles)</dd> 
<dt><b>--mode=list</b></dt> 
<dd>enable given the modes (conditional processing in styles)</dd> 
<dt><b>--path=list</b></dt> 
<dd>also consult the given paths when files are looked for</dd> 
<dt><b>--arguments=list</b></dt> 
<dd>set variables that can be consulted during a run (key/value pairs)</dd> 
<dt><b>--randomseed=number</b></dt> 
<dd>set the randomseed</dd> 
<dt><b>--result=name</b></dt> 
<dd>rename the resulting output to the given name</dd> 
<dt><b>--trackers=list</b></dt> 
<dd>set tracker variables (show list with --showtrackers)</dd> 
<dt><b>--directives=list</b></dt> 
<dd>set directive variables (show list with --showdirectives)</dd> 
<dt><b>--silent=list</b></dt> 
<dd>disable logcategories (show list with --showlogcategories)</dd> 
<dt><b>--strip</b></dt> 
<dd>strip Lua code (only meant for production where no errors are expected)</dd> 
<dt><b>--errors=list</b></dt> 
<dd>show errors at the end of a run, quit when in list (also when --silent)</dd> 
<dt><b>--htmlerrorpage</b></dt> 
<dd>generate html error page instead (optional: =scite)</dd> 
<dt><b>--noconsole</b></dt> 
<dd>disable logging to the console (logfile only)</dd> 
<dt><b>--nodummy</b></dt> 
<dd>don't create a dummy file (can confuse pdf viewers that keep file in view)</dd> 
<dt><b>--purgeresult</b></dt> 
<dd>purge result file before run</dd> 
<dt><b>--find=string</b></dt> 
<dd>search for the given pattern in the documentation sources</dd> 
<dt><b>--forcexml</b></dt> 
<dd>force xml stub</dd> 
<dt><b>--forcecld</b></dt> 
<dd>force cld (context lua document) stub</dd> 
<dt><b>--forcelua</b></dt> 
<dd>force lua stub (like texlua)</dd> 
<dt><b>--forcemp</b></dt> 
<dd>force mp stub</dd> 
<dt><b>--arrange</b></dt> 
<dd>run extra imposition pass, given that the style sets up imposition</dd> 
<dt><b>--noarrange</b></dt> 
<dd>ignore imposition specifications in the style</dd> 
<dt><b>--pages</b></dt> 
<dd>report pagenumbers of names pages and list references (--page=... or --page=...)</dd> 
<dt><b>--jit</b></dt> 
<dd>use luajittex with jit turned off (only use the faster virtual machine)</dd> 
<dt><b>--jiton</b></dt> 
<dd>use luajittex with jit turned on (in most cases not faster, even slower)</dd> 
<dt><b>--once</b></dt> 
<dd>only run once (no multipass data file is produced)</dd> 
<dt><b>--runs</b></dt> 
<dd>process at most this many times</dd> 
<dt><b>--forcedruns</b></dt> 
<dd>process this many times (permits for optimization trial runs)</dd> 
<dt><b>--batchmode</b></dt> 
<dd>run without stopping and do not show messages on the console</dd> 
<dt><b>--nonstopmode</b></dt> 
<dd>run without stopping</dd> 
<dt><b>--nocompactfonts</b></dt> 
<dd>revert to less efficient (traditional) font scaling</dd> 
<dt><b>--nosynctex</b></dt> 
<dd>never initializes synctex (for production runs)</dd> 
<dt><b>--synctex</b></dt> 
<dd>run with synctex enabled (better use tupsynctex[state=start])</dd> 
<dt><b>--nodates</b></dt> 
<dd>omit runtime dates in pdf file (optional value: a number (1970 offset) or string &quot;YYYY-MM-DD HH:MM&quot;)</dd> 
<dt><b>--nocompression</b></dt> 
<dd>forcefully turns off compression in the backend</dd> 
<dt><b>--trailerid</b></dt> 
<dd>alternative trailer id (or constant one)</dd> 
<dt><b>--generate</b></dt> 
<dd>generate file database etc. (as luatools does)</dd> 
<dt><b>--paranoid</b></dt> 
<dd>do not descend to .. and ../..</dd> 
<dt><b>--version</b></dt> 
<dd>report installed context version</dd> 
<dt><b>--integrity</b></dt> 
<dd>report mismatch between binary and expectations</dd> 
<dt><b>--global</b></dt> 
<dd>assume given file present elsewhere</dd> 
<dt><b>--nofile</b></dt> 
<dd>use dummy file as jobname</dd> 
<dt><b>--forceinput</b></dt> 
<dd>use this file as input file instead of the given one</dd> 
<dt><b>--expert</b></dt> 
<dd>show some more options</dd>
</dl> <h2>OPTIONS: EXPERT</h2>
<dl> 
<dt><b>--touch</b></dt> 
<dd>update context version number (also provide --expert, optionally provide --basepath)</dd> 
<dt><b>--nostatistics</b></dt> 
<dd>omit runtime statistics at the end of the run</dd> 
<dt><b>--profile</b></dt> 
<dd>profile job (use: mtxrun --script profile --analyze)</dd> 
<dt><b>--timing</b></dt> 
<dd>generate timing and statistics overview</dd> 
<dt><b>--keeptuc</b></dt> 
<dd>keep previous tuc files (jobname-tuc-[run].tmp)</dd> 
<dt><b>--keeppdf</b></dt> 
<dd>keep previous pdf files (jobname-pdf-keep.tmp)</dd> 
<dt><b>--keeplog</b></dt> 
<dd>keep previous log files (jobname-log-[run].tmp)</dd> 
<dt><b>--notuc</b></dt> 
<dd>don't write a tuc file</dd> 
<dt><b>--lmtx</b></dt> 
<dd>force lmtx mode (when available)</dd> 
<dt><b>--overloadmode=error|warning|0--6|255</b></dt> 
<dd>enable csname overload checking</dd> 
<dt><b>--extra=name</b></dt> 
<dd>process extra (mtx-context-... in distribution)</dd> 
<dt><b>--extras</b></dt> 
<dd>show extras</dd> 
<dt><b>--ownerpassword</b></dt> 
<dd>encrypt the (pdf) file using this master password</dd> 
<dt><b>--userpassword</b></dt> 
<dd>use an additional password for opening the document</dd> 
<dt><b>--permissions</b></dt> 
<dd>list of: print, modify, extract, add, fillin, assemble, quality</dd> 
<dt><b>--wtpdf</b></dt> 
<dd>add an wtpdf conformance blob but best check first if it applies</dd>
</dl> <h2>OPTIONS: SPECIAL</h2>
<dl> 
<dt><b>--pdftex</b></dt> 
<dd>process file with texexec using pdftex</dd> 
<dt><b>--xetex</b></dt> 
<dd>process file with texexec using xetex</dd> 
<dt><b>--mkii</b></dt> 
<dd>process file with texexec</dd> 
<dt><b>--pipe</b></dt> 
<dd>do not check for file and enter scroll mode (--dummyfile=whatever.tmp)</dd> 
<dt><b>--parallel</b></dt> 
<dd>process multiple files at the same time (you can specify a number of processes, default: 8)</dd> 
<dt><b>--parallellist</b></dt> 
<dd>process commands in this file (lines that start with 'context')</dd> 
<dt><b>--sandbox</b></dt> 
<dd>process file in a limited environment</dd> 
<dt><b>--addbinarypath</b></dt> 
<dd>prepend the (found) binarypath to runners</dd>
</dl> <h2>AUTHOR</h2>
<p>More information about ConTeXt and the tools that come with it can be found at:</p>

<p><b>maillist:</b> ntg-context@ntg.nl / http://www.ntg.nl/mailman/listinfo/ntg-context</p>
<p><b>webpage:</b> http://www.pragma-ade.nl / http://tex.aanhet.net</p>
<p><b>wiki:</b> http://contextgarden.net</p>

---

title: "mtxrun(1)"
name: "mtxrun"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtxrun/"
description: "mtxrun – ConTeXt TDS Runner Tool"
---

<p> mtxrun – ConTeXt TDS Runner Tool</p> <h2>SYNOPSIS</h2>
<pre><code>mtxrun [ OPTIONS ... ] [ FILENAMES ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ConTeXt TDS Runner Tool</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--script</b></dt> 
<dd>run an mtx script (lua preferred method) (--noquotes), no script gives list</dd> 
<dt><b>--evaluate</b></dt> 
<dd>run code passed on the commandline (between quotes) (=loop) (exit|quit aborts)</dd> 
<dt><b>--execute</b></dt> 
<dd>run a script or program (texmfstart method) (--noquotes)</dd> 
<dt><b>--direct</b></dt> 
<dd>run a program</dd> 
<dt><b>--resolve</b></dt> 
<dd>resolve prefixed arguments</dd> 
<dt><b>--ctxlua</b></dt> 
<dd>run internally (using preloaded libs)</dd> 
<dt><b>--internal</b></dt> 
<dd>run script using built in libraries (same as --ctxlua)</dd> 
<dt><b>--locate</b></dt> 
<dd>locate given filename in database (default) or system (--first --all --detail)</dd> 
<dt><b>--tree=pathtotree</b></dt> 
<dd>use given texmf tree (default file: setuptex.tmf)</dd> 
<dt><b>--path=runpath</b></dt> 
<dd>go to given path before execution</dd> 
<dt><b>--ifchanged=filename</b></dt> 
<dd>only execute when given file has changed (md checksum)</dd> 
<dt><b>--iftouched=old,new</b></dt> 
<dd>only execute when given file has changed (time stamp)</dd> 
<dt><b>--makestubs</b></dt> 
<dd>create stubs for (context related) scripts</dd> 
<dt><b>--removestubs</b></dt> 
<dd>remove stubs (context related) scripts</dd> 
<dt><b>--stubpath=binpath</b></dt> 
<dd>paths where stubs wil be written</dd> 
<dt><b>--windows</b></dt> 
<dd>create windows (mswin) stubs</dd> 
<dt><b>--unix</b></dt> 
<dd>create unix (linux) stubs</dd> 
<dt><b>--addbinarypath</b></dt> 
<dd>prepend the (found) binarypath to runners</dd> 
<dt><b>--verbose</b></dt> 
<dd>give a bit more info</dd> 
<dt><b>--trackers=list</b></dt> 
<dd>enable given trackers</dd> 
<dt><b>--progname=str</b></dt> 
<dd>format or backend</dd> 
<dt><b>--platform=str</b></dt> 
<dd>show platform as seen by script</dd> 
<dt><b>--systeminfo=str</b></dt> 
<dd>show current operating system, processor, etc</dd> 
<dt><b>--edit</b></dt> 
<dd>launch editor with found file</dd> 
<dt><b>--launch</b></dt> 
<dd>launch files like manuals, assumes os support (--all,--list)</dd> 
<dt><b>--associate</b></dt> 
<dd>launch files like manuals, assumes os support via suffix association</dd> 
<dt><b>--timedrun</b></dt> 
<dd>run a script and time its run</dd> 
<dt><b>--autogenerate</b></dt> 
<dd>regenerate databases if needed (handy when used to run context in an editor)</dd> 
<dt><b>--usekpse</b></dt> 
<dd>use kpse as fallback (when no mkiv and cache installed, often slower)</dd> 
<dt><b>--forcekpse</b></dt> 
<dd>force using kpse (handy when no mkiv and cache installed but less functionality)</dd> 
<dt><b>--prefixes</b></dt> 
<dd>show supported prefixes</dd> 
<dt><b>--generate</b></dt> 
<dd>generate file database</dd> 
<dt><b>--variables</b></dt> 
<dd>show configuration variables</dd> 
<dt><b>--configurations</b></dt> 
<dd>show configuration order</dd> 
<dt><b>--directives</b></dt> 
<dd>show (known) directives</dd> 
<dt><b>--trackers</b></dt> 
<dd>show (known) trackers</dd> 
<dt><b>--experiments</b></dt> 
<dd>show (known) experiments</dd> 
<dt><b>--expand-braces</b></dt> 
<dd>expand complex variable</dd> 
<dt><b>--resolve-path</b></dt> 
<dd>expand variable (completely resolve paths)</dd> 
<dt><b>--expand-path</b></dt> 
<dd>expand variable (resolve paths)</dd> 
<dt><b>--expand-var</b></dt> 
<dd>expand variable (resolve references)</dd> 
<dt><b>--show-path</b></dt> 
<dd>show path expansion of ...</dd> 
<dt><b>--var-value</b></dt> 
<dd>report value of variable</dd> 
<dt><b>--find-file</b></dt> 
<dd>report file location</dd> 
<dt><b>--find-path</b></dt> 
<dd>report path of file</dd> 
<dt><b>--format-path</b></dt> 
<dd>report path where format files end up</dd> 
<dt><b>--pattern=string</b></dt> 
<dd>filter variables</dd> 
<dt><b>--all=string</b></dt> 
<dd>report all (when applicable)</dd> 
<dt><b>--format=string</b></dt> 
<dd>filter by file format (when applicable)</dd> 
<dt><b>--selfclean=string</b></dt> 
<dd>remove libraries (maintainance)</dd> 
<dt><b>--selfmerge=string</b></dt> 
<dd>embed libraries (maintainance)</dd> 
<dt><b>--selfupdate=string</b></dt> 
<dd>move to bin path (maintainance)</dd> 
<dt><b>--help=string</b></dt> 
<dd>show help info</dd> 
<dt><b>--help=string</b></dt> 
<dd>show version info</dd> 
<dt><b>--gethelp=string</b></dt> 
<dd>launch the given help info (--url)</dd>
</dl> <h2>AUTHOR</h2>
<p>More information about ConTeXt and the tools that come with it can be found at:</p>

<p><b>maillist:</b> ntg-context@ntg.nl / http://www.ntg.nl/mailman/listinfo/ntg-context</p>
<p><b>webpage:</b> http://www.pragma-ade.nl / http://tex.aanhet.net</p>
<p><b>wiki:</b> http://contextgarden.net</p>

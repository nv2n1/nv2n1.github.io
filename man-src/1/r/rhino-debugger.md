---
title: "rhino-debugger(1)"
name: "rhino-debugger"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rhino-debugger/"
description: "rhino-debugger – invokes the rhino JavaScript debugger GUI"
---

<p>rhino-debugger – invokes the rhino JavaScript debugger GUI</p>
 <h2>SYNOPSIS</h2>
<pre><code>rhino-debugger [options] script_filename_or_url [script_arguments]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>rhino-debugger</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page. It is written according to the html documentation.</p>
<p><b>rhino-debugger</b> is a start script for the rhino JavaScript debugger. The Rhino JavaScript debugger is a GUI that allows debugging of interpreted JavaScript scripts run in Rhino. Note that this debugger will not work with JavaScript scripts run in the mozilla browser since Rhino is not the engine used in such environments.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-w</dt> 
<dd>Enable warnings.</dd> 
<dt>-version <i>versionNumber</i></dt> 
<dd>Specifies the language version to compile with. The string versionNumber must be one of 100, 110, 120, 130, 140, 150, 160, 170, 180 or 200. See JavaScript Language Versions for more information on language$</dd> 
<dt>-opt, -O <i>optLevel</i></dt> 
<dd>Optimizes at level optLevel, which must be an integer between -1 and 9. -1 means Interpretive mode is always used. 0 means no optimizations whereas 9 means all optimizations are performed.</dd> 
<dt>-f <i>script_filename_or_url</i></dt> 
<dd>Reads script_filename_or_url content and execute it as a JavaScript script.</dd> 
<dt>-e <i>script_source</i></dt> 
<dd>Executes script_source as a JavaScript script.</dd> 
<dt>-modules <i>uri</i></dt> 
<dd>Add a single path or URL element to the CommonJS module search path. (implies -require)</dd> 
<dt>-require</dt> 
<dd>Enable CommonJS module support.</dd> 
<dt>-sandbox</dt> 
<dd>Enable CommonJS sandbox mode. (implies -require)</dd> 
<dt>-debug</dt> 
<dd>Generate debug code.</dd> 
<dt>-strict</dt> 
<dd>Enable strict mode.</dd> 
<dt>-fatal-warnings</dt> 
<dd>Treat warnings as errors.</dd> 
<dt>-encoding <i>charset</i></dt> 
<dd>Use specified character encoding as default when reading scripts.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>Example debugging the NervousText.js applet written in JavaScript. The example is provided in the librhino-java-doc package.</p>
<p>$ rhino-debugger NervousText.js</p>
 <h2>SEE ALSO</h2>
<p>The online documentation under https://developer.mozilla.org/en-US/docs/Mozilla/Projects/Rhino/Debugger</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Damien Raude-Morvan &lt;drazzib@debian.org&gt;, for the Debian project (but may be used by others).</p>

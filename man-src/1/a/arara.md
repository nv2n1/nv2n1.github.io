---

title: "arara(1)"
name: "arara"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arara/"
description: "arara – a TeX automation tool based on rules and directives."
---

<p>arara – a TeX automation tool based on rules and directives.</p> <h2>SYNOPSIS</h2>
<pre><code>arara [options] documents...</code></pre><h2>DESCRIPTION</h2>
<p><b>arara</b> is a TeX automation tool based on rules and directives. It gives you a way to enhance your TeX experience. The tool is an effort to provide a concise way to automate the daily TeX workflow for users and also package writers. Users might write their own rules when the provided ones do not suffice.</p>
<p>arara takes a list of documents as input. They will be processed according to their directives. Options apply to the execution of all documents.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--log</b></dt> 
<dd>Generate a log output.</dd> 
<dt><b>--verbose</b> / <b>--silent</b></dt> 
<dd>Print or suppress command output.</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Go through all the motions of running a command but with no actual calls.</dd> 
<dt><b>--safe-run</b></dt> 
<dd>Run in safe mode and disable potentially harmful features.</dd> 
<dt><b>--whole-file</b></dt> 
<dd>Extract directives in the file, not only in the header.</dd> 
<dt><b>--preamble</b> name</dt> 
<dd>Set the file preamble as named based on the configuration file.</dd> 
<dt><b>--timeout</b> milliseconds</dt> 
<dd>Sets an execution timeout for spawned processes.</dd> 
<dt><b>--language</b> code</dt> 
<dd>Set the localization to the language specified by code.</dd> 
<dt><b>--max-loops</b> number</dt> 
<dd>Set the number &gt; 0 of loops for looping directives.</dd> 
<dt><b>--working-directory</b> path</dt> 
<dd>Set the working directory for the whole execution.</dd> 
<dt><b>--call-property</b> value</dt> 
<dd>Pass a property as key=value<b> parameter into the application</b> <b>to be used within the session.</b></dd> 
<dt><b>--properties-file</b> value</dt> 
<dd>Pass a properties file to the application to be used within the session.</dd> 
<dt><b>--generate-completion</b> shell</dt> 
<dd>Generate a completion script for arara.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Show a help message and exit.</dd>
</dl> <h2>BUGS</h2>
<p>Issue tracker at <a href="https://gitlab.com/islandoftex/arara/-/issues">https://gitlab.com/islandoftex/arara/-/issues</a>.</p>

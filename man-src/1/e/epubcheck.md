---
title: "epubcheck(1)"
name: "epubcheck"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epubcheck/"
description: "epubcheck – Validation tool for EPUB"
---

<p>epubcheck – Validation tool for EPUB</p> <h2>SYNOPSIS</h2>
<pre><code>epubcheck file.epub</code></pre><h2>DESCRIPTION</h2>
<p>All detected errors are simply printed to stderr</p>
<p>EPUBCheck v4.1.0</p>
<p>When running this tool, the first argument should be the name (with the path) of the file to check.</p>
<p>To specify a validation profile (to run checks against a specific EPUB 3 profile or extension specification), use the <b>-profile</b> option:</p>
<p>Validation profiles supported:</p>
<p><b>--profile</b> default // the default validation profile</p>
<p><b>--profile</b> dict // validates against the EPUB Dictionaries and Glossaries specification</p>
<p><b>--profile</b> edupub // validates against the EDUPUB Profile</p>
<p><b>--profile</b> idx // validates against the EPUB Indexes specification</p>
<p><b>--profile</b> preview // validates against the EPUB Previews specification</p>
<p>If checking a non-epub file, the epub version of the file must be specified using <b>-v</b> and the type of the file using <b>-mode</b>. The default version is: 3.0.</p>
<p>Modes and versions supported:</p>
<p><b>--mode</b> opf <b>-v</b> 2.0</p>
<p><b>--mode</b> opf <b>-v</b> 3.0</p>
<p><b>--mode</b> xhtml <b>-v</b> 2.0</p>
<p><b>--mode</b> xhtml <b>-v</b> 3.0</p>
<p><b>--mode</b> svg <b>-v</b> 2.0</p>
<p><b>--mode</b> svg <b>-v</b> 3.0</p>
<p><b>--mode</b> nav <b>-v</b> 3.0</p>
<p><b>--mode</b> mo <b>-v</b> 3.0 // for Media Overlays validation</p>
<p><b>--mode</b> exp // for expanded EPUB archives</p>
<p>This tool also accepts the following options:</p>
<p><b>--save</b> = saves the epub created from the expanded epub</p>
<p><b>--out</b> &lt;file&gt; = output an assessment XML document file (use - to output to console)</p>
<p><b>--xmp</b> &lt;file&gt; = output an assessment XMP document file (use - to output to console)</p>
<p><b>--json</b> &lt;file&gt; = output an assessment JSON document file (use - to output to console)</p>
<p><b>-m</b> &lt;file&gt; = same as <b>--mode</b></p>
<p><b>-p</b> &lt;profile&gt; = same as <b>--profile</b></p>
<p><b>-o</b> &lt;file&gt; = same as <b>--out</b></p>
<p><b>-x</b> &lt;file&gt; = same as <b>--xmp</b></p>
<p><b>-j</b> &lt;file&gt; = same as <b>--json</b></p>
<p><b>--failonwarnings[</b>+|-] = By default, the tool returns a 1 if errors are found in the file or 0 if no errors are found. Using <b>--failonwarnings</b> will cause the process to exit with a status of</p>
<dl> 
 
<dd>1 if either warnings or errors are present and 0 only when there are no errors or warnings.</dd>
</dl>
<p><b>-q</b>, <b>--quiet</b> = no message on console, except errors, only in the output</p>
<p><b>-f</b>, <b>--fatal</b> = include only fatal errors in the output</p>
<p><b>-e</b>, <b>--error</b> = include only error and fatal severity messages in ouput</p>
<p><b>-w</b>, <b>--warn</b> = include fatal, error, and warn severity messages in output</p>
<p><b>-u</b>, <b>--usage</b> = include ePub feature usage information in output</p>
<dl> 
 
<dd>(default is OFF); if enabled, usage information will always be included in the output file</dd>
</dl>
<p><b>--locale</b> &lt;locale&gt; = output localized messages according to the provided IETF BCP 47 language tag string.</p>
<p><b>-l</b>, <b>--listChecks</b> [&lt;file&gt;] = list message ids and severity levels to the custom message file named &lt;file&gt;</p>
<dl> 
 
<dd>or the console</dd>
</dl>
<p><b>-c</b>, <b>--customMessages</b> [&lt;file&gt;] = override message severity levels as defined in the custom message file named &lt;file&gt;</p>
<p><b>--version</b> = displays the EPUBCheck version</p>
<p><b>-h</b>, -? or <b>--help</b> = displays this help message</p>
<p>epubcheck completed</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Peter Sorotokin</dd> 
<dt>•</dt> 
<dd>Garth Conboy</dd> 
<dt>•</dt> 
<dd>Markus Gylling</dd> 
<dt>•</dt> 
<dd>Piotr Kula</dd> 
<dt>•</dt> 
<dd>Paul Norton</dd> 
<dt>•</dt> 
<dd>Jessica Hekman</dd> 
<dt>•</dt> 
<dd>George Bina</dd> 
<dt>•</dt> 
<dd>Bogdan Iordache</dd> 
<dt>•</dt> 
<dd>Ionut-Maxim Margelatu</dd> 
<dt>•</dt> 
<dd>Romain Deltour <p>Most of the EpubCheck functionality comes from the schema validation tool Jing and schemas that were developed by IDPF and DAISY. Initial EpubCheck development was largely done at Adobe Systems.</p> <p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p> </dd>
</dl>

---
title: "configFileLoad(3)"
name: "configfileload"
section: "3"
letter: "c"
url: "/docs/linux/man/3-configfileload/"
description: "configFileLoad – parse a configuration file"
---

<p>configFileLoad – parse a configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;your-opts.h&gt;
cc [...] -o outfile infile.c -lopts [...]
const tOptionValue * configFileLoad(char const * fname);</code></pre><h2>DESCRIPTION</h2>
<p>This routine will load a named configuration file and parse the text as a hierarchically valued option. The option descriptor created from an option definition file is not used via this interface. The returned value is &quot;named&quot; with the input file name and is of type &quot;<b>OPARG_TYPE_HIERARCHY</b>&quot;. It may be used in calls to <b>optionGetValue()</b>, <b>optionNextValue()</b> and <b>optionUnloadNested()</b>.</p>
<dl> 
<dt><i>fname</i></dt> 
<dd>the file to load  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>An allocated, compound value structure</p>
 <h2>ERRORS</h2>
<p>If the file cannot be loaded or processed, <b>NULL</b> is returned and <b>errno</b> is set. It may be set by a call to either <b><a href="/docs/linux/man/2-open/">open</a>(2)</b> <b><a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b> or other file system calls, or it may be:</p>

<p><b>ENOENT</b> - the file was not found.</p>
<p><b>ENOMSG</b> - the file was empty.</p>
<p><b>EINVAL</b> - the file contents are invalid -- not properly formed.</p>
<p><b>ENOMEM</b> - not enough memory to allocate the needed structures. @end itemize</p> <h2>SEE ALSO</h2>
<p>The <i>info</i> documentation for the -l<i>opts</i> library. <br/> <a href="/docs/linux/man/3-ao_string_tokenize/">ao_string_tokenize</a>(3), <a href="/docs/linux/man/3-optionfileload/">optionFileLoad</a>(3), <a href="/docs/linux/man/3-optionfindnextvalue/">optionFindNextValue</a>(3), <a href="/docs/linux/man/3-optionfindvalue/">optionFindValue</a>(3), <a href="/docs/linux/man/3-optionfree/">optionFree</a>(3), <a href="/docs/linux/man/3-optiongetvalue/">optionGetValue</a>(3), <a href="/docs/linux/man/3-optionloadline/">optionLoadLine</a>(3), <a href="/docs/linux/man/3-optionmemberlist/">optionMemberList</a>(3), <a href="/docs/linux/man/3-optionnextvalue/">optionNextValue</a>(3), <a href="/docs/linux/man/3-optiononlyusage/">optionOnlyUsage</a>(3), optionPrintVersion(3), optionPrintVersionAndReturn(3), <a href="/docs/linux/man/3-optionprocess/">optionProcess</a>(3), <a href="/docs/linux/man/3-optionrestore/">optionRestore</a>(3), <a href="/docs/linux/man/3-optionsavefile/">optionSaveFile</a>(3), <a href="/docs/linux/man/3-optionsavestate/">optionSaveState</a>(3), <a href="/docs/linux/man/3-optionunloadnested/">optionUnloadNested</a>(3), <a href="/docs/linux/man/3-optionversion/">optionVersion</a>(3), <a href="/docs/linux/man/3-strequate/">strequate</a>(3), <a href="/docs/linux/man/3-streqvcmp/">streqvcmp</a>(3), <a href="/docs/linux/man/3-streqvmap/">streqvmap</a>(3), <a href="/docs/linux/man/3-strneqvcmp/">strneqvcmp</a>(3), <a href="/docs/linux/man/3-strtransform/">strtransform</a>(3),</p>

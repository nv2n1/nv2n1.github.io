---
title: "optiongetvalue(3)"
name: "optiongetvalue"
section: "3"
letter: "o"
url: "/docs/linux/man/3-optiongetvalue/"
description: "optionGetValue – get a specific value from a hierarcical list"
---

<p>optionGetValue – get a specific value from a hierarcical list</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;your-opts.h&gt;
cc [...] -o outfile infile.c -lopts [...]
const tOptionValue * optionGetValue(const tOptionValue * pOptValue, char const * valueName);</code></pre><h2>DESCRIPTION</h2>
<p>This routine will find an entry in a nested value option or configurable. If &quot;valueName&quot; is NULL, then the first entry is returned. Otherwise, the first entry with a name that exactly matches the argument will be returned. If there is no matching value, NULL is returned and errno is set to ENOENT. If the provided option value is not a hierarchical value, NULL is also returned and errno is set to EINVAL.</p>
<dl> 
<dt><i>pOptValue</i></dt> 
<dd>a hierarchcal value</dd> 
<dt><i>valueName</i></dt> 
<dd>name of value to get  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>a compound value structure</p>
 <h2>ERRORS</h2>
<p>The returned result is NULL and errno is set:</p>

<p><b>EINVAL</b> - the <b>pOptValue</b> does not point to a valid hierarchical option value.</p>
<p><b>ENOENT</b> - no entry matched the given name. @end itemize</p> <h2>SEE ALSO</h2>
<p>The <i>info</i> documentation for the -l<i>opts</i> library. <br/> <a href="/docs/linux/man/3-ao_string_tokenize/">ao_string_tokenize</a>(3), configFileLoad(3), <a href="/docs/linux/man/3-optionfileload/">optionFileLoad</a>(3), <a href="/docs/linux/man/3-optionfindnextvalue/">optionFindNextValue</a>(3), <a href="/docs/linux/man/3-optionfindvalue/">optionFindValue</a>(3), <a href="/docs/linux/man/3-optionfree/">optionFree</a>(3), <a href="/docs/linux/man/3-optionloadline/">optionLoadLine</a>(3), <a href="/docs/linux/man/3-optionmemberlist/">optionMemberList</a>(3), <a href="/docs/linux/man/3-optionnextvalue/">optionNextValue</a>(3), <a href="/docs/linux/man/3-optiononlyusage/">optionOnlyUsage</a>(3), optionPrintVersion(3), optionPrintVersionAndReturn(3), <a href="/docs/linux/man/3-optionprocess/">optionProcess</a>(3), <a href="/docs/linux/man/3-optionrestore/">optionRestore</a>(3), <a href="/docs/linux/man/3-optionsavefile/">optionSaveFile</a>(3), <a href="/docs/linux/man/3-optionsavestate/">optionSaveState</a>(3), <a href="/docs/linux/man/3-optionunloadnested/">optionUnloadNested</a>(3), <a href="/docs/linux/man/3-optionversion/">optionVersion</a>(3), <a href="/docs/linux/man/3-strequate/">strequate</a>(3), <a href="/docs/linux/man/3-streqvcmp/">streqvcmp</a>(3), <a href="/docs/linux/man/3-streqvmap/">streqvmap</a>(3), <a href="/docs/linux/man/3-strneqvcmp/">strneqvcmp</a>(3), <a href="/docs/linux/man/3-strtransform/">strtransform</a>(3),</p>

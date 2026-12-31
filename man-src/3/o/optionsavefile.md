---
title: "optionsavefile(3)"
name: "optionsavefile"
section: "3"
letter: "o"
url: "/docs/linux/man/3-optionsavefile/"
description: "optionSaveFile – saves the option state to a file"
---

<p>optionSaveFile – saves the option state to a file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;your-opts.h&gt;
cc [...] -o outfile infile.c -lopts [...]
void optionSaveFile(tOptions * opts);</code></pre><h2>DESCRIPTION</h2>
<p>This routine will save the state of option processing to a file. The name of that file can be specified with the argument to the <b>--save-opts</b> option, or by appending the <b>rcfile</b> attribute to the last <b>homerc</b> attribute. If no <b>rcfile</b> attribute was specified, it will default to <b>.</b><i>programname</i><b>rc</b><i>. If you wish to specify another</i> <i>file, you should invoke the </i><b>SET_OPT_SAVE_OPTS(</b><i>filename</i><b>)</b><i> macro.</i></p>
<p>The recommend usage is as follows:</p>
<pre>    optionProcess(&amp;progOptions, argc, argv);
    if (i_want_a_non_standard_place_for_this)
    SET_OPT_SAVE_OPTS(&quot;myfilename&quot;);
    optionSaveFile(&amp;progOptions);</pre>
<dl> 
<dt><i>opts</i></dt> 
<dd>program options descriptor  </dd>
</dl> <h2>ERRORS</h2>
<p>If no <b>homerc</b> file was specified, this routine will silently return and do nothing. If the output file cannot be created or updated, a message will be printed to <b>stderr</b> and the routine will return.</p> <h2>SEE ALSO</h2>
<p>The <i>info</i> documentation for the -l<i>opts</i> library. <br/> <a href="/docs/linux/man/3-ao_string_tokenize/">ao_string_tokenize</a>(3), configFileLoad(3), <a href="/docs/linux/man/3-optionfileload/">optionFileLoad</a>(3), <a href="/docs/linux/man/3-optionfindnextvalue/">optionFindNextValue</a>(3), <a href="/docs/linux/man/3-optionfindvalue/">optionFindValue</a>(3), <a href="/docs/linux/man/3-optionfree/">optionFree</a>(3), <a href="/docs/linux/man/3-optiongetvalue/">optionGetValue</a>(3), <a href="/docs/linux/man/3-optionloadline/">optionLoadLine</a>(3), <a href="/docs/linux/man/3-optionmemberlist/">optionMemberList</a>(3), <a href="/docs/linux/man/3-optionnextvalue/">optionNextValue</a>(3), <a href="/docs/linux/man/3-optiononlyusage/">optionOnlyUsage</a>(3), optionPrintVersion(3), optionPrintVersionAndReturn(3), <a href="/docs/linux/man/3-optionprocess/">optionProcess</a>(3), <a href="/docs/linux/man/3-optionrestore/">optionRestore</a>(3), <a href="/docs/linux/man/3-optionsavestate/">optionSaveState</a>(3), <a href="/docs/linux/man/3-optionunloadnested/">optionUnloadNested</a>(3), <a href="/docs/linux/man/3-optionversion/">optionVersion</a>(3), <a href="/docs/linux/man/3-strequate/">strequate</a>(3), <a href="/docs/linux/man/3-streqvcmp/">streqvcmp</a>(3), <a href="/docs/linux/man/3-streqvmap/">streqvmap</a>(3), <a href="/docs/linux/man/3-strneqvcmp/">strneqvcmp</a>(3), <a href="/docs/linux/man/3-strtransform/">strtransform</a>(3),</p>

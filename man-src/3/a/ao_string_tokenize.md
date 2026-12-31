---

title: "ao_string_tokenize(3)"
name: "ao_string_tokenize"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ao_string_tokenize/"
description: "ao_string_tokenize – tokenize an input string"
---

<p>ao_string_tokenize – tokenize an input string</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;your-opts.h&gt;
cc [...] -o outfile infile.c -lopts [...]
token_list_t * ao_string_tokenize(char const * string);</code></pre><h2>DESCRIPTION</h2>
<p>This function will convert one input string into a list of strings. The list of strings is derived by separating the input based on white space separation. However, if the input contains either single or double quote characters, then the text after that character up to a matching quote will become the string in the list.</p>
<p>The returned pointer should be deallocated with <b>free(3C)</b> when are done using the data. The data are placed in a single block of allocated memory. Do not deallocate individual token/strings.</p>
<p>The structure pointed to will contain at least these two fields:</p>
<p><i>tkn_ct</i> The number of tokens found in the input string.</p>
<p><i>tok_list</i> An array of <b>tkn_ct + 1</b> pointers to substring tokens, with the last pointer set to NULL.</p>
<p>There are two types of quoted strings: single quoted (<b>'</b>) and double quoted (<b>&quot;</b>). Singly quoted strings are fairly raw in that escape characters (<b>\</b>) are simply another character, except when preceding the following characters:</p>
<pre>    <b>\</b>  double backslashes reduce to one
    <b>'</b>   incorporates the single quote into the string
    <b>0fP  suppresses both the backslash and newline character</b></pre>
<p>Double quote strings are formed according to the rules of string constants in ANSI-C programs.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>string to be tokenized  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>pointer to a structure that lists each token</p>
 <h2>ERRORS</h2>
<p>NULL is returned and <b>errno</b> will be set to indicate the problem:</p>

<p><b>EINVAL</b> - There was an unterminated quoted string.</p>
<p><b>ENOENT</b> - The input string was empty.</p>
<p><b>ENOMEM</b> - There is not enough memory. @end itemize</p>
 <h2>EXAMPLES</h2>
<pre>

    #include &lt;stdlib.h&gt;
    int ix;
    token_list_t * ptl = ao_string_tokenize(some_string)
    for (ix = 0; ix &lt; ptl-&gt;tkn_ct; ix++)
    do_something_with_tkn(ptl-&gt;tkn_list[ix]);
    free(ptl);</pre>
<p>Note that everything is freed with the one call to <b>free(3C)</b>. <br/> <br/>
</p> <h2>SEE ALSO</h2>
<p>The <i>info</i> documentation for the -l<i>opts</i> library. <br/> configFileLoad(3), <a href="/docs/linux/man/3-optionfileload/">optionFileLoad</a>(3), <a href="/docs/linux/man/3-optionfindnextvalue/">optionFindNextValue</a>(3), <a href="/docs/linux/man/3-optionfindvalue/">optionFindValue</a>(3), <a href="/docs/linux/man/3-optionfree/">optionFree</a>(3), <a href="/docs/linux/man/3-optiongetvalue/">optionGetValue</a>(3), <a href="/docs/linux/man/3-optionloadline/">optionLoadLine</a>(3), <a href="/docs/linux/man/3-optionmemberlist/">optionMemberList</a>(3), <a href="/docs/linux/man/3-optionnextvalue/">optionNextValue</a>(3), <a href="/docs/linux/man/3-optiononlyusage/">optionOnlyUsage</a>(3), optionPrintVersion(3), optionPrintVersionAndReturn(3), <a href="/docs/linux/man/3-optionprocess/">optionProcess</a>(3), <a href="/docs/linux/man/3-optionrestore/">optionRestore</a>(3), <a href="/docs/linux/man/3-optionsavefile/">optionSaveFile</a>(3), <a href="/docs/linux/man/3-optionsavestate/">optionSaveState</a>(3), <a href="/docs/linux/man/3-optionunloadnested/">optionUnloadNested</a>(3), <a href="/docs/linux/man/3-optionversion/">optionVersion</a>(3), <a href="/docs/linux/man/3-strequate/">strequate</a>(3), <a href="/docs/linux/man/3-streqvcmp/">streqvcmp</a>(3), <a href="/docs/linux/man/3-streqvmap/">streqvmap</a>(3), <a href="/docs/linux/man/3-strneqvcmp/">strneqvcmp</a>(3), <a href="/docs/linux/man/3-strtransform/">strtransform</a>(3),</p>

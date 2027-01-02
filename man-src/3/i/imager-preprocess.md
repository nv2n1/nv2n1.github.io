---
title: "Imager::Preprocess(3)"
name: "imager-preprocess"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-preprocess/"
description: "Imager::Preprocess – simple preprocessor for handling multiple sample sizes"
---

<p>Imager::Preprocess – simple preprocessor for handling multiple sample sizes</p> <h2>SYNOPSIS</h2>
<pre><code>  /* in the source: */
  #code condition true to work with 8-bit samples
  ... code using preprocessor types/values ...
  #/code
  # process and make #line directives
  perl -MImager::Preprocess -epreprocess foo.im foo.c
  # process and no #line directives
  perl -MImager::Preprocess -epreprocess -l foo.im foo.c</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple preprocessor that aims to reduce duplication of source code when implementing an algorithm both for 8-bit samples and double samples in Imager.</p>
<p>Imager's &quot;Makefile.PL&quot; currently scans the <i>MANIFEST</i> for <i>.im</i> files and adds Makefile files to convert these to <i>.c</i> files.</p>
<p>The beginning of a sample-independent section of code is preceded by:</p>

<pre>  #code expression
</pre>
<p>where <i>expression</i> should return true if processing should be done at 8-bits/sample.</p>
<p>You can also use a #code block around a function definition to produce 8-bit and double sample versions of a function. In this case #code has no expression and you will need to use <b>IM_SUFFIX()</b> to produce different function names.</p>
<p>The end of a sample-independent section of code is terminated by:</p>

<pre>  #/code
</pre>
<p>#code sections cannot be nested.</p>
<p>#/code without a starting #code is an error.</p>
<p>You can also define extra sample-size dependent macros with &quot;#!define&quot;:</p>

<p>&quot;#define&quot; <i>common-name</i> <i>eight-bit-name</i> <i>floating-point-name</i></p>
<p>The following types and values are defined in a #code section:</p>
<ul> <li>IM_GPIX(&quot;im&quot;, &quot;x&quot;, &quot;y&quot;, &amp;col)</li> <li>IM_GLIN(&quot;im&quot;, &quot;l&quot;, &quot;r&quot;, &quot;y&quot;, &quot;colors&quot;)</li> <li>IM_PPIX(&quot;im&quot;, &quot;x&quot;, &quot;y&quot;, &amp;col)</li> <li>IM_PLIN(&quot;im&quot;, &quot;x&quot;, &quot;y&quot;, &quot;colors&quot;)</li> <li>IM_GSAMP(&quot;im&quot;, &quot;l&quot;, &quot;r&quot;, &quot;y&quot;, &quot;samples&quot;, &quot;chans&quot;, &quot;chan_count&quot;) <p>These correspond to the appropriate image function, eg. <b>IM_GPIX()</b> becomes <b>i_gpix()</b> or <b>i_gpixf()</b> as appropriate.</p> </li> <li>IM_ADAPT_COLORS(&quot;dest_channels&quot;, &quot;src_channels&quot;, &quot;colors&quot;, &quot;count&quot;) <p>Call <b>i_adapt_colors()</b> or <b>i_adapt_fcolors()</b>.</p> </li> <li>IM_FILL_COMBINE(&quot;fill&quot;) - retrieve the combine function from a fill object.</li> <li>IM_FILL_FILLER(&quot;fill&quot;) - retrieve the fill_with_* function from a fill object.</li> <li>IM_ABS(sample) - calculate the absolute value of an IM_WORK_T value.</li> <li>IM_SAMPLE_MAX - maximum value for a sample</li> <li>IM_SAMPLE_MAX2 - maximum value for a sample, squared</li> <li>IM_SAMPLE_T - type of a sample (i_sample_t or i_fsample_t)</li> <li>IM_COLOR - color type, either i_color or i_fcolor.</li> <li>IM_WORK_T - working sample type, either int or double.</li> <li>IM_Sf - format string for the sample type, &quot;%d&quot; or &quot;%f&quot;.</li> <li>IM_Wf - format string for the work type, &quot;%d&quot; or &quot;%f&quot;.</li> <li>IM_SUFFIX(identifier) - adds _8 or _double onto the end of identifier.</li> <li>IM_EIGHT_BIT - this is a macro defined only in 8-bit/sample code.</li>
</ul>
<p>Other types, functions and values may be added in the future.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>

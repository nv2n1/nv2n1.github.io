---
title: "mm_tic(3)"
name: "mm_tic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mm_tic/"
description: "mm_tic – Start an iteration of profiling mm_toc - Add a point of measure to an iteration"
---

<p>mm_tic – Start an iteration of profiling <br/> mm_toc - Add a point of measure to an iteration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mmprofile.h&gt;
void mm_tic();
void mm_toc();
void mm_toc_label(const char* label);</code></pre><p>Link with -lmmlib</p><h2>DESCRIPTION</h2>
<p><b>mm_tic</b>() starts an iteration of profiling. It updates the timing statistics with the previous data if applicable and reset the metadata for a new timing iteration. Finally it measures the timestamp of the iteration start.</p>
<p><b>mm_toc</b>() Add simply a new point of measure to the current iteration of profiling. If the maximum number of point of measure per iteration has been reached, then the new point will silently be ignored.</p>
<p><b>mm_toc_label</b>() is the same as <b>mm_toc</b>() excepting it provides a way to label the meansure point. Beware than only the first occurrence of a label associated with a measure point will be retained. Any subsequent call to <b>mm_toc_label</b>() at the same measure point will be the same as calling <b>mm_toc</b>().</p>
<p>Care must be taken if a precision of few microseconds or less is desired with <b>mm_toc_label</b>(). The label copy has indeed overhead. However this overhead has influence only on the iteration that will actually copy the label string, thus will affect only the current and max timing measures. The influence on the mean will be negligible if the number of iterations is large enough. Therefore results must be interpreted in the light of this short coming.</p>
<p>The way the time is measured depends on the type of timer set by the <b>mm_profile_reset</b>(3) function.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mm_profile_reset</b>(3), <b>mm_profile_print</b>(3)</p>

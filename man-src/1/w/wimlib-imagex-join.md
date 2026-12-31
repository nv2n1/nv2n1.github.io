---

title: "wimlib-imagex-join(1)"
name: "wimlib-imagex-join"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-join/"
description: "wimjoin- Join a split WIM into a standalone WIM"
---

<p>wimjoin- Join a split WIM into a standalone WIM</p> <h2>SYNOPSIS</h2>
<pre><code>wimjoin [OPTION...] OUT_WIMFILE SPLIT_WIM_PART...</code></pre><h2>DESCRIPTION</h2>
<p><b>wimjoin</b>, or equivalently <b>wimlib-imagex join</b>, joins the <i>SPLIT_WIM_PARTs</i> into a standalone (one-part) WIM <i>OUT_WIMFILE</i>. All parts of the split WIM must be specified; you probably want to do so using a shell wildcard.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>When reading each <i>SPLIT_WIM_PART</i>, verify its integrity if it contains extra integrity information. In addition, include extra integrity information in <i>OUT_WIMFILE</i>, even if the split WIM parts did not contain this information.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in <i>OUT_WIMFILE</i>, i.e. like <b>--check</b> but don't also verify the split WIM parts beforehand.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Join a split WIM, with the parts named `windows*.swm' where the * is anything (usually the number of the part, except for the first part which may have no number), and write the joined WIM to the file `windows.wim'.</p> <p>wimjoin windows.wim windows*.swm</p> <h2>NOTES</h2>
<p>Both non-pipable and pipable split WIMs may be joined.</p>
<p><b>wimjoin</b> is roughly equivalent to:</p> <p><b>wimexport</b> <i>SWM_PART_1</i> --ref=&quot;<i>SWM_GLOB</i>&quot; all <i>OUT_WIMFILE</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimexport</b>(1) <b>wimsplit</b>(1)</p>

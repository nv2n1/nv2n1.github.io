---

title: "wimlib-imagex-split(1)"
name: "wimlib-imagex-split"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wimlib-imagex-split/"
description: "wimsplit – Split a WIM archive into multiple parts"
---

<p>wimsplit – Split a WIM archive into multiple parts</p> <h2>SYNOPSIS</h2>
<pre><code>wimsplit WIMFILE SPLIT_WIM_PART_1 PART_SIZE [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>wimsplit</b>, or equivalently <b>wimlib-imagex split</b>, splits <i>WIMFILE</i> into parts with size at most <i>PART_SIZE</i> mebibytes (power-of-2 megabytes), with the first part having the name <i>SPLIT_WIM_PART_1</i> and the other parts having names numbered in order of the parts.</p>
<p><b>wimsplit</b> can split both non-pipable and pipable WIMs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>Before splitting the WIM, verify its integrity if it contains extra integrity information. Also include extra integrity information in each split WIM part, even if <i>WIMFILE</i> did not contain it.</dd> 
<dt><b>--include-integrity</b></dt> 
<dd>Include extra integrity information in each split WIM part, i.e. like <b>--check</b> but don't also verify <i>WIMFILE</i> beforehand.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Splits the WIM 'windows.wim' into 'windows.swm', 'windows2.swm', 'windows3.swm', etc. where each part is at most 100 MiB:</p> <p>wimsplit windows.wim windows.swm 100</p> <h2>LIMITATIONS</h2>
<p>It is possible for the size of the parts to exceed the <i>PART_SIZE</i> given. This is impossible to avoid because the WIM file format provides no way to divide a single file resource among multiple split WIM parts. So if you, for example, have a file inside the WIM that is 100 MiB compressed, then the split WIM will have at least one part that is 100 MiB in size to contain that file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wimlib-imagex/">wimlib-imagex</a></b>(1) <b>wimjoin</b>(1)</p>

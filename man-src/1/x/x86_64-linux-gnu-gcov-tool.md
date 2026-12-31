---

title: "x86_64-linux-gnu-gcov-tool(1)"
name: "x86_64-linux-gnu-gcov-tool"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-gcov-tool/"
description: "gcov-tool – offline gcda profile processing tool"
---

<p>gcov-tool – offline gcda profile processing tool</p> <h2>SYNOPSIS</h2>
<p>gcov-tool [-v|--version] [-h|--help]</p><p>gcov-tool merge [merge-options] directory1 directory2 [-o|--output directory] [-v|--verbose] [-w|--weight w1,w2]</p><p>gcov-tool merge-stream [merge-stream-options] [file] [-v|--verbose] [-w|--weight w1,w2]</p><p>gcov-tool rewrite [rewrite-options] directory [-n|--normalize long_long_value] [-o|--output directory] [-s|--scale float_or_simple-frac_value] [-v|--verbose]</p><p>gcov-tool overlap [overlap-options] directory1 directory2 [-f|--function] [-F|--fullname] [-h|--hotonly] [-o|--object] [-t|--hot_threshold] float [-v|--verbose]</p><h2>DESCRIPTION</h2>
<p><b>gcov-tool</b> is an offline tool to process gcc's gcda profile files.</p>
<p>Current gcov-tool supports the following functionalities:</p>
<ul> <li>merge two sets of profiles with weights.</li> <li>read a stream of profiles with associated filenames and merge it with a set of profiles with weights.</li> <li>read one set of profile and rewrite profile contents. One can scale or normalize the count values.</li>
</ul>
<p>Examples of the use cases for this tool are:</p>
<ul> <li>Collect the profiles for different set of inputs, and use this tool to merge them. One can specify the weight to factor in the relative importance of each input.</li> <li>Collect profiles from target systems without a filesystem (freestanding environments). Merge the collected profiles with associated profiles present on the host system. One can specify the weight to factor in the relative importance of each input.</li> <li>Rewrite the profile after removing a subset of the gcda files, while maintaining the consistency of the summary and the histogram.</li> <li>It can also be used to debug or libgcov code as the tools shares the majority code as the runtime library.</li>
</ul>
<p>Note that for the merging operation, this profile generated offline may contain slight different values from the online merged profile. Here are a list of typical differences:</p>
<ul> <li>histogram difference: This offline tool recomputes the histogram after merging the counters. The resulting histogram, therefore, is precise. The online merging does not have this capability -- the histogram is merged from two histograms and the result is an approximation.</li> <li>summary checksum difference: Summary checksum uses a CRC32 operation. The value depends on the link list order of gcov-info objects. This order is different in gcov-tool from that in the online merge. It's expected to have different summary checksums. It does not really matter as the compiler does not use this checksum anywhere.</li> <li>value profile counter values difference: Some counter values for value profile are runtime dependent, like heap addresses. It's normal to see some difference in these kind of counters.</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>Display help about using <b>gcov-tool</b> (on the standard output), and exit without doing any further processing.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display the <b>gcov-tool</b> version number (on the standard output), and exit without doing any further processing.</dd> 
<dt><b>merge</b></dt> 
<dd>Merge two profile directories.</dd>
</dl> <dl> 
<dt><b>-o</b> <i>directory</i></dt> 
 
<dt><b>--output</b> <i>directory</i></dt> 
<dd>Set the output profile directory. Default output directory name is <i>merged_profile</i>.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Set the verbose mode.</dd> 
<dt><b>-w</b> <i>w1</i><b>,</b><i>w2</i></dt> 
 
<dt><b>--weight</b> <i>w1</i><b>,</b><i>w2</i></dt> 
<dd>Set the merge weights of the <i>directory1</i> and <i>directory2</i>, respectively. The default weights are 1 for both.</dd>
</dl> 
<dl> 
<dt><b>merge-stream</b></dt> 
<dd>Collect profiles with associated filenames from a <i>gcfn</i> and <i>gcda</i> data stream. Read the stream from the file specified by <i>file</i> or from <i>stdin</i>. Merge the profiles with associated profiles in the host filesystem. Apply the optional weights while merging profiles. <p>For the generation of a <i>gcfn</i> and <i>gcda</i> data stream on the target system, please have a look at the &quot;__gcov_filename_to_gcfn()&quot; and &quot;__gcov_info_to_gcda()&quot; functions declared in &quot;#include &lt;gcov.h&gt;&quot;.</p> </dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Set the verbose mode.</dd> 
<dt><b>-w</b> <i>w1</i><b>,</b><i>w2</i></dt> 
 
<dt><b>--weight</b> <i>w1</i><b>,</b><i>w2</i></dt> 
<dd>Set the merge weights of the profiles from the <i>gcfn</i> and <i>gcda</i> data stream and the associated profiles in the host filesystem, respectively. The default weights are 1 for both.</dd>
</dl> 
<dl> 
<dt><b>rewrite</b></dt> 
<dd>Read the specified profile directory and rewrite to a new directory.</dd>
</dl> <dl> 
<dt><b>-n</b> <i>long_long_value</i></dt> 
 
<dt><b>--normalize &lt;long_long_value&gt;</b></dt> 
<dd>Normalize the profile. The specified value is the max counter value in the new profile.</dd> 
<dt><b>-o</b> <i>directory</i></dt> 
 
<dt><b>--output</b> <i>directory</i></dt> 
<dd>Set the output profile directory. Default output name is <i>rewrite_profile</i>.</dd> 
<dt><b>-s</b> <i>float_or_simple-frac_value</i></dt> 
 
<dt><b>--scale</b> <i>float_or_simple-frac_value</i></dt> 
<dd>Scale the profile counters. The specified value can be in floating point value, or simple fraction value form, such 1, 2, 2/3, and 5/3.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Set the verbose mode.</dd>
</dl> 
<dl> 
<dt><b>overlap</b></dt> 
<dd>Compute the overlap score between the two specified profile directories. The overlap score is computed based on the arc profiles. It is defined as the sum of min (p1_counter[i] / p1_sum_all, p2_counter[i] / p2_sum_all), for all arc counter i, where p1_counter[i] and p2_counter[i] are two matched counters and p1_sum_all and p2_sum_all are the sum of counter values in profile 1 and profile 2, respectively.</dd>
</dl> <dl> 
<dt><b>-f</b></dt> 
 
<dt><b>--function</b></dt> 
<dd>Print function level overlap score.</dd> 
<dt><b>-F</b></dt> 
 
<dt><b>--fullname</b></dt> 
<dd>Print full gcda filename.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--hotonly</b></dt> 
<dd>Only print info for hot objects/functions.</dd> 
<dt><b>-o</b></dt> 
 
<dt><b>--object</b></dt> 
<dd>Print object level overlap score.</dd> 
<dt><b>-t</b> <i>float</i></dt> 
 
<dt><b>--hot_threshold &lt;float&gt;</b></dt> 
<dd>Set the threshold for hot counter value.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Set the verbose mode.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-gpl/">gpl</a></b>(7), <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7), <b><a href="/docs/linux/man/7-fsf-funding/">fsf-funding</a></b>(7), <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-gcov/">gcov</a></b>(1) and the Info entry for <i>gcc</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2025 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with the Invariant Sections being &quot;GNU General Public License&quot; and &quot;Funding Free Software&quot;, the Front-Cover texts being (a) (see below), and with the Back-Cover Texts being (b) (see below). A copy of the license is included in the <b><a href="/docs/linux/man/7-gfdl/">gfdl</a></b>(7) man page.</p>
<p>(a) The FSF's Front-Cover Text is:</p>

<pre>     A GNU Manual
</pre>
<p>(b) The FSF's Back-Cover Text is:</p>

<pre>     You have freedom to copy and modify this GNU Manual, like GNU
     software.  Copies published by the Free Software Foundation raise
     funds for GNU development.
</pre>

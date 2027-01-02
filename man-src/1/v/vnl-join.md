---
title: "vnl-join(1)"
name: "vnl-join"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-join/"
description: "vnl-join – joins log files on a particular field"
---

<p>vnl-join – joins log files on a particular field</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat a.vnl
 # a b
 AA 11
 bb 12
 CC 13
 dd 14
 dd 123
 $ cat b.vnl
 # a c
 aa 1
 cc 3
 bb 4
 ee 5
 - 23
 Try to join unsorted data on field 'a':
 $ vnl-join -j a a.vnl b.vnl
 # a b c
 join: /dev/fd/5:3: is not sorted: CC 13
 join: /dev/fd/6:3: is not sorted: bb 4
 Sort the data, and join on 'a':
 $ vnl-join --vnl-sort - -j a a.vnl b.vnl | vnl-align
 # a  b c
 bb  12 4
 Sort the data, and join on 'a', ignoring case:
 $ vnl-join -i --vnl-sort - -j a a.vnl b.vnl | vnl-align
 # a b c
 AA 11 1
 bb 12 4
 CC 13 3
 Sort the data, and join on 'a'. Also print the unmatched lines from both files:
 $ vnl-join -a1 -a2 --vnl-sort - -j a a.vnl b.vnl | vnl-align
 # a  b   c
 -   -   23
 AA   11 -
 CC   13 -
 aa  -    1
 bb   12  4
 cc  -    3
 dd  123 -
 dd   14 -
 ee  -    5
 Sort the data, and join on 'a'. Print the unmatched lines from both files,
 Output ONLY column 'c' from the 2nd input:
 $ vnl-join -a1 -a2 -o 2.c --vnl-sort - -j a a.vnl b.vnl | vnl-align
 # c
 23
 -
 -
  1
  4
  3
 -
 -
  5</code></pre><h2>DESCRIPTION</h2>
<pre>  Usage: vnl-join [join options]
                  [--vnl-sort -|[sdfgiMhnRrV]+]
                  [ --vnl-[pre|suf]fix[1|2] xxx    |
                    --vnl-[pre|suf]fix xxx,yyy,zzz |
                    --vnl-autoprefix               |
                    --vnl-autosuffix ]
                  logfile1 logfile2 ...
</pre>
<p>This tool joins several vnlog files on a given field. &quot;vnl-join&quot; is a wrapper around the GNU coreutils &quot;join&quot; tool. Since this is a wrapper, most commandline options and behaviors of the &quot;join&quot; tool are present; consult the <b><a href="/docs/linux/man/1-join/">join</a></b>(1) manpage for detail. The differences from GNU coreutils &quot;join&quot; are</p>
<ul> <li>The input and output to this tool are vnlog files, complete with a legend</li> <li>The columns are referenced by name, not index. So instead of saying  <pre>  join -j1
    </pre> <p>to join on the first column, you say</p>  <pre>  join -j time
    </pre> <p>to join on column &quot;time&quot;.</p> </li> <li>-1 and -2 are supported, but <i>must</i> refer to the same field. Since vnlog knows the identify of each field, it makes no sense for -1 and -2 to be different. So pass &quot;-j&quot; instead, it makes more sense in this context.</li> <li>&quot;-a-&quot; is available as a shorthand for &quot;-a1 -a2&quot;: this is a full outer join, printing unmatched records from both of the inputs. Similarly, &quot;-v-&quot; is available as a shorthand for &quot;-v1 -v2&quot;: this will output <i>only</i> the unique records in both of the inputs.</li> <li>&quot;vnl-join&quot;-specific options are available to adjust the field-naming in the output:  <pre>  --vnl-prefix1
  --vnl-suffix1
  --vnl-prefix2
  --vnl-suffix2
  --vnl-prefix
  --vnl-suffix
  --vnl-autoprefix
  --vnl-autosuffix
    </pre> <p>See &quot;Field names in the output&quot; below for details.</p> </li> <li>A &quot;vnl-join&quot;-specific option &quot;--vnl-sort&quot; is available to sort the input and/or output. See below for details.</li> <li>By default we call the &quot;join&quot; tool to do the actual work. If the underlying tool has a different name or lives in an odd path, this can be specified by passing &quot;--vnl-tool TOOL&quot;</li> <li>If no &quot;-o&quot; is given, we output the join field, the remaining fields in logfile1, the remaining fields in logfile2, .... This is what &quot;-o auto&quot; does, except we also handle empty vnlogs correctly.</li> <li>&quot;-e&quot; is not supported because vnlog uses &quot;-&quot; to represent undefined fields.</li> <li>&quot;--header&quot; is not supported because vnlog assumes a specific header structure, and &quot;vnl-join&quot; makes sure that this header is handled properly</li> <li>&quot;-t&quot; is not supported because vnlog assumes whitespace-separated fields</li> <li>&quot;--zero-terminated&quot; is not supported because vnlog assumes newline-separated records</li> <li>Rather than only 2-way joins, this tool supports N-way joins for any N &gt; 2. See below for details.</li>
</ul>
<p>Past that, everything &quot;join&quot; does is supported, so see that man page for detailed documentation. Note that all non-legend comments are stripped out, since it's not obvious where they should end up.</p> <h3>Field names in the output</h3>
<p>By default, the field names in the output match those in the input. This is what you want most of the time. It is possible, however that a column name adjustment is needed. One common use case for this is if the files being joined have identically-named columns, which would produce duplicate columns in the output. Example: we fixed a bug in a program, and want to compare the results before and after the fix. The program produces an x-y trajectory as a function of time, so both the bugged and the bug-fixed programs produce a vnlog with a legend</p>

<pre> # time x y
</pre>
<p>Joining this on &quot;time&quot; will produce a vnlog with a legend</p>

<pre> # time x y x y
</pre>
<p>which is confusing, and <i>not</i> what you want. Instead, we invoke &quot;vnl-join&quot; as</p>

<pre> vnl-join --vnl-suffix1 _buggy --vnl-suffix2 _fixed -j time buggy.vnl fixed.vnl
</pre>
<p>And in the output we get a legend</p>

<pre> # time x_buggy y_buggy x_fixed y_fixed
</pre>
<p>Much better.</p>
<p>Note that &quot;vnl-join&quot; provides several ways of specifying this. The above works <i>only</i> for 2-way joins. An alternate syntax is available for N-way joins, a comma-separated list. The same could be expressed like this:</p>

<pre> vnl-join -a- --vnl-suffix _buggy,_fixed -j time buggy.vnl fixed.vnl
</pre>
<p>Finally, if passing in structured filenames, &quot;vnl-join&quot; can infer the desired syntax from the filenames. The same as above could be expressed even simpler:</p>

<pre> vnl-join --vnl-autosuffix -j time buggy.vnl fixed.vnl
</pre>
<p>This works by looking at the set of passed in filenames, and stripping out the common leading and trailing strings.</p> <h3>Sorting of input and output</h3>
<p>The GNU coreutils &quot;join&quot; tool expects sorted columns because it can then take only a single pass through the data. If the input isn't sorted, then we can use normal shell substitutions to sort it:</p>

<pre> $ vnl-join -j key &lt;(vnl-sort -s -k key a.vnl) &lt;(vnl-sort -s -k key b.vnl)
</pre>
<p>For convenience &quot;vnl-join&quot; provides a &quot;--vnl-sort&quot; option. This allows the above to be equivalently expressed as</p>

<pre> $ vnl-join -j key --vnl-sort - a.vnl b.vnl
</pre>
<p>The &quot;-&quot; after the &quot;--vnl-sort&quot; indicates that we want to sort the <i>input</i> only. If we also want to sort the output, pass the short codes &quot;sort&quot; accepts instead of the &quot;-&quot;. For instance, to sort the input for &quot;join&quot; and to sort the output numerically, in reverse, do this:</p>

<pre> $ vnl-join -j key --vnl-sort rg a.vnl b.vnl
</pre>
<p>The reason this shorthand exists is to work around a quirk of &quot;join&quot;. The sort order is <i>assumed</i> by &quot;join&quot; to be lexicographical, without any way to change this. For &quot;sort&quot;, this is the default sort order, but &quot;sort&quot; has many options to change the sort order, options which are sorely missing from &quot;join&quot;. A real-world example affected by this is the joining of numerical data. If you have &quot;a.vnl&quot;:</p>

<pre> # time a
 8 a
 9 b
 10 c
</pre>
<p>and &quot;b.vnl&quot;:</p>

<pre> # time b
 9  d
 10 e
</pre>
<p>Then you cannot use &quot;vnl-join&quot; directly to join the data on time:</p>

<pre> $ vnl-join -j time a.vnl b.vnl
 # time a b
 join: /dev/fd/4:3: is not sorted: 10 c
 join: /dev/fd/5:2: is not sorted: 10 e
 9 b d
 10 c e
</pre>
<p>Instead you must re-sort both files lexicographically, <i>and</i> then (because you almost certainly want to) sort it back into numerical order:</p>

<pre> $ vnl-join -j time &lt;(vnl-sort -s -k time a.vnl) &lt;(vnl-sort -s -k time b.vnl) |
   vnl-sort -s -n -k time
 # time a b
 9 b d
 10 c e
</pre>
<p>Yuck. The shorthand described earlier makes the interface part of this palatable:</p>

<pre> $ vnl-join -j time --vnl-sort n a.vnl b.vnl
 # time a b
 9 b d
 10 c e
</pre>
<p>Note that the input sort is stable: &quot;vnl-join&quot; will invoke &quot;vnl-sort -s&quot;. If you want a stable post-sort, you need to ask for it with &quot;--vnl-sort s...&quot;.</p> <h3>N-way joins</h3>
<p>The GNU coreutils &quot;join&quot; tool is inherently designed to join <i>exactly</i> two files. &quot;vnl-join&quot; extends this capability by chaining together a number of &quot;join&quot; invocations to produce a generic N-way join. This works exactly how you would expect with the following caveats:</p>
<ul> <li>Full outer joins are supported by passing &quot;-a-&quot;, but no other &quot;-a&quot; option is supported. This is possible, but wasn't obviously worth the trouble.</li> <li>&quot;-v&quot; is not supported. Again, this is possible, but wasn't obviously worth the trouble.</li> <li>Similarly, &quot;-o&quot; is not supported. This is possible, but wasn't obviously worth the trouble, especially since the desired behavior can be obtained by post-processing with &quot;vnl-filter&quot;.</li>
</ul> <h2>BUGS AND CAVEATS</h2>
<p>The underlying &quot;sort&quot; tool assumes lexicographic ordering, and matches fields purely based on their textual contents. This means that for the purposes of joining, 10, 10.0 and 1.0e1 are all considered different. If needed, you can normalize your keys with something like this:</p>

<pre> vnl-filter -p x='sprintf(&quot;%f&quot;,x)'
</pre> <h2>COMPATIBILITY</h2>
<p>I use GNU/Linux-based systems exclusively, but everything has been tested functional on FreeBSD and OSX in addition to Debian, Ubuntu and CentOS. I can imagine there's something I missed when testing on non-Linux systems, so please let me know if you find any issues.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-join/">join</a></b>(1)</p> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>

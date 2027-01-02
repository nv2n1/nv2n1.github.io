---
title: "SHARYANTO::List::Util(3)"
name: "sharyanto-list-util"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sharyanto-list-util/"
description: "SHARYANTO::List::Util – List utilities"
---

<p>SHARYANTO::List::Util – List utilities</p> <h2>VERSION</h2>
<p>This document describes version 0.77 of SHARYANTO::List::Util (from Perl distribution SHARYANTO-Utils), released on 2015-09-04.</p> <h2>FUNCTIONS</h2>
<p>Not exported by default but exportable.</p> <h3>uniq_adj(@list) =&gt; LIST</h3>
<p>Remove <i>adjacent</i> duplicates from list, i.e. behave more like Unix utility's <b>uniq</b> instead of List::MoreUtils's &quot;uniq&quot; function, e.g.</p>

<pre> my @res = uniq(1, 4, 4, 3, 1, 1, 2); # 1, 4, 3, 1, 2
</pre> <h3>uniq_adj_ci(@list) =&gt; LIST</h3>
<p>Like &quot;uniq_adj&quot; except case-insensitive.</p> <h3>uniq_ci(@list) =&gt; LIST</h3>
<p>Like &quot;List::MoreUtils&quot;' &quot;uniq&quot; except case-insensitive.</p> <h3>find_missing_nums_in_seq(LIST) =&gt; LIST</h3>
<p>Given a list of integers, return number(s) missing in the sequence, e.g.:</p>

<pre> find_missing_nums_in_seq(1, 2, 3, 4, 7, 8); # (5, 6)
</pre> <h3>find_missing_strs_in_seq(LIST) =&gt; LIST</h3>
<p>Like &quot;find_missing_nums_in_seq&quot;, but for strings/letters &quot;a&quot;..&quot;z&quot;.</p>

<pre> find_missing_strs_in_seq(&quot;a&quot;, &quot;e&quot;, &quot;b&quot;); # (&quot;c&quot;, &quot;d&quot;)
 find_missing_strs_in_seq(&quot;aa&quot;..&quot;zu&quot;, &quot;zz&quot;); # (&quot;zv&quot;, &quot;zw&quot;, &quot;zx&quot;, &quot;zy&quot;)
</pre> <h3>min_in_range($lower, $upper, @list) =&gt; $num</h3>
<p>Find lowest number $num in @list which still satisfies &quot;$lower &lt;= $num &lt;= $upper&quot;. $lower and/or $upper can be undef to express no limit.</p> <h3>minstr_in_range($lower, $upper, @list) =&gt; $str</h3>
<p>Find lowest string $str in @list which still satisfies &quot;$lower le $x le $upper&quot;. $lower and/or $upper can be undef to express no limit.</p> <h3>max_in_range($lower, $upper, @list) =&gt; $num</h3>
<p>Find highest number $num in @list which still satisfies &quot;$lower &lt;= $num &lt;= $upper&quot;. $lower and/or $upper can be undef to express no limit.</p> <h3>maxstr_in_range($lower, $upper, @list) =&gt; $str</h3>
<p>Find highest string $str in @list which still satisfies &quot;$lower le $x le $upper&quot;. $lower and/or $upper can be undef to express no limit.</p> <h3>pick(@list) =&gt; $item</h3>
<p>Randomly pick an item from list. It is actually simply done as:</p>

<pre> $_[@_ * rand]
</pre>
<p>Example:</p>

<pre> pick(1, 2, 3); # =&gt; 2
 pick(1, 2, 3); # =&gt; 1
</pre> <h3>pick_n($n, @list) =&gt; @picked</h3>
<p>Randomly pick &quot;n&quot; different items from list. Note that there might still be duplicate values in the result if the original list contains duplicates.</p>

<pre> pick_n(3, 1,2,3,4,5); # =&gt; (3,2,5)
 pick_n(2, 1,2,3,4,5); # =&gt; (3,1)
 pick_n(2, 1,1,1,1);   # =&gt; (1,1)
 pick_n(4, 1,2,3);     # =&gt; (3,1,2)
</pre> <h2>SEE ALSO</h2>
<p>SHARYANTO</p> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/SHARYANTO-Utils&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-SHARYANTO-Utils&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=SHARYANTO-Utils&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

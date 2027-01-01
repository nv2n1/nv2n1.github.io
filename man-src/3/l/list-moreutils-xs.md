---
title: "List::MoreUtils::XS(3)"
name: "list-moreutils-xs"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-moreutils-xs/"
description: "List::MoreUtils::XS – Provide compiled List::MoreUtils functions"
---

<p>List::MoreUtils::XS – Provide compiled List::MoreUtils functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::MoreUtils::XS (); # doesn't export anything
  use List::MoreUtils ':all'; # required to import functions
  my @procs = get_process_stats-&gt;fetchall_array;
  # sort by ppid, then pid
  qsort { $a-&gt;[3] &lt;=&gt; $b-&gt;[3] or $a-&gt;[2] &lt;=&gt; $b-&gt;[2] } @procs;
  while( @procs ) {
      my $proc = shift @procs;
      my @children = equal_range { $_-&gt;[3] &lt;=&gt; $proc-&gt;[2] } @procs;
  }
  my @left = qw(this is a test);
  my @right = qw(this is also a test);
  my %rlinfo = listcmp @left, @right;
  # on unsorted
  my $i = firstidx { $_ eq 'yeah' } @foo;
  # on sorted - always first, but might not be 'yeah'
  my $j = lower_bound { $_ cmp 'yeah' } @bar;
  # on sorted - any of occurrences, is surely 'yeah'
  my $k = bsearchidx { $_ cmp 'yeah' } @bar;</code></pre><h2>DESCRIPTION</h2>
<p>List::MoreUtils::XS is a backend for List::MoreUtils. Even if it's possible (because of user wishes) to have it practically independent from List::MoreUtils, it technically depend on &quot;List::MoreUtils&quot;. Since it's only a backend, the API is not public and can change without any warning.</p> <h2>SEE ALSO</h2>
<p>List::Util, List::AllUtils</p> <h2>AUTHOR</h2>
<p>Jens Rehsack &lt;rehsack AT cpan.org&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Some parts copyright 2011 Aaron Crane.</p>
<p>Copyright 2004 - 2010 by Tassilo von Parseval</p>
<p>Copyright 2013 - 2017 by Jens Rehsack</p>
<p>All code added with 0.417 or later is licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre> http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
<p>All code until 0.416 is licensed under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>

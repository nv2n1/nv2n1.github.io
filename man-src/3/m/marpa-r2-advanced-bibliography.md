---
title: "Marpa::R2::Advanced::Bibliography(3)"
name: "marpa-r2-advanced-bibliography"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-advanced-bibliography/"
description: "Marpa::R2::Advanced::Bibliography – A Marpa bibliography"
---

<p>Marpa::R2::Advanced::Bibliography – A Marpa bibliography</p> <h2>History of the Marpa algorithm</h2>
<ul> <li>1970 <p>Jay Earley invents the algorithm that now bears his name.</p> </li> <li>1991 <p>Joop Leo describes a way to modify Earley's algorithm so that it runs in O(n) time for all LR-regular grammars. LR-regular is a vast class of grammars, including all the LR(k) grammars, all grammars parseable with recursive descent, and regular expressions. LR-regular can safely be thought of as including all grammars in practical use today, and then some.</p> </li> <li>2002 <p>Aycock and Horspool describe a way to do <b>LR</b>(0) precomputation for Earley's algorithm. Their method makes Earley's faster in most practical situations, but not all. In particular, right-recursion remains quadratic in the Aycock and Horspool algorithm. Worst case is no better than Earley's. Leo is unaware of Aycock and Horspool's work and Aycock and Horspool seem unaware of Leo.</p> </li> <li>2010 <p>Marpa combines the Leo and Aycock-Horspool algorithms, in the process making significant changes to both of them. The result preserves the best features of both. Marpa also tackles the many remaining implementation issues.</p> </li>
</ul> <h2>Bibliography</h2> <h3>Aho and Ullman 1972</h3>
<p><i>The Theory of Parsing, Translation and Compiling, Volume I: Parsing</i> by Alfred Aho and Jeffrey Ullman (Prentice-Hall: Englewood Cliffs, New Jersey, 1972). I think this was the standard source for Earley's algorithm for decades. It certainly was <b>my</b> standard source. The account of Earley's algorithm is on pages 320-330.</p> <h3>Aycock and Horspool 2002</h3>
<p>Marpa is based on ideas from John Aycock and R. Nigel Horspool's &quot;Practical Earley Parsing&quot;, <i>The Computer Journal</i>, Vol. 45, No. 6, 2002, pp. 620-630. The idea of doing <b>LR</b>(0) precomputation for Earley's general parsing algorithm, and Marpa's approach to handling nullable symbols and rules, both came from this article.</p>
<p>The Aycock and Horspool paper summarizes Earley's very nicely and is available on the web: &lt;http://www.cs.uvic.ca/~nigelh/Publications/PracticalEarleyParsing.pdf&gt;. Unlike &quot;Earley 1970&quot;, Aycock and Horspool 2002 is <b>not</b> easy reading. I have been following this particular topic on and off for years and nonetheless found this paper very heavy going.</p> <h3>Dominus 2005</h3>
<p>Although my approach to parsing is not influenced by Mark Jason Dominus's <i>Higher Order Perl</i>, Mark's treatment of parsing is an excellent introduction to parsing, especially in a Perl context. His focus on just about every other technique <b>except</b> general BNF parsing is pretty much standard, and will help a beginner understand how unconventional Marpa's approach is.</p>
<p>Mark's book opened my eyes to many new ideas. Both Mark's Perl and his English are examples of good writing, and the book is dense with insights. Mark's discussion on memoization in Chapter 3 is the best I've seen. I wish I'd bought his book earlier in my coding.</p>
<p>Mark's book is available on-line. You can download chapter-by-chapter or the whole thing at once, and you can take your pick of his original sources or PDF, at &lt;http://hop.perl.plover.com/book/&gt;. A PDF of the parsing chapter is at &lt;http://hop.perl.plover.com/book/pdf/08Parsing.pdf&gt;.</p> <h3>Earley 1970</h3>
<p>Of Jay Earley's papers on his general parsing algorithm, the most readily available is &quot;An efficient context-free parsing algorithm&quot;, <i>Communications of the Association for Computing Machinery</i>, 13:2:94-102, 1970.</p>
<p>Ordinarily, I'd not bother pointing out 35-year old nits in a brilliant and historically important article. But more than a few people treat this article as not just the first word in Earley parsing, but the last as well. Many implementations of Earley's algorithm come, directly and unaltered, from his paper. These implementers and their users need to be aware of two issues.</p>
<p>First, the recognition engine itself, as described, has a serious bug. There's an easy fix, but one that greatly slows down an algorithm whose main problem, in its original form, was speed. This issue is well laid out by Aycock and Horspool in their article.</p>
<p>Second, according to Tomita there is a mistake in the parse tree representation. See page 153 of &quot;Grune and Jacobs 1990&quot;, page 210 of &quot;Grune and Jacobs 2008&quot;, and the bibliography entry for Earley 1970 in &quot;Grune and Jacobs 2008&quot;. In the printed edition of the 2008 bibliography, the entry is on page 578, and on the web (&lt;ftp://ftp.cs.vu.nl/pub/dick/PTAPG_2nd_Edition/CompleteList.pdf&gt;), it's on pp. 583-584. My methods for producing parse results from Earley sets do not come from Earley 1970, so I am taking Tomita's word on this one.</p> <h3>Grune and Jacobs 1990</h3>
<p><i>Parsing Techniques: A Practical Guide</i>, by Dick Grune and Ceriel Jacobs, (Ellis Horwood Limited: Chichester, West Sussex, England, 1990). This book is available on the Web: &lt;http://dickgrune.com/Books/PTAPG_1st_Edition/&gt;</p> <h3>Grune and Jacobs 2008</h3>
<p><i>Parsing Techniques: A Practical Guide</i>, by Dick Grune and Ceriel Jacobs, 2nd Edition. (Springer: New York NY, 2008). This is the most authoritative and comprehensive introduction to parsing I know of. In theory it requires no mathematics, only a programming background, but even so it is moderately difficult reading.</p>
<p>This is &quot;Grune and Jacobs 1990&quot; updated. The bibliography for this book is available in enlarged form on the web: &lt;ftp://ftp.cs.vu.nl/pub/dick/PTAPG_2nd_Edition/CompleteList.pdf&gt;.</p> <h3>Kegler 2022</h3>
<p>My writeup of the theory behind Marpa, with proofs of correctness and of my complexity claims is on &quot;arxiv.org&quot; (&lt;https://arxiv.org/abs/1910.08129&gt;). First made public in 2013, it was updated in 2022.</p> <h3>Leo 1991</h3>
<p>Marpa's handling of right-recursion uses the ideas in Joop M.I.M. Leo's &quot;A General Context-Free Parsing Algorithm Running in Linear Time on Every LR(k) Grammar Without Using Lookahead&quot;, <i>Theoretical Computer Science</i>, Vol. 82, No. 1, 1991, pp 165-176. This is a difficult paper. It is available online at &lt;http://www.sciencedirect.com/science/article/pii/030439759190180A&gt;, click the PDF icon at the top left.</p> <h3>Wikipedia</h3>
<p>Wikipedia's article on Backus-Naur form is &lt;http://en.wikipedia.org/wiki/Backus-Naur_form&gt;. It's a great place to start if you don't know the basics of grammars and parsing. As Wikipedia points out, BNF might better be called Panini-Backus Form. The grammarian Panini gave a precise description of Sanskrit more than 23 centuries earlier in India using a similar notation.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>

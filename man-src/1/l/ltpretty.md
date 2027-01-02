---
title: "ltpretty(1)"
name: "ltpretty"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltpretty/"
description: "ltpretty – Use LaTeX::Table from within your text editor."
---

<p>ltpretty – Use LaTeX::Table from within your text editor.</p> <h2>SYNOPSIS</h2>
<pre><code>  ltpretty &lt; lazytable</code></pre><h2>DESCRIPTION</h2>
<p>This program takes a <i>lazy formatted</i> LaTeX table from STDIN (typically piped from Vim or emacs) and outputs a completely formatted table.</p> <h2>LAZY FORMAT</h2>
<p>The first line must contain the LaTeX::Table options (separated by semicolons &quot;;&quot;) in the format &quot;optionname=value&quot;. The second line must contain the header, the following lines the data. Columns are separated by &quot;&amp;&quot;. Trailing empty lines are ignored, other empty lines generate horizontal rules (as in LaTeX::Table).</p> <h2>EXAMPLE</h2>
<pre>   theme=Meyrin;label=test;position=htb
   Item:2c &amp; Price
   Gnat&amp; per gram&amp; 13.65
   &amp; each&amp; 0.01
   Gnu&amp; stuffed&amp; 92.59
   Emu&amp; stuffed&amp; 33.33
   Armadillo&amp; frozen&amp; 8.99
</pre> <h2>VIM</h2>
<dl> 
<dt>1. Select the text in &quot;VISUAL LINE&quot; mode (&quot;shift+v&quot;).</dt> 
 
<dt>2. Type &quot;!ltpretty&quot;</dt> 

</dl> <h2>EMACS</h2>
<dl> 
<dt>1. Select the text</dt> 
 
<dt>2. Press &quot;alt+|&quot;</dt> 
 
<dt>3. Now &quot;Shell command on region&quot; should appear. Type &quot;ltpretty&quot;</dt> 

</dl> <h2>OUTPUT</h2>
<pre>   % theme=Meyrin;label=test;position=htb
   % Item:2c &amp; Price
   % Gnat&amp; per gram&amp; 13.65
   % &amp; each&amp; 0.01
   % 
   % Gnu&amp; stuffed&amp; 92.59
   % Emu&amp; stuffed&amp; 33.33
   % Armadillo&amp; frozen&amp; 8.99
  
  \begin{table}[htb]
  \centering
  \begin{tabular}{llr}
  \toprule
  \multicolumn{2}{c}{Item} &amp; Price \\
  \midrule
  Gnat      &amp; per gram &amp; 13.65 \\
            &amp; each     &amp; 0.01  \\
  \midrule          
  Gnu       &amp; stuffed  &amp; 92.59 \\
  Emu       &amp; stuffed  &amp; 33.33 \\
  Armadillo &amp; frozen   &amp; 8.99  \\
  \bottomrule
  \end{tabular}
  \label{test}
  \end{table}
</pre> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>&quot;ltpretty&quot; does not support configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>LaTeX::Table</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Our <i>lazy format</i> does not support multi-line headers. Just add the other header lines afterwards. More importantly, it currently does not support non-scalar LaTeX::Table options like for example &quot;columns_like_header&quot;. A future version may add this functionality.</p>
<p>Please report any bugs or feature requests to &quot;bug-latex-table@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2006-2010, &quot;&lt;limaone@cpan.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>

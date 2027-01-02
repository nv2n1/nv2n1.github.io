---
title: "GD::Graph::FAQ(3)"
name: "gd-graph-faq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph-faq/"
description: "GD::Graph::FAQ – Frequently asked questions"
---

<p>GD::Graph::FAQ – Frequently asked questions</p> <h2>IMPORTANT</h2>
<p>Take a look at &quot;DISTRIBUTION STATUS&quot; in GD::Graph first.</p> <h2>DESCRIPTION</h2> <h3>I get errors like &quot;Can't call method METHOD on an undefined value&quot;. What gives?</h3>
<p>You probably had an error somewhere, most likely in the <b>plot()</b> method, and you didn't check for it. See the section on Error Handling in the documentation for GD::Graph to find out how to deal with this sort of thing, and how to get more information about what the error was.</p> <h3>I am drawing a bar chart, and the chart area is a lot smaller than the image. What is going on?</h3>
<p>As of version 1.30, GD::Graph automatically corrects the width of the plotting area of a chart if it needs to draw bars (i.e. for bars and some mixed charts). This is necessary, because rounding errors cause irregular gaps between or overlaps of bars if the bar is not an exact integer number of pixels wide.</p>
<p>If you want the old behaviour back, set the correct_width attribute to a false value.</p> <h3>I have my data in some format that doesn't look at all like the array that I am supposed to give to GD::Graph's plot method. Do I really need to mess around with array references?</h3>
<p>Not necessarily. Check out the GD::Graph::Data class.</p> <h3>How do I stop those pesky accents appearing around bars or inside area charts?</h3>
<p>You can set the &quot;accent_treshold&quot; option to a large enough value (larger than your chart). Alternatively, you may like it better to set the &quot;borderclrs&quot; attribute to be the same as the dclrs one.</p>
<p>I'll probably include an option in a future version that gives better control over this.</p> <h3>Where is the ActiveState ppm of GD::Graph?</h3>
<p>Ask them. I have asked them, but didn't get an answer. I don't know what to do to get it included in their set of ppms, and I really do not have the time to keep asking them.</p>
<p>I believe that GD::graph has finally made it into ActiveState's ppm archive. However, I am going to leave this question here in case they get behind again.</p> <h3>Do you have some example code for me?</h3>
<p>The distribution has a large set of examples in it. If you don't have the original distribution, please get it from CPAN (http://www.cpan.org/ or some local mirror).</p> <h3>Will you support X or Y?</h3>
<p>If you send me a patch that (in a decent manner) adds the functionality to the latest version, I may very well add it for the next release. If you don't send me a patch, but just a question, you will have to be patient. (Please also see the section on bugs in the main body of GD::Graph.)</p> <h3>Why does export_format give me a weird string, instead of just 'png' or 'gif'?</h3>
<p>As of version 1.31, export_format in a list context returns all formats that GD can export. If you are only interested in the answer 'gif' or 'png', make sure that you call it in a scalar context.</p>

<pre>  $export_format = GD::Graph-&gt;export_format;
  $export_format = $graph-&gt;export_format;
  print &quot;Export format is &quot;, scalar $graph-&gt;export_format, &quot;\n&quot;;
  print &quot;Export format is &quot; .  $graph-&gt;export_format . &quot;\n&quot;;
  @export_formats = $graph-&gt;export_format;
</pre> <h3>TrueType fonts don't work when I use GD::Graph from a CGI program.</h3>
<p>When your programs run as CGI, they typically do not have the same environment as when you use them from the command line. The Perl FAQ, section 9, has some information on this. It is also not guaranteed that your script runs from the directory that it is in. It is probably better to include something like:</p>

<pre>  use GD::Text;
  GD::Text-&gt;font_path(&quot;/path/to/my/font_dir&quot;);
</pre>
<p>See the GD::Text documentation for more information about font paths.</p> <h3>I'm trying to use GD's builtin fonts, but it's not working.</h3>
<p>Most likely, you are using the font short name, like gdGiantFont or gdMediumBoldFont, and you have not put a &quot;use GD&quot; in your program. This is needed, because these short names need to be exported into your name space by the GD library:</p>

<pre>  use GD;
  # ...
  $graph-&gt;set_x_axis_font(gdMediumBoldFont);
</pre>
<p>If you don't want to include the GD library, you can use the longer alternative names (which is what I'd recommend anyway):</p>

<pre>  $graph1-&gt;set_x_axis_font(GD::Font-&gt;MediumBold);
</pre>
<p>If you &quot;use strict&quot; then you will actually get an error message if you try to use the short names without including the GD module.</p>
<p>Also see the GD::Text documentation for this information.</p> <h3>When I have many data sets, some end up having the same colour.</h3>
<p>The default number of colours for data sets is seven, so if you use more than seven data sets, those colours will be re-used for the higher data sets.</p>
<p>This is described in the entry for the &quot;dclrs&quot; attribute in the GD::Graph documentation.</p> <h3>Can you tell me how to do X?</h3>
<p>Not necessarily (X might be kind of complicated, after all). Did you look in the samples for something similar? If not, you're probably best off seeing if you can get help from a group of people, rather than one or the other of the overworked individuals whose e-mail addresses are shown below.</p>
<p>If you're more comfortable with asking a newsgroup for help, the canonical resource is &lt;comp.lang.perl.misc&gt;; if you prefer web forums, there is a good one at &lt;http://www.perlmonks.org&gt;.</p>
<p>In either case, if you are not familiar with the forum and its denizens, you might wish to read the following helpful guide before posting your question: http://www.perlmonks.org/?node_id=172086</p> <h3>Can you fix this bug I've found?</h3>
<p>Well, I hope so. Please see the &quot;BUGS&quot; section in the main body of GD::Graph for the best way to report it.</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt;</p>
<p>Current maintenance (including this release) by Benjamin Warfield &lt;bwarfield@cpan.org&gt;</p>
<p>(c) Martien Verbruggen.</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

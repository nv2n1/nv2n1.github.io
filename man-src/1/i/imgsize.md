---

title: "imgsize(1)"
name: "imgsize"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imgsize/"
description: "imgsize – read the dimensions of an image in several popular formats"
---

<p>imgsize – read the dimensions of an image in several popular formats</p> <h2>USAGE</h2>
<pre> imgsize [ -r | -a | -f fmt ] file [ file ... ]
</pre> <h2>DESCRIPTION</h2>
<p>No-brainer to size an image supplied on the command-line. All the real work is done in Image::Size.</p> <h2>REQUIRED ARGUMENTS</h2>
<p><b>imgsize</b> expects file names on the command-line. If more than one file is provided, the file name will be included in the output:</p>

<pre>    % imgsize dot.gif
    width=&quot;16&quot; height=&quot;16&quot;
    % imgsize dot.gif dash.gif
    dot.gif: width=&quot;16&quot; height=&quot;16&quot;
    dash.gif: width=&quot;32&quot; height=&quot;8&quot;
</pre> <h2>OPTIONS</h2>
<p>By default, the width and height are returned as attributes for an IMG tag in HTML, essentially &quot;width=&quot;40&quot; height=&quot;30&quot;&quot; or similar. The following options may be used to return alternate formats (all report width first, then height):</p>
<dl> 
<dt>&quot;-r&quot;</dt> 
<dd>Return &quot;raw&quot; format data. Just the numbers separated by a single space.</dd> 
<dt>&quot;-a&quot;</dt> 
<dd>Return a Perl-style list of attributes suitable for passing to the &quot;img()&quot; method of the CGI module (see CGI).</dd> 
<dt>&quot;-f&quot; <b>fmt</b></dt> 
<dd>Pass the string specified in <i>fmt</i> to &quot;sprintf&quot; and thus use it to format the results to your taste. &quot;sprintf&quot; will be passed two numbers, so any other formatting directives will be lost. The numbers are passed as width first, then height.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>imgsize</b> always exits</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-image-size at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Image-Size&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Image-Size&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Image-Size&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Image-Size&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Image-Size&gt;</p> </li> <li>Project page on GitHub <p>&lt;http://github.com/rjray/image-size&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>SEE ALSO</h2>
<p>Image::Size</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &quot;&lt;rjray@blackperl.com&gt;&quot;.</p>

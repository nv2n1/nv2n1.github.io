---

title: "urifind(1)"
name: "urifind"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urifind/"
description: "urifind – find URIs in a document and dump them to STDOUT."
---

<p>urifind – find URIs in a document and dump them to STDOUT.</p> <h2>SYNOPSIS</h2>
<pre><code>    $ urifind file</code></pre><h2>DESCRIPTION</h2>
<p><i>urifind</i> is a simple script that finds URIs in one or more files (using &quot;URI::Find&quot;), and outputs them to to STDOUT. That's it.</p>
<p>To find all the URIs in <i>file1</i>, use:</p>

<pre>    $ urifind file1
</pre>
<p>To find the URIs in multiple files, simply list them as arguments:</p>

<pre>    $ urifind file1 file2 file3
</pre>
<p><i>urifind</i> will read from &quot;STDIN&quot; if no files are given or if a filename of &quot;-&quot; is specified:</p>

<pre>    $ wget http://www.boston.com/ -O - | urifind
</pre>
<p>When multiple files are listed, <i>urifind</i> prefixes each found URI with the file from which it came:</p>

<pre>    $ urifind file1 file2
    file1: http://www.boston.com/index.html
    file2: http://use.perl.org/
</pre>
<p>This can be turned on for single files with the &quot;-p&quot; (&quot;prefix&quot;) switch:</p>

<pre>    $urifind -p file3
    file1: http://fsck.com/rt/
</pre>
<p>It can also be turned off for multiple files with the &quot;-n&quot; (&quot;no prefix&quot;) switch:</p>

<pre>    $ urifind -n file1 file2
    http://www.boston.com/index.html
    http://use.perl.org/
</pre>
<p>By default, URIs will be displayed in the order found; to sort them ascii-betically, use the &quot;-s&quot; (&quot;sort&quot;) option. To reverse sort them, use the &quot;-r&quot; (&quot;reverse&quot;) flag (&quot;-r&quot; implies &quot;-s&quot;).</p>

<pre>    $ urifind -s file1 file2
    http://use.perl.org/
    http://www.boston.com/index.html
    mailto:webmaster@boston.com
    $ urifind -r file1 file2
    mailto:webmaster@boston.com
    http://www.boston.com/index.html
    http://use.perl.org/
</pre>
<p>Finally, <i>urifind</i> supports limiting the returned URIs by scheme or by arbitrary pattern, using the &quot;-S&quot; option (for schemes) and the &quot;-P&quot; option. Both &quot;-S&quot; and &quot;-P&quot; can be specified multiple times:</p>

<pre>    $ urifind -S mailto file1
    mailto:webmaster@boston.com
    $ urifind -S mailto -S http file1
    mailto:webmaster@boston.com
    http://www.boston.com/index.html
</pre>
<p>&quot;-P&quot; takes an arbitrary Perl regex. It might need to be protected from the shell:</p>

<pre>    $ urifind -P 's?html?' file1
    http://www.boston.com/index.html
    $ urifind -P '\.org\b' -S http file4
    http://www.gnu.org/software/wget/wget.html
</pre>
<p>Add a &quot;-d&quot; to have <i>urifind</i> dump the refexen generated from &quot;-S&quot; and &quot;-P&quot; to &quot;STDERR&quot;. &quot;-D&quot; does the same but exits immediately:</p>

<pre>    $ urifind -P '\.org\b' -S http -D 
    $scheme = '^(\bhttp\b):'
    @pats = ('^(\bhttp\b):', '\.org\b')
</pre>
<p>To remove duplicates from the results, use the &quot;-u&quot; (&quot;unique&quot;) switch.</p> <h2>OPTION SUMMARY</h2>
<dl> 
<dt>-s</dt> 
<dd>Sort results.</dd> 
<dt>-r</dt> 
<dd>Reverse sort results (implies -s).</dd> 
<dt>-u</dt> 
<dd>Return unique results only.</dd> 
<dt>-n</dt> 
<dd>Don't include filename in output.</dd> 
<dt>-p</dt> 
<dd>Include filename in output (0 by default, but 1 if multiple files are included on the command line).</dd> 
<dt>-P $re</dt> 
<dd>Print only lines matching regex '$re' (may be specified multiple times).</dd> 
<dt>-S $scheme</dt> 
<dd>Only this scheme (may be specified multiple times).</dd> 
<dt>-h</dt> 
<dd>Help summary.</dd> 
<dt>-v</dt> 
<dd>Display version and exit.</dd> 
<dt>-d</dt> 
<dd>Dump compiled regexes for &quot;-S&quot; and &quot;-P&quot; to &quot;STDERR&quot;.</dd> 
<dt>-D</dt> 
<dd>Same as &quot;-d&quot;, but exit after dumping.</dd>
</dl> <h2>AUTHOR</h2>
<p>darren chamberlain &lt;darren@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>(C) 2003 darren chamberlain</p>
<p>This library is free software; you may distribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>URI::Find</p>

---
title: "Ifeffit(3)"
name: "ifeffit"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ifeffit/"
description: "Ifeffit – Perl interface to the IFEFFIT XAFS Analysis library."
---

<p>Ifeffit – Perl interface to the IFEFFIT XAFS Analysis library.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Ifeffit;
    use Ifeffit qw(put_scalar put_string put_array);
    use Ifeffit qw(get_scalar get_string get_array);
    my ($kmin, $my_file, $file_type ) = (0.01, "Cu.xmu", "xmu");
    put_scalar("rbkg", 1.1);
    put_scalar("kmin", $kmin);
    put_string("filename", $my_file);
    ifeffit(" read_data($my_file, prefix= my,");
    ifeffit("           type= $file_type)");
    ifeffit(" newplot (energy, xmu ) ");
    my $e0 = get_scalar("e0");
    print "e0 = $e0 , rbkg  = " ,get_scalar("rbkg"), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>The Ifeffit Perl Module gives access to the ifeffit library for XAFS analysis. The module provides seven perl functions - <b>ifeffit</b>, <b>put_scalar</b>, <b>get_scalar</b>, <b>put_string</b>, <b>get_string</b>, <b>put_array</b>, and <b>get_array</b>. The <b>ifeffit</b> is always provided (ie, exported by the &quot;use Ifeffit;&quot; pragma), but the other commands must be explicitly imported, as shown above.</p> <h3>ifeffit</h3>
<p>The ifeffit function provides the main interface to the ifeffit engine. The character string argument is interpreted as an ifeffit command. Ifeffit returns 0 if a valid command is sent and fully processed, -1 if a partial command has been sent (so that it will be expecting the rest of the command next), 1 if the &quot;quit&quot; command has been sent, and other non-zero valuses on error. The syntax for and meaning of command lines to ifeffit is described in <i>The Ifeffit Reference Manual</i> of the Ifeffit distribution. The syntax for the perl function is</p>
<p>&quot;$i = ifeffit(&quot;plot(my.x, my.y)&quot;);&quot;</p> <h3>put_scalar</h3>
<p>This sets the value of a named scalar in the list of ifeffit data. The set value is returned on successful execution. The syntax is</p>
<p>&quot;$i = put_scalar(&quot;kweight&quot;, 2.0);&quot;.</p>
<p>which is equivalent to</p>
<p>&quot;$i = ifeffit(&quot;kweight = 2.0&quot;);&quot;</p>
<p>But having a choice seems like the perl way.</p> <h3>get_scalar</h3>
<p>This returns the value of a named ifeffit scalar. The syntax is</p>
<p>&quot;$value = get_scalar(&quot;x&quot;);&quot;</p> <h3>put_string</h3>
<p>This sets the value of a named ifeffit string. The value is returned on successful execution. The syntax is</p>
<p>&quot;$i = put_text(&quot;home&quot;, &quot;the merry old land of oz&quot;);&quot;.</p>
<p>The same effect could be achieved with the command</p>
<p>&quot;$i = ifeffit(&quot;set \$home = 'the merry old land of oz'&quot;);&quot;.</p>
<p>but <b>put_text</b> takes care of the icky leading dollar sign, and returns the string instead of a simple exit status.</p> <h3>get_string</h3>
<p>This returns the value of a named ifeffit string. The syntax is</p>
<p>&quot;$bg = get_string(&quot;plot_bg&quot;);&quot;</p> <h3>put_array</h3>
<p>This copies a perl array of numeric values to an ifeffit array. The syntax is</p>
<p>&quot;put_array(&quot;my.array&quot;,\@array);&quot;</p>
<p>which creates (or overwrites) the ifeffit array <i>my.array</i>, and fill it with the values of the perl array <i>@array</i><i></i>. Note that the <b>reference</b> to the array is passed into <b>put_array</b>, not the whole array itself!</p> <h3>get_array</h3>
<p>This gets the values of an ifeffit array of numeric values. The syntax is</p>
<p>&quot;@array = get_array(&quot;my.array&quot;);&quot;</p>
<p>which will fill the perl array <b>@array</b><b></b> with the ifeffit array <i>my.array</i>.</p> <h2>AUTHOR</h2>
<p>Matthew Newville -- newville@cars.uchicago.edu</p> <h2>SEE ALSO</h2>
<p>ifeffit, Ifeffit Reference Manual, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>PGPERL, PDL, GNU ReadLine Library</p>

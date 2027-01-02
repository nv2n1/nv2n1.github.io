---
title: "Mason::Manual::Intro(3)"
name: "mason-manual-intro"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-manual-intro/"
description: "Mason::Manual::Intro – Getting started with Mason"
---

<p>Mason::Manual::Intro – Getting started with Mason</p> <h2>DESCRIPTION</h2>
<p>A few quick examples to get your feet wet with Mason. See Mason::Manual::Setup for how to use Mason to generate web sites.</p> <h2>EXAMPLE 1</h2> <h3>Hello world (from command-line)</h3>
<p>After installing Mason, you should have a &quot;mason&quot; command in your installation path (e.g. &quot;/usr/local/bin&quot;). Try this:</p>

<pre>    % mason
    Hello! The local time is &lt;% scalar(localtime) %&gt;.
    ^D
</pre>
<p>(where '^D' means ctrl-D or EOF). You should see something like</p>

<pre>    Hello! The local time is Wed Mar  2 17:11:54 2011.
</pre>
<p>The &quot;mason&quot; command reads in a Mason <i>component</i> (template), runs it, and prints the result to standard output. Notice that the tag</p>

<pre>    &lt;% scalar(localtime) %&gt;
</pre>
<p>was replaced with the value of its expression. This is called a <i>substitution</i> <i>tag</i> and is a central piece of Mason syntax.</p> <h2>EXAMPLE 2</h2> <h3>Email generator (from script)</h3>
<p>The command line is good for trying quick things, but eventually you're going to want to put your Mason components in files.</p>
<p>In a test directory, create a directory &quot;comps&quot; and create a file &quot;email.mc&quot; with the following:</p>

<pre>    &lt;%class&gt;
    has 'amount';
    has 'name';
    &lt;/%class&gt;
    Dear &lt;% $.name %&gt;,
        We are pleased to inform you that you have won $&lt;% sprintf(&quot;%.2f&quot;, $.amount) %&gt;!
    Sincerely,
    The Lottery Commission
    &lt;%init&gt;
    die &quot;amount must be a positive value!&quot; unless $.amount &gt; 0;
    &lt;/%init&gt;
</pre>
<p>In addition to the substitution tag we've seen before, we declare two <i>attributes</i>, &quot;amount&quot; and &quot;name&quot;, to be passed into the component; and we declare a piece of initialization code to validate the amount.</p>
<p>In the same test directory, create a script &quot;test.pl&quot; with the following:</p>

<pre>     1  #!/usr/local/bin/perl
     2  use Mason;
     3  my $interp = Mason-&gt;new(comp_root =&gt; 'comps', data_dir =&gt; 'data');
     4  print $interp-&gt;run('/email', name =&gt; 'Joe', amount =&gt; '1500')-&gt;output;
</pre>
<p>Line 3 creates a <i>Mason interpreter</i>, the main Mason object. It specifies two parameters: a <i>component root</i>, indicating the directory hierarchy where your components will live; and a <i>data directory</i>, which Mason will use for internal purposes such as class generation and caching.</p>
<p>Line 4 runs the template - notice that the &quot;.mc&quot; extension is added automatically - passing values for the &quot;name&quot; and &quot;amount&quot; attributes.</p>
<p>Run &quot;test.pl&quot;, and you should see</p>

<pre>    Dear Joe,
        We are pleased to inform you that you have won $1500.00!
    Sincerely,
    The Lottery Commission
</pre> <h2>SEE ALSO</h2>
<p>Mason::Manual::Tutorial, Mason::Manual</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Acme::DWIM(3)"
name: "acme-dwim"
section: "3"
letter: "a"
url: "/docs/linux/man/3-acme-dwim/"
description: "Acme::DWIM – Perl's confusing operators made easy"
---

<p>Acme::DWIM – Perl's confusing operators made easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Acme::DWIM;
        my ($x) = +("Hullo " x 3 . "world" &amp; "~" x 30) =~ /(.*)/;
        $x =~ tr/tnv/uow/;
        print $x;</code></pre><h2>DESCRIPTION</h2>
<p>The first time you run a program under &quot;use Acme::DWIM&quot;, the module replaces all the unsightly operators et al. from your source file with the new DWIM operator: &quot;...&quot; (pronounced &quot;yadda yadda yadda&quot;).</p>
<p>The code continues to work exactly as it did before, but now it looks like this:</p>
<p>use Acme::DWIM;</p>

<pre>        my ($x) ... ...(&quot;Hullo &quot; ... 3 ... &quot;world&quot; ... &quot;~&quot; ... 30) ... /(...)/;
        $x ... tr/tnv/uow/;
        print $x;
</pre>
<p>...head1 DIAGNOSTICS</p>
<p>...over 4</p>
<p>...item C...&lt;Can't enDWIM '%s'&gt;</p>
<p>Acme::DWIM could not access the source file to modify it.</p>
<dl> 
<dt>&quot;Can't DWIM '%s'&quot;...</dt> 
<dd>Acme...DWIM could not access the source file to execute it...</dd>
</dl>
<p>...head1 AUTHOR</p>
<p>Damian Conway (as if you couldn...t guess)</p>
<p>...head1 COPYRIGHT</p>

<pre>   Copyright (c) 2001... Damian Conway... All Rights Reserved...
 This module is free software... It may be used... redistributed
and/or modified under the terms of the Perl Artistic License
     (see http...//www...perl...com/perl/misc/Artistic...html)
</pre>
<p>~ 	 	 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ ~ 			 	 ~ 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 			 	 ~ 			 	 ~ 	 	 ~	 				 ~ 	 ~	 				 ~ 	 	 ~	 				 ~ 	 	 ~ 				 ~ 	 	 ~ 					 ~ 	 	 ~ 	 			 ~ 	 			 ~ 	 ~ 			 	 ~ 	 	 ~	 				 ~ 	 	 ~			 	 ~ 	 	 ~	 				 ~ 	 	 ~ 		 	 ~ 	 	 ~ 			 ~ 	 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 	 	 ~ 		 	 ~ 	 	 ~ 	 			 ~ 	 	 ~ 			 	 ~ 	 	 ~ 			 	 ~ 	 	 ~ 			 	 ~</p>

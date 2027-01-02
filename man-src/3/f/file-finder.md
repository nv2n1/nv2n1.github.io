---
title: "File::Finder(3)"
name: "file-finder"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-finder/"
description: "File::Finder – nice wrapper for File::Find ala find(1)"
---

<p>File::Finder – nice wrapper for File::Find ala <a href="/docs/linux/man/1-find/">find</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Finder;
  ## simulate "-type f"
  my $all_files = File::Finder-&gt;type('f');
  ## any rule can be extended:
  my $all_files_printer = $all_files-&gt;print;
  ## traditional use: generating "wanted" subroutines:
  use File::Find;
  find($all_files_printer, @starting_points);  
  ## or, we can gather up the results immediately:
  my @results = $all_files-&gt;in(@starting_points);
  ## -depth and -follow are noted, but need a bit of help for find:
  my $deep_dirs = File::Finder-&gt;depth-&gt;type('d')-&gt;ls-&gt;exec('rmdir','{}');
  find($deep_dirs-&gt;as_options, @places);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;File::Find&quot; is great, but constructing the &quot;wanted&quot; routine can sometimes be a pain. This module provides a &quot;wanted&quot;-writer, using syntax that is directly mappable to the <i>find</i> command's syntax.</p>
<p>Also, I find myself (heh) frequently just wanting the list of names that match. With &quot;File::Find&quot;, I have to write a little accumulator, and then access that from a closure. But with &quot;File::Finder&quot;, I can turn the problem inside out.</p>
<p>A &quot;File::Finder&quot; object contains a hash of &quot;File::Find&quot; options, and a series of steps that mimic <i>find</i>'s predicates. Initially, a &quot;File::Finder&quot; object has no steps. Each step method clones the previous object's options and steps, and then adds the new step, returning the new object. In this manner, an object can be grown, step by step, by chaining method calls. Furthermore, a partial sequence can be created and held, and used as the head of many different sequences.</p>
<p>For example, a step sequence that finds only files looks like:</p>

<pre>  my $files = File::Finder-&gt;type('f');
</pre>
<p>Here, &quot;type&quot; is acting as a class method and thus a constructor. An instance of &quot;File::Finder&quot; is returned, containing the one step to verify that only files are selected. We could use this immediately as a &quot;File::Find::find&quot; wanted routine, although it'd be uninteresting:</p>

<pre>  use File::Find;
  find($files, &quot;/tmp&quot;);
</pre>
<p>Calling a step method on an existing object adds the step, returning the new object:</p>

<pre>  my $files_print = $files-&gt;print;
</pre>
<p>And now if we use this with &quot;find&quot;, we get a nice display:</p>

<pre>  find($files_print, &quot;/tmp&quot;);
</pre>
<p>Of course, we didn't really need that second object: we could have generated it on the fly:</p>

<pre>  find($files-&gt;print, &quot;/tmp&quot;);
</pre>
<p>&quot;File::Find&quot; supports options to modify behavior, such as depth-first searching. The &quot;depth&quot; step flags this in the options as well:</p>

<pre>  my $files_depth_print = $files-&gt;depth-&gt;print;
</pre>
<p>However, the &quot;File::Finder&quot; object needs to be told explictly to generate an options hash for &quot;File::Find::find&quot; to pass this information along:</p>

<pre>  find($files_depth_print-&gt;as_options, &quot;/tmp&quot;);
</pre>
<p>A &quot;File::Finder&quot; object, like the <i>find</i> command, supports AND, OR, NOT, and parenthesized sub-expressions. AND binds tighter than OR, and is also implied everywhere that it makes sense. Like <i>find</i>, the predicates are computed in a &quot;short-circuit&quot; fashion, so that a false to the left of the (implied) AND keeps the right side from being evaluated, including entire parenthesized subexpressions. Similarly, if the left side of an OR is false, the right side is evaluated, and if the left side of the OR is true, the right side is skipped. Nested parens are handled properly. Parens are indicated with the rather ugly &quot;left&quot; and &quot;right&quot; methods:</p>

<pre>  my $big_or_old_files = $files-&gt;left-&gt;size(&quot;+50&quot;)-&gt;or-&gt;atime(&quot;+30&quot;)-&gt;right;
</pre>
<p>The parens here correspond directly to the parens in:</p>

<pre>  find somewhere -type f '(' -size +50 -o -atime +30 ')'
</pre>
<p>and are needed so that the OR and the implied ANDs have the right nesting.</p>
<p>Besides passing the constructed &quot;File::Finder&quot; object to &quot;File::Finder::find&quot; directly as a &quot;wanted&quot; routine or an options hash, you can also call &quot;find&quot; implictly, with &quot;in&quot;. &quot;in&quot; provides a list of starting points, and returns all filenames that match the criteria.</p>
<p>For example, a list of all names in /tmp can be generated simply with:</p>

<pre> my @names = File::Finder-&gt;in(&quot;/tmp&quot;);
</pre>
<p>For more flexibility, use &quot;collect&quot; to execute an arbitrary block in a list context, concatenating all the results (similar to &quot;map&quot;):</p>

<pre>  my %sizes = File::Finder
    -&gt;collect(sub { $File::Find::name =&gt; -s _ }, &quot;/tmp&quot;);
</pre>
<p>That's all I can think of for now. The rest is in the detailed reference below.</p> <h3>META METHODS</h3>
<p>All of these methods can be used as class or instance methods, except &quot;new&quot;, which is usually not needed and is class only.</p>
<dl> 
<dt>new</dt> 
<dd>Not strictly needed, because any instance method called on a class will create a new object anyway.</dd> 
<dt>as_wanted</dt> 
<dd>Returns a subroutine suitable for passing to &quot;File::Find::find&quot; or &quot;File::Find::finddepth&quot; as the <i>wanted</i> routine. If the object is used in a place that wants a coderef, this happens automatically through overloading.</dd> 
<dt>as_options</dt> 
<dd>Returns a hashref suitable for passing to &quot;File::Find::find&quot; or &quot;File::Find::finddepth&quot; as the <i>options</i> hash. This is necessary if you want the meta-information to carry forward properly.</dd> 
<dt>in(@starting_points)</dt> 
<dd>Calls &quot;File::Find::find($self-&gt;as_options, @starting_points)&quot;, gathering the results, and returns the results as a list. At the moment, it also returns the count of those items in a scalar context. If that's useful, I'll maintain that.</dd> 
<dt>collect($coderef, @starting_points)</dt> 
<dd>Calls $coderef in a list context for each of the matching items, gathering and concatenating the results, and returning the results as a list.  <pre>  my $f = File::Finder-&gt;type('f');
  my %sizes = $f-&gt;collect(sub { $File::Find::name, -s _ }, &quot;/tmp&quot;);
    </pre> <p>In fact, &quot;in&quot; is implemented by calling &quot;collect&quot; with a coderef of just &quot;sub { $File::Find::name }&quot;.</p> </dd>
</dl> <h3>STEPS</h3>
<p>See File::Finder::Steps.</p> <h3>SPEED</h3>
<p>All the steps can have a compile-time and run-time component. As much work is done during compile-time as possible. Runtime consists of a simple linear pass executing a series of closures representing the individual steps (not method calls). It is hoped that this will produce a speed that is within a factor of 2 or 3 of a handcrafted monolithic &quot;wanted&quot; routine.</p> <h2>SEE ALSO</h2>
<p>File::Finder::Steps, File::Find, find2perl, File::Find::Rule</p> <h2>BUGS</h2>
<p>Please report bugs to &quot;bug-File-Finder@rt.cpan.org&quot;.</p> <h2>AUTHOR</h2>
<p>Randal L. Schwartz, &lt;merlyn@stonehenge.com&gt;, with a tip of the hat to Richard Clamp for &quot;File::Find::Rule&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003,2004 by Randal L. Schwartz, Stonehenge Consulting Services, Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.2 or, at your option, any later version of Perl 5 you may have available.</p>

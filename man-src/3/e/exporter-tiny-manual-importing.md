---
title: "Exporter::Tiny::Manual::Importing(3)"
name: "exporter-tiny-manual-importing"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter-tiny-manual-importing/"
description: "Exporter::Tiny::Manual::Importing – importing from Exporter::Tiny-based modules"
---

<p>Exporter::Tiny::Manual::Importing – importing from Exporter::Tiny-based modules</p> <h2>DESCRIPTION</h2>
<p>For the purposes of this discussion we'll assume we have a module called &quot;MyUtils&quot; which exports functions called &quot;frobnicate&quot;, &quot;red&quot;, &quot;blue&quot;, and &quot;green&quot;. It has a tag set up called &quot;:colours&quot; which corresponds to &quot;red&quot;, &quot;blue&quot;, and &quot;green&quot;.</p>
<p>Many of these tricks may seem familiar from Sub::Exporter. That is intentional. Exporter::Tiny doesn't attempt to provide every feature of Sub::Exporter, but where it does it usually uses a fairly similar API.</p> <h3>Basic importing</h3>
<p>It's easy to import a single function from a module:</p>

<pre>   use MyUtils &quot;frobnicate&quot;;
</pre>
<p>Or a list of functions:</p>

<pre>   use MyUtils &quot;red&quot;, &quot;green&quot;;
</pre>
<p>Perl's qw() shorthand for a list of words is pretty useful:</p>

<pre>   use MyUtils qw( red green );
</pre>
<p>If the module defines tags, you can import them like this:</p>

<pre>   use MyUtils qw( :colours );
</pre>
<p>Or with a hyphen instead of a colon:</p>

<pre>   use MyUtils qw( -colours );
</pre>
<p>Hyphens are good because Perl will autoquote a bareword that follows them:</p>

<pre>   use MyUtils -colours;
</pre>
<p>And it's possible to mix function names and tags in the same list:</p>

<pre>   use MyUtils qw( frobnicate :colours );
</pre> <h3>Renaming imported functions</h3>
<p>It's possible to rename a function you're importing:</p>

<pre>   use MyUtils &quot;frobnicate&quot; =&gt; { -as =&gt; &quot;frob&quot; };
</pre>
<p>Or you can apply a prefix and/or suffix. The following imports the function and calls it &quot;my_frobinate_thing&quot;.</p>

<pre>   use MyUtils &quot;frobnicate&quot; =&gt; { -prefix =&gt; &quot;my_&quot;, -suffix =&gt; &quot;_thing&quot; };
</pre>
<p>You can apply a prefix/suffix to <b>all</b> functions you import by placing the hashref <b>first</b> in the import list. (This first hashref is referred to as the global options hash, and can do some special things.)</p>

<pre>   use MyUtils { prefix =&gt; &quot;my_&quot; }, &quot;frobnicate&quot;;
</pre>
<p>Did you notice that we used &quot;-prefix&quot; and &quot;-suffix&quot; in the normal options hash, but &quot;prefix&quot; and &quot;suffix&quot; (no hyphen) in the global options hash? That's a common pattern with this module.</p>
<p>You can import the same function multiple times with different names:</p>

<pre>   use MyUtils
      &quot;frobnicate&quot; =&gt; { -as =&gt; &quot;frob&quot; },
      &quot;frobnicate&quot; =&gt; { -as =&gt; &quot;frbnct&quot; };
</pre>
<p>Tags can take the &quot;-prefix&quot; and &quot;-suffix&quot; options too. The following imports &quot;colour_red&quot;, &quot;colour_green&quot;, and &quot;colour_blue&quot;:</p>

<pre>   use MyUtils -colours =&gt; { -prefix =&gt; &quot;colour_&quot; };
</pre>
<p>You can also set &quot;-as&quot; to be a coderef to generate a function name. This imports functions called &quot;RED&quot;, &quot;GREEN&quot;, and &quot;BLUE&quot;:</p>

<pre>   use MyUtils -colours =&gt; { -as =&gt; sub { uc($_[0]) } };
</pre>
<p>Note that it doesn't make sense to use &quot;-as&quot; with a tag unless you're doing this coderef thing. Coderef &quot;as&quot; also works in the global options hash.</p> <h3>DO NOT WANT!</h3>
<p>Sometimes you want to supply a list of functions you <b>don't</b> want to import. To do that, prefix the function with a bang. This imports everything except &quot;frobnicate&quot;:</p>

<pre>   use MyUtils qw( -all !frobnicate );
</pre>
<p>You can add the bang prefix to tags too. This will import everything except the colours.</p>

<pre>   use MyUtils qw( -all !:colours );
</pre>
<p>Negated imports always &quot;win&quot;, so the following will not import &quot;frobnicate&quot;, no matter how many times you repeat it...</p>

<pre>   use MyUtils qw( !frobnicate frobnicate frobnicate frobnicate );
</pre> <h3>Importing by regexp</h3>
<p>Here's how you could import all functions beginning with an &quot;f&quot;:</p>

<pre>   use MyUtils qw( /^F/i );
</pre>
<p>Or import everything except functions beginning with a &quot;z&quot;:</p>

<pre>   use MyUtils qw( -all !/^Z/i );
</pre>
<p>Note that regexps are always supplied as <i>strings</i> starting with &quot;/&quot;, and not as quoted regexp references (&quot;qr/.../&quot;).</p> <h3>Import functions into another package</h3>
<p>Occasionally you need to import functions not into your own package, but into a different package. You can do that like this:</p>

<pre>   use MyUtils { into =&gt; &quot;OtherPkg&quot; }, &quot;frobnicate&quot;;
   
   OtherPkg::frobincate(...);
</pre>
<p>However, Import::Into will probably provide you with a better approach which doesn't just work with Exporter::Tiny, but <b>all</b> exporters.</p> <h3>Lexical subs on Perl 5.37.2 and above</h3>
<p>Often you want to make use of an exported function, but don't want it to &quot;pollute&quot; your namespace.</p>
<p>On newer versions of Perl, Exporter::Tiny can use &quot;export_lexically&quot; from builtin to give you lexical versions of exports.</p>

<pre>   {
      use MyUtils -lexical, &quot;frobnicate&quot;;
      
      frobnicate(...);  # ok
   }
   
   frobnicate(...);  # not ok
</pre>
<p>This functionality should be considered <b>EXPERIMENTAL</b> until &quot;export_lexically&quot; is included in a stable release of Perl.</p> <h3>Lexical subs on Perl older than 5.37.2</h3>
<p>If you install Lexical::Var, then lexical imports should work on versions of Perl as old as 5.12.</p> <h3>Importing into a hash</h3>
<p>Another way of avoiding polluting your namespace with imports is to import into a hash.</p>

<pre>   my %U;
   use MyUtils { into =&gt; \%U };
   
   ...
   $U{frobnicate}-&gt;(...);
</pre> <h3>Unimporting</h3>
<p>You can unimport the functions that MyUtils added to your namespace:</p>

<pre>   no MyUtils;
</pre>
<p>Or just specific ones:</p>

<pre>   no MyUtils qw(frobnicate);
</pre>
<p>If you renamed a function when you imported it, you should unimport by the new name:</p>

<pre>   use MyUtils frobnicate =&gt; { -as =&gt; &quot;frob&quot; };
   ...;
   no MyUtils &quot;frob&quot;;
</pre>
<p>Unimporting using tags and regexps should mostly do what you want.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>Overwriting existing sub '%s::%s' with sub '%s' exported by </b><b>%s</b></dt> 
<dd>A warning issued if Exporter::Tiny is asked to export a symbol which will result in an existing sub being overwritten. This warning can be suppressed using either of the following:  <pre>   use MyUtils { replace =&gt; 1 }, &quot;frobnicate&quot;;
   use MyUtils &quot;frobnicate&quot; =&gt; { -replace =&gt; 1 };
    </pre> <p>Or can be upgraded to a fatal error:</p>  <pre>   use MyUtils { replace =&gt; &quot;die&quot; }, &quot;frobnicate&quot;;
   use MyUtils &quot;frobnicate&quot; =&gt; { -replace =&gt; &quot;die&quot; };
    </pre> </dd> 
<dt><b>Refusing to overwrite existing sub '%s::%s' with sub '%s' exported by </b><b>%s</b></dt> 
<dd>The fatal version of the above warning.</dd> 
<dt><b>Could not find sub '%s' exported by </b><b>%s</b></dt> 
<dd>You requested to import a sub which the package does not provide.</dd> 
<dt><b>Cannot provide an -as option for tags</b></dt> 
<dd>Because a tag may provide more than one function, it does not make sense to request a single name for it. Instead use &quot;-prefix&quot; or &quot;-suffix&quot;.</dd> 
<dt><b>Passing options to unimport '%s' makes no sense</b></dt> 
<dd>When you import a sub, it occasionally makes sense to pass some options for it. However, when unimporting, options do nothing, so this warning is issued.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;https://exportertiny.github.io/&gt;.</p>
<p>Exporter::Shiny, Exporter::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017, 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

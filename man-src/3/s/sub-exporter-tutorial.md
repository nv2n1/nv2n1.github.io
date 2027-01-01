---
title: "Sub::Exporter::Tutorial(3)"
name: "sub-exporter-tutorial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-exporter-tutorial/"
description: "Sub::Exporter::Tutorial – a friendly guide to exporting with Sub::Exporter"
---

<p>Sub::Exporter::Tutorial – a friendly guide to exporting with Sub::Exporter</p> <h2>VERSION</h2>
<p>version 0.990</p> <h2>DESCRIPTION</h2> <h3>What's an Exporter?</h3>
<p>When you &quot;use&quot; a module, first it is required, then its &quot;import&quot; method is called. The Perl documentation tells us that the following two lines are equivalent:</p>

<pre>  use Module LIST;
  BEGIN { require Module; Module-&gt;import(LIST); }
</pre>
<p>The method named &quot;import&quot; is the module's <i>exporter</i>, it exports functions and variables into its caller's namespace.</p> <h3>The Basics of Sub::Exporter</h3>
<p>Sub::Exporter builds a custom exporter which can then be installed into your module. It builds this method based on configuration passed to its &quot;setup_exporter&quot; method.</p>
<p>A very basic use case might look like this:</p>

<pre>  package Addition;
  use Sub::Exporter;
  Sub::Exporter::setup_exporter({ exports =&gt; [ qw(plus) ]});
  sub plus { my ($x, $y) = @_; return $x + $y; }
</pre>
<p>This would mean that when someone used your Addition module, they could have its &quot;plus&quot; routine imported into their package:</p>

<pre>  use Addition qw(plus);
  my $z = plus(2, 2); # this works, because now plus is in the main package
</pre>
<p>That syntax to set up the exporter, above, is a little verbose, so for the simple case of just naming some exports, you can write this:</p>

<pre>  use Sub::Exporter -setup =&gt; { exports =&gt; [ qw(plus) ] };
</pre>
<p>...which is the same as the original example -- except that now the exporter is built and installed at compile time. Well, that and you typed less.</p> <h3>Using Export Groups</h3>
<p>You can specify whole groups of things that should be exportable together. These are called groups. Exporter calls these tags. To specify groups, you just pass a &quot;groups&quot; key in your exporter configuration:</p>

<pre>  package Food;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ qw(apple banana beef fluff lox rabbit) ],
    groups  =&gt; {
      fauna  =&gt; [ qw(beef lox rabbit) ],
      flora  =&gt; [ qw(apple banana) ],
    }
  };
</pre>
<p>Now, to import all that delicious foreign meat, your consumer needs only to write:</p>

<pre>  use Food qw(:fauna);
  use Food qw(-fauna);
</pre>
<p>Either one of the above is acceptable. A colon is more traditional, but barewords with a leading colon can't be enquoted by a fat arrow. We'll see why that matters later on.</p>
<p>Groups can contain other groups. If you include a group name (with the leading dash or colon) in a group definition, it will be expanded recursively when the exporter is called. The exporter will <b>not</b> recurse into the same group twice while expanding groups.</p>
<p>There are two special groups: &quot;all&quot; and &quot;default&quot;. The &quot;all&quot; group is defined for you and contains all exportable subs. You can redefine it, if you want to export only a subset when all exports are requested. The &quot;default&quot; group is the set of routines to export when nothing specific is requested. By default, there is no &quot;default&quot; group.</p> <h3>Renaming Your Imports</h3>
<p>Sometimes you want to import something, but you don't like the name as which it's imported. Sub::Exporter can rename your imports for you. If you wanted to import &quot;lox&quot; from the Food package, but you don't like the name, you could write this:</p>

<pre>  use Food lox =&gt; { -as =&gt; 'salmon' };
</pre>
<p>Now you'd get the &quot;lox&quot; routine, but it would be called salmon in your package. You can also rename entire groups by using the &quot;prefix&quot; option:</p>

<pre>  use Food -fauna =&gt; { -prefix =&gt; 'cute_little_' };
</pre>
<p>Now you can call your &quot;cute_little_rabbit&quot; routine. (You can also call &quot;cute_little_beef&quot;, but that hardly seems as enticing.)</p>
<p>When you define groups, you can include renaming.</p>

<pre>  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ qw(apple banana beef fluff lox rabbit) ],
    groups  =&gt; {
      fauna  =&gt; [ qw(beef lox), rabbit =&gt; { -as =&gt; 'coney' } ],
    }
  };
</pre>
<p>A prefix on a group like that does the right thing. This is when it's useful to use a dash instead of a colon to indicate a group: you can put a fat arrow between the group and its arguments, then.</p>

<pre>  use Food -fauna =&gt; { -prefix =&gt; 'lovely_' };
  eat( lovely_coney ); # this works
</pre>
<p>Prefixes also apply recursively. That means that this code works:</p>

<pre>  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ qw(apple banana beef fluff lox rabbit) ],
    groups  =&gt; {
      fauna   =&gt; [ qw(beef lox), rabbit =&gt; { -as =&gt; 'coney' } ],
      allowed =&gt; [ -fauna =&gt; { -prefix =&gt; 'willing_' }, 'banana' ],
    }
  };
  ...
  use Food -allowed =&gt; { -prefix =&gt; 'any_' };
  $dinner = any_willing_coney; # yum!
</pre>
<p>Groups can also be passed a &quot;-suffix&quot; argument.</p>
<p>Finally, if the &quot;-as&quot; argument to an exported routine is a reference to a scalar, a reference to the routine will be placed in that scalar.</p> <h3>Building Subroutines to Order</h3>
<p>Sometimes, you want to export things that you don't have on hand. You might want to offer customized routines built to the specification of your consumer; that's just good business! With Sub::Exporter, this is easy.</p>
<p>To offer subroutines to order, you need to provide a generator when you set up your exporter. A generator is just a routine that returns a new routine. perlref is talking about these when it discusses closures and function templates. The canonical example of a generator builds a unique incrementor; here's how you'd do that with Sub::Exporter;</p>

<pre>  package Package::Counter;
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ counter =&gt; sub { my $i = 0; sub { $i++ } } ],
    groups  =&gt; { default =&gt; [ qw(counter) ] },
  };
</pre>
<p>Now anyone can use your Package::Counter module and he'll receive a &quot;counter&quot; in his package. It will count up by one, and will never interfere with anyone else's counter.</p>
<p>This isn't very useful, though, unless the consumer can explain what he wants. This is done, in part, by supplying arguments when importing. The following example shows how a generator can take and use arguments:</p>

<pre>  package Package::Counter;
  sub _build_counter {
    my ($class, $name, $arg) = @_;
    $arg ||= {};
    my $i = $arg-&gt;{start} || 0;
    return sub { $i++ };
  }
  use Sub::Exporter -setup =&gt; {
    exports =&gt; [ counter =&gt; \'_build_counter' ],
    groups  =&gt; { default =&gt; [ qw(counter) ] },
  };
</pre>
<p>Now, the consumer can (if he wants) specify a starting value for his counter:</p>

<pre>  use Package::Counter counter =&gt; { start =&gt; 10 };
</pre>
<p>Arguments to a group are passed along to the generators of routines in that group, but Sub::Exporter arguments -- anything beginning with a dash -- are never passed in. When groups are nested, the arguments are merged as the groups are expanded.</p>
<p>Notice, too, that in the example above, we gave a reference to a method <i>name</i> rather than a method <i>implementation</i>. By giving the name rather than the subroutine, we make it possible for subclasses of our &quot;Package::Counter&quot; module to replace the &quot;_build_counter&quot; method.</p>
<p>When a generator is called, it is passed four parameters:</p>
<ul> <li>the invocant on which the exporter was called</li> <li>the name of the export being generated (not the name it's being installed as)</li> <li>the arguments supplied for the routine</li> <li>the collection of generic arguments</li>
</ul>
<p>The fourth item is the last major feature that hasn't been covered.</p> <h3>Argument Collectors</h3>
<p>Sometimes you will want to accept arguments once that can then be available to any subroutine that you're going to export. To do this, you specify collectors, like this:</p>

<pre>  package Menu::Airline
  use Sub::Exporter -setup =&gt; {
    exports =&gt;  ... ,
    groups  =&gt;  ... ,
    collectors =&gt; [ qw(allergies ethics) ],
  };
</pre>
<p>Collectors look like normal exports in the import call, but they don't do anything but collect data which can later be passed to generators. If the module was used like this:</p>

<pre>  use Menu::Airline allergies =&gt; [ qw(peanuts) ], ethics =&gt; [ qw(vegan) ];
</pre>
<p>...the consumer would get a salad. Also, all the generators would be passed, as their fourth argument, something like this:</p>

<pre>  { allerges =&gt; [ qw(peanuts) ], ethics =&gt; [ qw(vegan) ] }
</pre>
<p>Generators may have arguments in their definition, as well. These must be code refs that perform validation of the collected values. They are passed the collection value and may return true or false. If they return false, the exporter will throw an exception.</p> <h3>Generating Many Routines in One Scope</h3>
<p>Sometimes it's useful to have multiple routines generated in one scope. This way they can share lexical data which is otherwise unavailable. To do this, you can supply a generator for a group which returns a hashref of names and code references. This generator is passed all the usual data, and the group may receive the usual &quot;-prefix&quot; or &quot;-suffix&quot; arguments.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Sub::Exporter for complete documentation and references to other exporters</dd>
</dl> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

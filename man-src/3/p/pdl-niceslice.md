---
title: "PDL::NiceSlice(3)"
name: "pdl-niceslice"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-niceslice/"
description: "PDL::NiceSlice – toward a nicer slicing syntax for PDL"
---

<p>PDL::NiceSlice – toward a nicer slicing syntax for PDL</p> <h2>SYNOPSIS</h2>
<pre><code>  use PDL::NiceSlice;
  $x(1:4) .= 2;             # concise syntax for ranges
  print $y((0),1:$end);     # use variables in the slice expression
  $x-&gt;transpose-&gt;(($pos-1)) .= 0; # default method syntax
  $idx = long 1, 7, 3, 0;   # an ndarray of indices
  $x(-3:2:2,$idx) += 3;     # mix explicit indexing and ranges
  $x-&gt;clump(1,2)-&gt;(0:30);   # 'default method' syntax
  $x(myfunc(0,$var),1:4)++; # when using functions in slice expressions
                            # use parentheses around args!
  $y = $x(*3);              # Add dummy dimension of order 3
  # modifiers are specified in a ;-separated trailing block
  $x($x!=3;?)++;            # short for $x-&gt;where($x!=3)++
  $x(0:1114;_) .= 0;        # short for $x-&gt;flat-&gt;(0:1114)
  $y = $x(0:-1:3;|);        # short for $x(0:-1:3)-&gt;sever
  $n = sequence 3,1,4,1;
  $y = $n(;-);              # drop all dimensions of size 1 (AKA squeeze)
  $y = $n(0,0;-|);          # squeeze *and* sever
  $c = $x(0,3,0;-);         # more compact way of saying $x((0),(3),(0))</code></pre><p>A longer example:</p><pre><code>  use PDL::LiteF;
  use PDL::NiceSlice;
  $x = sequence(10);
  print "\n",'source $x'.'((4)) translated -&gt; $x((4))',"\n";
  print "Result ",$x((4)),"\n\n";
  print 'alternative syntax: $x-&gt;'.'((4)) translated -&gt; $x-&gt;((4))',"\n\n";
  print 'source $x'.'(1:4) .= 2; translated -&gt; $x(1:4) .= 2;',"\n"; # rewritten
  ($tmp = $x(1:4)) .= 2;
  print "Result: $x","\n\n";
  # The arglist is split at commas but commas within
  # matched brackets are protected. That should allow
  # function invocations etc within the arglist:
  print '$x'.'(1:end(0,22)) -&gt; $x(1:end(0,22))',"\n\n";
  print "recursive invocation is also supported:\n";
  print '$x'.'(1,$y'.'(0:22)) -&gt; $x(1,$y(0:22))',"\n\n";
  no PDL::NiceSlice; # switches off source filtering
  print 'Source $x'.'(1:4) translation -&gt; $x(1:4)',"\n\n"; # should be untouched</code></pre><h2>DESCRIPTION</h2>
<p>Slicing is a basic, extremely common operation, and PDL's &quot;slice&quot; in PDL::Slices method would be cumbersome to use in many cases. &quot;PDL::NiceSlice&quot; rectifies that by incorporating new slicing syntax directly into the language via a perl <i>source filter</i> (see perlfilter). NiceSlice adds no new functionality, only convenient syntax.</p>
<p>NiceSlice is loaded automatically in the perldl shell, but (to avoid conflicts with other modules) must be loaded explicitly in standalone perl/PDL scripts (see below). If you prefer not to use a prefilter on your standalone scripts, you can use the &quot;slice&quot; in PDL::Slices method in those scripts, rather than the more compact NiceSlice constructs.</p> <h2>Use in scripts and &quot;perldl&quot; shell</h2>
<p>The new slicing syntax can be switched on and off in scripts and perl modules by using or unloading &quot;PDL::NiceSlice&quot;.</p>
<p>But now back to scripts and modules. Everything after &quot;use PDL::NiceSlice&quot; will be translated and you can use the new slicing syntax. Source filtering will continue until the end of the file is encountered. You can stop sourcefiltering before the end of the file by issuing a &quot;no PDL::NiceSlice&quot; statement.</p>
<p>Here is an example:</p>

<pre>  use PDL::NiceSlice;
  # this code will be translated
  # and you can use the new slicing syntax
  no PDL::NiceSlice;
  # this code won't
  # and the new slicing syntax will raise errors!
</pre>
<p>See also Filter::Simple and <i>example</i> in this distribution for further examples.</p>
<p>NOTE: Unlike &quot;normal&quot; modules you need to include a &quot;use PDL::NiceSlice&quot; call in each and every file that contains code that uses the new slicing syntax. Imagine the following situation: a file <i>test0.pl</i></p>

<pre>   # start test0.pl
   use PDL;
   use PDL::NiceSlice;
   $x = sequence 10;
   print $x(0:4),&quot;\n&quot;;
   require 'test1.pl';
   # end test0.pl
</pre>
<p>that &quot;require&quot;s a second file <i>test1.pl</i></p>

<pre>   # begin test1.pl
   $aa = sequence 11;
   print $aa(0:7),&quot;\n&quot;;
   1;
   # end test1.pl
</pre>
<p>Following conventional perl wisdom everything should be alright since we &quot;use&quot;d &quot;PDL&quot; and &quot;PDL::NiceSlice&quot; already from within <i>test0.pl</i> and by the time <i>test1.pl</i> is &quot;require&quot;d things should be defined and imported, etc. A quick test run will, however, produce something like the following:</p>

<pre>  perl test0.pl
 [0 1 2 3 4]
 syntax error at test1.pl line 3, near &quot;0:&quot;
 Compilation failed in require at test0.pl line 7.
</pre>
<p>This can be fixed by adding the line</p>

<pre>  use PDL::NiceSlice;
</pre>
<p>&quot;before&quot; the code in <i>test1.pl</i> that uses the new slicing syntax (to play safe just include the line near the top of the file), e.g.</p>

<pre>   # begin corrected test1.pl
   use PDL::NiceSlice;
   $aa = sequence 11;
   print $aa(0:7),&quot;\n&quot;;
   1;
   # end test1.pl
</pre>
<p>Now things proceed more smoothly</p>

<pre>  perl test0.pl
 [0 1 2 3 4]
 [0 1 2 3 4 5 6 7]
</pre>
<p>Note that we don't need to issue &quot;use PDL&quot; again. &quot;PDL::NiceSlice&quot; is a somewhat <i>funny</i> module in that respect. It is a consequence of the way source filtering works in Perl (see also the IMPLEMENTATION section below).</p> <h3>evals and &quot;PDL::NiceSlice&quot;</h3>
<p>Due to &quot;PDL::NiceSlice&quot; being a source filter it won't work in the usual way within evals. The following will <i>not</i> do what you want:</p>

<pre>  $x = sequence 10;
  eval &lt;&lt; 'EOE';
  use PDL::NiceSlice;
  $y = $x(0:5);
  EOE
  print $y;
</pre>
<p>Instead say:</p>

<pre>  use PDL::NiceSlice;
  $x = sequence 10;
  eval &lt;&lt; 'EOE';
  $y = $x(0:5);
  EOE
  print $y;
</pre>
<p>Source filters <i>must</i> be executed at compile time to be effective. And &quot;PDL::NiceSlice&quot; is just a source filter (although it is not necessarily obvious for the casual user).</p> <h2>The new slicing syntax</h2>
<p>Using &quot;PDL::NiceSlice&quot; slicing ndarrays becomes so much easier since, first of all, you don't need to make explicit method calls. No</p>

<pre>  $pdl-&gt;slice(....);
</pre>
<p>calls, etc. Instead, &quot;PDL::NiceSlice&quot; introduces two ways in which to slice ndarrays without too much typing:</p>
<ul> <li>using parentheses directly following a scalar variable name, for example  <pre>   $c = $y(0:-3:4,(0));
    </pre> </li> <li>using the so called <i>default method</i> invocation in which the ndarray object is treated as if it were a reference to a subroutine (see also perlref). Take this example that slices an ndarray that is part of a perl list @b:  <pre>  $c = $b[0]-&gt;(0:-3:4,(0));
    </pre> </li>
</ul>
<p>The format of the argument list is the same for both types of invocation and will be explained in more detail below.</p> <h3>Parentheses following a scalar variable name</h3>
<p>An arglist in parentheses following directly after a scalar variable name that is <i>not</i> preceded by &quot;&amp;&quot; will be resolved as a slicing command, e.g.</p>

<pre>  $x(1:4) .= 2;         # only use this syntax on ndarrays
  $sum += $x(,(1));
</pre>
<p>However, if the variable name is immediately preceded by a &quot;&amp;&quot;, for example</p>

<pre>  &amp;$x(4,5);
</pre>
<p>it will not be interpreted as a slicing expression. Rather, to avoid interfering with the current subref syntax, it will be treated as an invocation of the code reference $x with argumentlist &quot;(4,5)&quot;.</p>
<p>The $x(ARGS) syntax collides in a minor way with the perl syntax. In particular, ``foreach $var(LIST)'' appears like a PDL slicing call. NiceSlice avoids translating the ``for $var(LIST)'' and ``foreach $var(LIST)'' constructs for this reason. Since you can't use just any old lvalue expression in the 'foreach' 'for' constructs -- only a real perl scalar will do -- there's no functionality lost. If later versions of perl accept ``foreach &lt;lvalue-expr&gt; (LIST)'', then you can use the code ref syntax, below, to get what you want.</p> <h3>The <i>default method</i> syntax</h3>
<p>The second syntax that will be recognized is what I called the <i>default method</i> syntax. It is the method arrow &quot;-&gt;&quot; directly followed by an open parenthesis, e.g.</p>

<pre>  $x-&gt;transpose-&gt;(($pos)) .= 0;
</pre>
<p>Note that this conflicts with the use of normal code references, since you can write in plain Perl</p>

<pre>  $sub = sub { print join ',', @_ };
  $sub-&gt;(1,'a');
</pre>
<p>NOTE: Once &quot;use PDL::NiceSlice&quot; is in effect (you can always switch it off with a line &quot;no PDL::NiceSlice;&quot; anywhere in the script) the source filter will incorrectly replace the above call to $sub with an invocation of the slicing method. This is one of the pitfalls of using a source filter that doesn't know anything about the runtime type of a variable (cf. the Implementation section).</p>
<p>This shouldn't be a major problem in practice; a simple workaround is to use the &quot;&amp;&quot;-way of calling subrefs, e.g.:</p>

<pre>  $sub = sub { print join ',', @_ };
  &amp;$sub(1,'a');
</pre> <h3>When to use which syntax?</h3>
<p>Why are there two different ways to invoke slicing? The first syntax $x(args) doesn't work with chained method calls. E.g.</p>

<pre>  $x-&gt;xchg(0,1)(0);
</pre>
<p>won't work. It can <i>only</i> be used directly following a valid perl variable name. Instead, use the <i>default method</i> syntax in such cases:</p>

<pre>  $x-&gt;transpose-&gt;(0);
</pre>
<p>Similarly, if you have a list of ndarrays @pdls:</p>

<pre>  $y = $pdls[5]-&gt;(0:-1);
</pre> <h3>The argument list</h3>
<p>The argument list is a comma separated list. Each argument specifies how the corresponding dimension in the ndarray is sliced. In contrast to usage of the &quot;slice&quot; in PDL::Slices method the arguments should <i>not</i> be quoted. Rather freely mix literals (1,3,etc), perl variables and function invocations, e.g.</p>

<pre>  $x($pos-1:$end,myfunc(1,3)) .= 5;
</pre>
<p>There can even be other slicing commands in the arglist:</p>

<pre>  $x(0:-1:$pdl($step)) *= 2;
</pre>
<p>NOTE: If you use function calls in the arglist make sure that you use parentheses around their argument lists. Otherwise the source filter will get confused since it splits the argument list on commas that are not protected by parentheses. Take the following example:</p>

<pre>  sub myfunc { return 5*$_[0]+$_[1] }
  $x = sequence 10;
  $sl = $x(0:myfunc 1, 2);
  print $sl;
 PDL barfed: Error in slice:Too many dims in slice
 Caught at file /usr/local/bin/perldl, line 232, pkg main
</pre>
<p>The simple fix is</p>

<pre>  $sl = $x(0:myfunc(1, 2));
  print $sl;
 [0 1 2 3 4 5 6 7]
</pre>
<p>Note that using prototypes in the definition of myfunc does not help. At this stage the source filter is simply not intelligent enough to make use of this information. So beware of this subtlety.</p>
<p>Another pitfall to be aware of: currently, you can't use the conditional operator in slice expressions (i.e., &quot;?:&quot;, since the parser confuses them with ranges). For example, the following will cause an error:</p>

<pre>  $x = sequence 10;
  $y = rand &gt; 0.5 ? 0 : 1; # this one is ok
  print $x($y ? 1 : 2);    # error !
 syntax error at (eval 59) line 3, near &quot;1,
</pre>
<p>For the moment, just try to stay clear of the conditional operator in slice expressions (or provide us with a patch to the parser to resolve this issue ;).</p> <h3>Modifiers</h3>
<p>Following a suggestion originally put forward by Karl Glazebrook the latest versions of &quot;PDL::NiceSlice&quot; implement <i>modifiers</i> in slice expressions. Modifiers are convenient shorthands for common variations on PDL slicing. The general syntax is</p>

<pre>    $pdl(&lt;slice&gt;;&lt;modifier&gt;)
</pre>
<p>Four modifiers are currently implemented:</p>
<ul> <li>&quot;_&quot; : <i>flatten</i> the ndarray before applying the slice expression. Here is an example  <pre>   $y = sequence 3, 3;
   print $y(0:-2;_); # same as $y-&gt;flat-&gt;(0:-2)
 [0 1 2 3 4 5 6 7]
    </pre> <p>which is quite different from the same slice expression without the modifier</p>  <pre>   print $y(0:-2);
 [
  [0 1]
  [3 4]
  [6 7]
 ]
    </pre> </li> <li>&quot;|&quot; : sever the link to the ndarray, e.g.  <pre>   $x = sequence 10;
   $y = $x(0:2;|)++;  # same as $x(0:2)-&gt;sever++
   print $y;
 [1 2 3]
   print $x; # check if $x has been modified
 [0 1 2 3 4 5 6 7 8 9]
    </pre> </li> <li>&quot;?&quot; : short hand to indicate that this is really a where expression <p>As expressions like</p>  <pre>  $x-&gt;where($x&gt;5)
    </pre> <p>are used very often you can write that shorter as</p>  <pre>  $x($x&gt;5;?)
    </pre> <p>With the &quot;?&quot;-modifier the expression preceding the modifier is <i>not</i> really a slice expression (e.g. ranges are not allowed) but rather an expression as required by the where method. For example, the following code will raise an error:</p>  <pre>  $x = sequence 10;
  print $x(0:3;?);
 syntax error at (eval 70) line 3, near &quot;0:&quot;
    </pre> <p>That's about all there is to know about this one.</p> </li> <li>&quot;-&quot; : <i>squeeze</i> out any singleton dimensions. In less technical terms: reduce the number of dimensions (potentially) by deleting all dims of size 1. It is equivalent to doing a reshape(-1). That can be very handy if you want to simplify the results of slicing operations:  <pre>  $x = ones 3, 4, 5;
  $y = $x(1,0;-); # easier to type than $x((1),(0))
  print $y-&gt;info;
 PDL: Double D [5]
    </pre> <p>It also provides a unique opportunity to have smileys in your code! Yes, PDL gives new meaning to smileys.</p> </li>
</ul> <h3>Combining modifiers</h3>
<p>Several modifiers can be used in the same expression, e.g.</p>

<pre>  $c = $x(0;-|); # squeeze and sever
</pre>
<p>Other combinations are just as useful, e.g. &quot;;_|&quot; to flatten and sever. The sequence in which modifiers are specified is not important.</p>
<p>A notable exception is the &quot;where&quot; modifier (&quot;?&quot;) which must not be combined with other flags (let me know if you see a good reason to relax this rule).</p>
<p>Repeating any modifier will raise an error:</p>

<pre>  $c = $x(-1:1;|-|); # will cause error
 NiceSlice error: modifier | used twice or more
</pre>
<p>Modifiers are still a new and experimental feature of &quot;PDL::NiceSlice&quot;. I am not sure how many of you are actively using them. <i>Please do so and experiment with the syntax</i>. I think modifiers are very useful and make life a lot easier. Feedback is welcome as usual. The modifier syntax will likely be further tuned in the future but we will attempt to ensure backwards compatibility whenever possible.</p> <h3>Argument formats</h3>
<p>In slice expressions you can use ranges and secondly, ndarrays as 1D index lists (although compare the description of the &quot;?&quot;-modifier above for an exception).</p>
<ul> <li>ranges <p>You can access ranges using the usual &quot;:&quot; separated format:</p>  <pre>  $x($start:$stop:$step) *= 4;
    </pre> <p>Note that you can omit the trailing step which then defaults to 1. Double colons (&quot;::&quot;) are not allowed to avoid clashes with Perl's namespace syntax. So if you want to use steps different from the default you have to also at least specify the stop position. Examples:</p>  <pre>  $x(::2);   # this won't work (in the way you probably intended)
  $x(:-1:2); # this will select every 2nd element in the 1st dim
    </pre> <p>Just as with &quot;slice&quot; in PDL::Slices negative indices count from the end of the dimension backwards with -1 being the last element. If the start index is larger than the stop index the resulting ndarray will have the elements in reverse order between these limits:</p>  <pre>  print $x(-2:0:2);
 [8 6 4 2 0]
    </pre> <p>A single index just selects the given index in the slice</p>  <pre>  print $x(5);
 [5]
    </pre> <p>Note, however, that the corresponding dimension is not removed from the resulting ndarray but rather reduced to size 1:</p>  <pre>  print $x(5)-&gt;info
 PDL: Double D [1]
    </pre> <p>If you want to get completely rid of that dimension enclose the index in parentheses (again similar to the &quot;slice&quot; in PDL::Slices syntax):</p>  <pre>  print $x((5));
 5
    </pre> <p>In this particular example a 0D ndarray results. Note that this syntax is only allowed with a single index. All these will be errors:</p>  <pre>  print $x((0,4));  # will work but not in the intended way
  print $x((0:4));  # compile time error
    </pre> <p>An empty argument selects the whole dimension, in this example all of the first dimension:</p>  <pre>  print $x(,(0));
    </pre> <p>Alternative ways to select a whole dimension are</p>  <pre>  $x = sequence 5, 5; 
  print $x(:,(0));
  print $x(0:-1,(0));
  print $x(:-1,(0));
  print $x(0:,(0));
    </pre> <p>Arguments for trailing dimensions can be omitted. In that case these dimensions will be fully kept in the sliced ndarray:</p>  <pre>  $x = random 3,4,5;
  print $x-&gt;info;
 PDL: Double D [3,4,5]
  print $x((0))-&gt;info;
 PDL: Double D [4,5]
  print $x((0),:,:)-&gt;info;  # a more explicit way
 PDL: Double D [4,5]
  print $x((0),,)-&gt;info;    # similar
 PDL: Double D [4,5]
    </pre> </li> <li>dummy dimensions <p>As in &quot;slice&quot; in PDL::Slices, you can insert a dummy dimension by preceding a single index argument with '*'. A lone '*' inserts a dummy dimension of order 1; a '*' followed by a number inserts a dummy dimension of that order.</p> </li> <li>ndarray index lists <p>The second way to select indices from a dimension is via 1D ndarrays of indices. A simple example:</p>  <pre>  $x = random 10;
  $idx = long 3,4,7,0;
  $y = $x($idx);
    </pre> <p>This way of selecting indices was previously only possible using &quot;dice&quot; in PDL::Slices (&quot;PDL::NiceSlice&quot; attempts to unify the &quot;slice&quot; and &quot;dice&quot; interfaces). Note that the indexing ndarrays must be 1D or 0D. Higher dimensional ndarrays as indices will raise an error:</p>  <pre>  $x = sequence 5, 5;
  $idx2 = ones 2,2;
  $sum = $x($idx2)-&gt;sum;
 ndarray must be &lt;= 1D at /home/XXXX/.perldlrc line 93
    </pre> <p>Note that using index ndarrays is not as efficient as using ranges. If you can represent the indices you want to select using a range use that rather than an equivalent index ndarray. In particular, memory requirements are increased with index ndarrays (and execution time <i>may</i> be longer). That said, if an index ndarray is the way to go use it!</p> </li>
</ul>
<p>As you might have expected ranges and index ndarrays can be freely mixed in slicing expressions:</p>

<pre>  $x = random 5, 5;
  $y = $x(-1:2,pdl(3,0,1));
</pre> <h3>ndarrays as indices in ranges</h3>
<p>You can use ndarrays to specify indices in ranges. No need to turn them into proper perl scalars with the new slicing syntax. However, make sure they contain not more than one element! Otherwise a runtime error will be triggered. First a couple of examples that illustrate proper usage:</p>

<pre>  $x = sequence 5, 5;
  $rg = pdl(1,-1,3);
  print $x($rg(0):$rg(1):$rg(2),2);
 [
  [11 14]
 ]
  print $x($rg+1,:$rg(0));
 [
  [2 0 4]
  [7 5 9]
 ]
</pre>
<p>The next one raises an error</p>

<pre>  print $x($rg+1,:$rg(0:1));
 multielement ndarray where only one allowed at XXX/Core.pm line 1170.
</pre>
<p>The problem is caused by using the 2-element ndarray $rg(0:1) as the stop index in the second argument &quot;:$rg(0:1)&quot; that is interpreted as a range by &quot;PDL::NiceSlice&quot;. You <i>can</i> use multielement ndarrays as index ndarrays as described above but not in ranges. And &quot;PDL::NiceSlice&quot; treats any expression with unprotected &quot;:&quot;'s as a range. <i>Unprotected</i> means as usual <i>&quot;not occurring between matched parentheses&quot;</i>.</p> <h2>IMPLEMENTATION</h2>
<p>&quot;PDL::NiceSlice&quot; exploits the ability of Perl to use source filtering (see also perlfilter). A source filter basically filters (or rewrites) your perl code before it is seen by the compiler. &quot;PDL::NiceSlice&quot; searches through your Perl source code and when it finds the new slicing syntax it rewrites the argument list appropriately and splices a call to the &quot;slice&quot; method using the modified arg list into your perl code. You can see how this works in the perldl shell by switching on reporting (see above how to do that).</p> <h2>BUGS</h2> <h3>Conditional operator</h3>
<p>The conditional operator can't be used in slice expressions (see above).</p> <h3>The &quot;DATA&quot; file handle</h3>
<p><i>Note</i>: To avoid clobbering the &quot;DATA&quot; filehandle &quot;PDL::NiceSlice&quot; switches itself off when encountering the &quot;__END__&quot; or &quot;__DATA__&quot; tokens. This should not be a problem for you unless you use &quot;SelfLoader&quot; to load PDL code including the new slicing from that section. It is even desirable when working with Inline::Pdlpp, see below.</p> <h3>Possible interaction with Inline::Pdlpp</h3>
<p>There is currently an undesired interaction between &quot;PDL::NiceSlice&quot; and Inline::Pdlpp. Since PP code generally contains expressions of the type $var() (to access ndarrays, etc) &quot;PDL::NiceSlice&quot; recognizes those <i>incorrectly</i> as slice expressions and does its substitutions. This is not a problem if you use the &quot;DATA&quot; section for your Pdlpp code -- the recommended place for Inline code anyway. In that case &quot;PDL::NiceSlice&quot; will have switched itself off before encountering any Pdlpp code (see above):</p>

<pre>    # use with Inline modules
  use PDL;
  use PDL::NiceSlice;
  use Inline Pdlpp;
  $x = sequence(10);
  print $x(0:5);
  __END__
  __Pdlpp__
  ... inline stuff
</pre>
<p>Otherwise switch &quot;PDL::NiceSlice&quot; explicitly off around the Inline::Pdlpp code:</p>

<pre>  use PDL::NiceSlice;
  $x = sequence 10;
  $x(0:3)++;
  $x-&gt;inc;
  no PDL::NiceSlice; # switch off before Pdlpp code
  use Inline Pdlpp =&gt; &quot;Pdlpp source code&quot;;
</pre>
<p>The cleaner solution is to always stick with the &quot;DATA&quot; way of including your &quot;Inline&quot; code as in the first example. That way you keep your nice Perl code at the top and all the ugly Pdlpp stuff etc at the bottom.</p> <h3>Bug reports</h3>
<p>Feedback and bug reports are welcome. Please include an example that demonstrates the problem. Log bug reports in the PDL issues tracker at &lt;https://github.com/PDLPorters/pdl/issues&gt; or send them to the pdl-devel mailing list (see &lt;http://pdl.perl.org/?page=mailing-lists&gt;).</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, 2002 Christian Soeller. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as PDL itself (see &lt;http://pdl.perl.org&gt;).</p>

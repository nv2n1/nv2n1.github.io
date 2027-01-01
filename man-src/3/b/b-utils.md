---
title: "B::Utils(3)"
name: "b-utils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-utils/"
description: "B::Utils – Helper functions for op tree manipulation"
---

<p>B::Utils – Helper functions for op tree manipulation</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>INSTALLATION</h2>
<p>To install this module, run the following commands:</p>

<pre>    perl Makefile.PL
    make
    make test
    make install
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use B::Utils;</code></pre><h2>OP METHODS</h2>
<dl> 
<dt>&quot;$op-&gt;oldname&quot;</dt> 
<dd>Returns the name of the op, even if it is currently optimized to null. This helps you understand the structure of the op tree.</dd> 
<dt>&quot;$op-&gt;kids&quot;</dt> 
<dd>Returns an array of all this op's non-null children, in order.</dd> 
<dt>&quot;$op-&gt;parent&quot;</dt> 
<dd>Returns the parent node in the op tree, if possible. Currently &quot;possible&quot; means &quot;if the tree has already been optimized&quot;; that is, if we're during a &quot;CHECK&quot; block. (and hence, if we have valid &quot;next&quot; pointers.) <p>In the future, it may be possible to search for the parent before we have the &quot;next&quot; pointers in place, but it'll take me a while to figure out how to do that.</p> <p>Warning: Since 5.21.2 B comes with its own version of B::OP::parent which returns either B::NULL or the real parent when ccflags contains -DPERL_OP_PARENT. In this case rather use $op-&gt;_parent.</p> </dd> 
<dt>&quot;$op-&gt;ancestors&quot;</dt> 
<dd>Returns all parents of this node, recursively. The list is ordered from younger/closer parents to older/farther parents.</dd> 
<dt>&quot;$op-&gt;descendants&quot;</dt> 
<dd>Returns all children of this node, recursively. The list is unordered.</dd> 
<dt>&quot;$op-&gt;siblings&quot;</dt> 
<dd>Returns all younger siblings of this node. The list is ordered from younger/closer siblings to older/farther siblings.</dd> 
<dt>&quot;$op-&gt;previous&quot;</dt> 
<dd>Like &quot; $op-&gt;next &quot;, but not quite.</dd> 
<dt>&quot;$op-&gt;stringify&quot;</dt> 
<dd>Returns a nice stringification of an opcode.</dd> 
<dt>&quot;$op-&gt;as_opgrep_pattern(%options)&quot;</dt> 
<dd>From the op tree it is called on, as_opgrep_pattern() generates a data structure suitable for use as a condition pattern for the opgrep() function described below in detail. <i>Beware</i>: When using such generated patterns, there may be false positives: The pattern will most likely not match <i>only</i> the op tree it was generated from since by default, not all properties of the op are reproduced. <p>You can control which properties of the op to include in the pattern by passing named arguments. The default behaviour is as if you passed in the following options:</p>  <pre>  my $pattern = $op-&gt;as_opgrep_pattern(
    attributes          =&gt; [qw(name flags)],
    max_recursion_depth =&gt; undef,
  );
    </pre> <p>So obviously, you can set &quot;max_recursion_depth&quot; to a number to limit the maximum depth of recursion into the op tree. Setting it to 0 will limit the dump to the current op.</p> <p>&quot;attributes&quot; is a list of attributes to include in the produced pattern. The attributes that can be checked against in this way are:</p>  <pre>  name targ type seq flags private pmflags pmpermflags.
    </pre> </dd>
</dl> <h2>EXPORTABLE FUNCTIONS</h2>
<dl> 
<dt>&quot;all_starts&quot;</dt> 
 
<dt>&quot;all_roots&quot;</dt> 
<dd>Returns a hash of all of the starting ops or root ops of optrees, keyed to subroutine name; the optree for main program is simply keyed to &quot;__MAIN__&quot;. <p><b>Note</b>: Certain &quot;dangerous&quot; stashes are not scanned for subroutines: the list of such stashes can be found in @B::Utils::bad_stashes. Feel free to examine and/or modify this to suit your needs. The intention is that a simple program which uses no modules other than &quot;B&quot; and &quot;B::Utils&quot; would show no addition symbols.</p> <p>This does <b>not</b> return the details of ops in anonymous subroutines compiled at compile time. For instance, given</p>  <pre>    $a = sub { ... };
    </pre> <p>the subroutine will not appear in the hash. This is just as well, since they're anonymous... If you want to get at them, use...</p> </dd> 
<dt>&quot;anon_subs&quot;</dt> 
<dd>This returns an array of hash references. Each element has the keys &quot;start&quot; and &quot;root&quot;. These are the starting and root ops of all of the anonymous subroutines in the program.</dd> 
<dt>&quot;recalc_sub_cache&quot;</dt> 
<dd>If PL_sub_generation has changed or you have some other reason to want to force the re-examination of the optrees, everywhere, call this function.</dd> 
<dt>&quot;walkoptree_simple($op, \&amp;callback, [$data])&quot;</dt> 
<dd>The &quot;B&quot; module provides various functions to walk the op tree, but they're all rather difficult to use, requiring you to inject methods into the &quot;B::OP&quot; class. This is a very simple op tree walker with more expected semantics. <p>All the &quot;walk&quot; functions set $B::Utils::file, $B::Utils::line, and $B::Utils::sub to the appropriate values of file, line number, and sub name in the program being examined.</p> </dd> 
<dt>&quot;walkoptree_filtered($op, \&amp;filter, \&amp;callback, [$data])&quot;</dt> 
<dd>This is much the same as &quot;walkoptree_simple&quot;, but will only call the callback if the &quot;filter&quot; returns true. The &quot;filter&quot; is passed the op in question as a parameter; the &quot;opgrep&quot; function is fantastic for building your own filters.</dd> 
<dt>&quot;walkallops_simple(\&amp;callback, [$data])&quot;</dt> 
<dd>This combines &quot;walkoptree_simple&quot; with &quot;all_roots&quot; and &quot;anon_subs&quot; to examine every op in the program. $B::Utils::sub is set to the subroutine name if you're in a subroutine, &quot;__MAIN__&quot; if you're in the main program and &quot;__ANON__&quot; if you're in an anonymous subroutine.</dd> 
<dt>&quot;walkallops_filtered(\&amp;filter, \&amp;callback, [$data])&quot;</dt> 
<dd>Same as above, but filtered.</dd> 
<dt>&quot;opgrep(\%conditions, @ops)&quot;</dt> 
<dd>Returns the ops which meet the given conditions. The conditions should be specified like this:  <pre>    @barewords = opgrep(
                        { name =&gt; &quot;const&quot;, private =&gt; OPpCONST_BARE },
                        @ops
                       );
    </pre> <p>where the first argument to opgrep() is the condition to be matched against the op structure. We'll henceforth refer to it as an op-pattern.</p> <p>You can specify alternation by giving an arrayref of values:</p>  <pre>    @svs = opgrep ( { name =&gt; [&quot;padsv&quot;, &quot;gvsv&quot;] }, @ops)
    </pre> <p>And you can specify inversion by making the first element of the arrayref a &quot;!&quot;. (Hint: if you want to say &quot;anything&quot;, say &quot;not nothing&quot;: &quot;[&quot;!&quot;]&quot;)</p> <p>You may also specify the conditions to be matched in nearby ops as nested patterns.</p>  <pre>    walkallops_filtered(
        sub { opgrep( {name =&gt; &quot;exec&quot;,
                       next =&gt; {
                                 name    =&gt; &quot;nextstate&quot;,
                                 sibling =&gt; { name =&gt; [qw(! exit warn die)] }
                               }
                      }, @_)},
        sub {
              carp(&quot;Statement unlikely to be reached&quot;);
              carp(&quot;\t(Maybe you meant system() when you said exec()?)\n&quot;);
        }
    )
    </pre> <p>Get that?</p> <p>Here are the things that can be tested in this way:</p>  <pre>        name targ type seq flags private pmflags pmpermflags
        first other last sibling next pmreplroot pmreplstart pmnext
    </pre> <p>Additionally, you can use the &quot;kids&quot; keyword with an array reference to match the result of a call to &quot;$op-&gt;kids()&quot;. An example use is given in the documentation for &quot;op_or&quot; below.</p> <p>For debugging, you can have many properties of an op that is currently being matched against a given condition dumped to STDERR by specifying &quot;dump =&quot; 1&gt; in the condition's hash reference.</p> <p>If you match a complex condition against an op tree, you may want to extract a specific piece of information from the tree if the condition matches. This normally entails manually walking the tree a second time down to the op you wish to extract, investigate or modify. Since this is tedious duplication of code and information, you can specify a special property in the pattern of the op you wish to extract to capture the sub-op of interest. Example:</p>  <pre>  my ($result) = opgrep(
    { name =&gt; &quot;exec&quot;,
      next =&gt; { name    =&gt; &quot;nextstate&quot;,
                sibling =&gt; { name =&gt; [qw(! exit warn die)]
                             capture =&gt; &quot;notreached&quot;,
                           },
              }
    },
    $root_op
  );
  if ($result) {
    my $name = $result-&gt;{notreached}-&gt;name; # result is *not* the root op
    carp(&quot;Statement unlikely to be reached (op name: $name)&quot;);
    carp(&quot;\t(Maybe you meant system() when you said exec()?)\n&quot;);
  }
    </pre> <p>While the above is a terribly contrived example, consider the win for a deeply nested pattern or worse yet, a pattern with many disjunctions. If a &quot;capture&quot; property is found anywhere in the op pattern, opgrep() returns an unblessed hash reference on success instead of the tested op. You can tell them apart using Scalar::Util's blessed(). That hash reference contains all captured ops plus the tested root up as the hash entry &quot;$result-&gt;{op}&quot;. Note that you cannot use this feature with &quot;walkoptree_filtered&quot; since that function was specifically documented to pass the tested op itself to the callback.</p> <p>You cannot capture disjunctions, but that doesn't really make sense anyway.</p> </dd> 
<dt>&quot;opgrep( \@conditions, @ops )&quot;</dt> 
<dd>Same as above, except that you don't have to chain the conditions yourself. If you pass an array-ref, opgrep will chain the conditions for you using &quot;next&quot;. The conditions can either be strings (taken as op-names), or hash-refs, with the same testable conditions as given above.</dd> 
<dt>op_or( @conditions )</dt> 
<dd>Unlike the chaining of conditions done by &quot;opgrep&quot; itself if there are multiple conditions, this function creates a disjunction (&quot;$cond1 || $cond2 || ...&quot;) of the conditions and returns a structure (hash reference) that can be passed to opgrep as a single condition. <p>Example:</p>  <pre>  my $sub_structure = {
    name =&gt; 'helem',
    first =&gt; { name =&gt; 'rv2hv', },
    'last' =&gt; { name =&gt; 'const', },
  };
  my @ops = opgrep( {
      name =&gt; 'leavesub',
      first =&gt; {
        name =&gt; 'lineseq',
        kids =&gt; [,
          { name =&gt; 'nextstate', },
          op_or(
            {
              name =&gt; 'return',
              first =&gt; { name =&gt; 'pushmark' },
              last =&gt; $sub_structure,
            },
            $sub_structure,
          ),
        ],
      },
  }, $op_obj );
    </pre> <p>This example matches the code in a typical simplest-possible accessor method (albeit not down to the last bit):</p>  <pre>  sub get_foo { $_[0]-&gt;{foo} }
    </pre> <p>But by adding an alternation we can also match optional op layers. In this case, we optionally match a return statement, so the following implementation is also recognized:</p>  <pre>  sub get_foo { return $_[0]-&gt;{foo} }
    </pre> <p>Essentially, this is syntactic sugar for the following structure recognized by opgrep():</p>  <pre>  { disjunction =&gt; [@conditions] }
    </pre> </dd> 
<dt>carp(@args)</dt> 
 
<dt>croak(@args)</dt> 
<dd>Warn and die, respectively, from the perspective of the position of the op in the program. Sounds complicated, but it's exactly the kind of error reporting you expect when you're grovelling through an op tree.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h3>XS EXPORT</h3>
<p>This modules uses ExtUtils::Depends to export some useful functions for XS modules to use. To use those, include in your Makefile.PL:</p>

<pre>  my $pkg = ExtUtils::Depends-&gt;new(&quot;Your::XSModule&quot;, &quot;B::Utils&quot;);
  WriteMakefile(
    ... # your normal makefile flags
    $pkg-&gt;get_makefile_vars,
  );
</pre>
<p>Your XS module can now include <i>BUtils.h</i> and <i>BUtils_op.h</i>. To see document for the functions provided, use:</p>

<pre>  perldoc -m B::Utils::Install::BUtils.h
  perldoc -m B::Utils::Install::BUtils_op.h
</pre> <h2>AUTHOR</h2>
<p>Originally written by Simon Cozens, &quot;simon@cpan.org&quot; Maintained by Joshua ben Jore, &quot;jjore@cpan.org&quot;</p>
<p>Contributions from Mattia Barbon, Jim Cromie, Steffen Mueller, and Chia-liang Kao, Alexandr Ciornii, Reini Urban.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>B, B::Generate.</p>

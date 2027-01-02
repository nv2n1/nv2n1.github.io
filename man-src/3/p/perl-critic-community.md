---
title: "Perl::Critic::Community(3)"
name: "perl-critic-community"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-community/"
description: "Perl::Critic::Community – Community-inspired Perl::Critic policies"
---

<p>Perl::Critic::Community – Community-inspired Perl::Critic policies</p> <h2>SYNOPSIS</h2>
<pre><code>  $ perlcritic --theme community script.pl
  $ perlcritic --theme community lib/
  
  # .perlcriticrc
  theme = community
  severity = 1</code></pre><h2>DESCRIPTION</h2>
<p>A set of Perl::Critic policies to enforce the practices generally recommended by subsets of the Perl community, particularly on IRC. Formerly known as Perl::Critic::Freenode. Because this policy &quot;theme&quot; is designed to be used with zero configuration on the command line, some duplication will occur if it is used in combination with core Perl::Critic policies.</p> <h2>AFFILIATION</h2>
<p>This module has no functionality, but instead contains documentation for this distribution and acts as a means of pulling other modules into a bundle. All of the Policy modules contained herein will have an &quot;AFFILIATION&quot; section announcing their participation in this grouping.</p> <h2>POLICIES</h2>
<dl> 
<dt>Perl::Critic::Policy::Community::AmpersandSubCalls</dt> 
<dd>Don't use &quot;&amp;&quot; to call subroutines</dd> 
<dt>Perl::Critic::Policy::Community::ArrayAssignAref</dt> 
<dd>Don't assign an anonymous arrayref to an array</dd> 
<dt>Perl::Critic::Policy::Community::BarewordFilehandles</dt> 
<dd>Don't use bareword filehandles other than built-ins</dd> 
<dt>Perl::Critic::Policy::Community::ConditionalDeclarations</dt> 
<dd>Don't declare variables conditionally</dd> 
<dt>Perl::Critic::Policy::Community::ConditionalImplicitReturn</dt> 
<dd>Don't end a subroutine with a conditional block</dd> 
<dt>Perl::Critic::Policy::Community::DeprecatedFeatures</dt> 
<dd>Avoid features that have been deprecated or removed from Perl</dd> 
<dt>Perl::Critic::Policy::Community::DiscouragedModules</dt> 
<dd>Various modules discouraged from use</dd> 
<dt>Perl::Critic::Policy::Community::DollarAB</dt> 
<dd>Don't use $a or $b as variable names outside sort()</dd> 
<dt>Perl::Critic::Policy::Community::Each</dt> 
<dd>Don't use each() to iterate through a hash</dd> 
<dt>Perl::Critic::Policy::Community::EmptyReturn</dt> 
<dd>Don't use &quot;return&quot; with no arguments</dd> 
<dt>Perl::Critic::Policy::Community::IndirectObjectNotation</dt> 
<dd>Don't call methods indirectly</dd> 
<dt>Perl::Critic::Policy::Community::LexicalForeachIterator</dt> 
<dd>Don't use undeclared foreach loop iterators</dd> 
<dt>Perl::Critic::Policy::Community::LoopOnHash</dt> 
<dd>Don't loop over hashes</dd> 
<dt>Perl::Critic::Policy::Community::ModPerl</dt> 
<dd>Don't use &quot;mod_perl&quot; to write web applications</dd> 
<dt>Perl::Critic::Policy::Community::MultidimensionalArrayEmulation</dt> 
<dd>Don't use multidimensional array emulation</dd> 
<dt>Perl::Critic::Policy::Community::OpenArgs</dt> 
<dd>Always use the three-argument form of open()</dd> 
<dt>Perl::Critic::Policy::Community::OverloadOptions</dt> 
<dd>Don't use overload without specifying a bool overload and enabling fallback</dd> 
<dt>Perl::Critic::Policy::Community::PackageMatchesFilename</dt> 
<dd>Module files should declare a package matching the filename</dd> 
<dt>Perl::Critic::Policy::Community::POSIXImports</dt> 
<dd>Don't use POSIX without specifying an import list</dd> 
<dt>Perl::Critic::Policy::Community::PreferredAlternatives</dt> 
<dd>Various modules with preferred alternatives</dd> 
<dt>Perl::Critic::Policy::Community::Prototypes</dt> 
<dd>Don't use function prototypes</dd> 
<dt>Perl::Critic::Policy::Community::SplitQuotedPattern</dt> 
<dd>Quote the <b>split()</b> pattern argument with regex slashes</dd> 
<dt>Perl::Critic::Policy::Community::StrictWarnings</dt> 
<dd>Always use strict and warnings, or a module that imports these</dd> 
<dt>Perl::Critic::Policy::Community::Threads</dt> 
<dd>Interpreter-based threads are officially discouraged</dd> 
<dt>Perl::Critic::Policy::Community::Wantarray</dt> 
<dd>Don't write context-sensitive functions using wantarray()</dd> 
<dt>Perl::Critic::Policy::Community::WarningsSwitch</dt> 
<dd>Scripts should not use the &quot;-w&quot; switch on the shebang line</dd> 
<dt>Perl::Critic::Policy::Community::WhileDiamondDefaultAssignment</dt> 
<dd>Don't use &quot;while&quot; with implicit assignment to $_</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>All policies included are in the &quot;community&quot; theme. See the Perl::Critic documentation for how to make use of this.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Graham Knop (haarg)</dt> 
 
<dt>H.Merijn Brand (Tux)</dt> 
 
<dt>John SJ Anderson (genehack)</dt> 
 
<dt>Matt S Trout (mst)</dt> 
 
<dt>William Taylor (willt)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>

---
title: "Pod::Constants(3)"
name: "pod-constants"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-constants/"
description: "Pod::Constants – Include constants from POD"
---

<p>Pod::Constants – Include constants from POD</p> <h2>SYNOPSIS</h2>
<pre><code> our ($myvar, $VERSION, @myarray, $html, %myhash);
 use Pod::Constants -trim =&gt; 1,
     'Pod Section Name' =&gt; \$myvar,
     'Version' =&gt; sub { eval },
     'Some list' =&gt; \@myarray,
     html =&gt; \$html,
     'Some hash' =&gt; \%myhash;
 =head2 Pod Section Name
 This string will be loaded into $myvar
 =head2 Version
 # This is an example of using a closure.  $_ is set to the
 # contents of the paragraph.  In this example, "eval" is
 # used to execute this code at run time.
 $VERSION = 0.19;
 =head2 Some list
 Each line from this section of the file
 will be placed into a separate array element.
 For example, this is $myarray[2].
 =head2 Some hash
 This text will not go into the hash, because
 it doesn't look like a definition list.
     key1 =&gt; Some value (this will go into the hash)
     var2 =&gt; Some Other value (so will this)
     wtf = This won't make it in.
 =head2 %myhash's value after the above:
    ( key1 =&gt; "Some value (this will go into the hash)",
      var2 =&gt; "Some Other value (so will this)"          )
 =begin html &lt;p&gt;This text will be in $html&lt;/p&gt;
 =cut</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to specify those constants that should be documented in your POD, and pull them out a run time in a fairly arbitrary fashion.</p>
<p>Pod::Constants uses Pod::Parser to do the parsing of the source file. It has to open the source file it is called from, and does so directly either by lookup in %INC or by assuming it is $0 if the caller is &quot;main&quot; (or it can't find %INC{<b>caller()</b>})</p> <h3>ARBITARY DECISIONS</h3>
<p>I have made this code only allow the &quot;Pod Section Name&quot; to match `headN', `item', `for' and `begin' POD sections. If you have a good reason why you think it should match other POD sections, drop me a line and if I'm convinced I'll put it in the standard version.</p>
<p>For `for' and `begin' sections, only the first word is counted as being a part of the specifier, as opposed to `headN' and `item', where the entire rest of the line counts.</p> <h2>FUNCTIONS</h2> <h3>import(@args)</h3>
<p>This function is called when we are &quot;use&quot;'d. It determines the source file by inspecting the value of <b>caller()</b> or $0.</p>
<p>The form of @args is HOOK =&gt; $where.</p>
<p>$where may be a scalar reference, in which case the contents of the POD section called &quot;HOOK&quot; will be loaded into $where.</p>
<p>$where may be an array reference, in which case the contents of the array will be the contents of the POD section called &quot;HOOK&quot;, split into lines.</p>
<p>$where may be a hash reference, in which case any lines with a &quot;=&gt;&quot; symbol present will have everything on the left have side of the =&gt; operator as keys and everything on the right as values. You do not need to quote either, nor have trailing commas at the end of the lines.</p>
<p>$where may be a code reference (sub { }), in which case the sub is called when the hook is encountered. $_ is set to the value of the POD paragraph.</p>
<p>You may also specify the behaviour of whitespace trimming; by default, no trimming is done except on the HOOK names. Setting &quot;-trim =&gt; 1&quot; turns on a package &quot;global&quot; (until the next time import is called) that will trim the $_ sent for processing by the hook processing function (be it a given function, or the built-in array/hash splitters) for leading and trailing whitespace.</p>
<p>The name of HOOK is matched against any &quot;=head1&quot;, &quot;=head2&quot;, &quot;=item&quot;, &quot;=for&quot;, &quot;=begin&quot; value. If you specify the special hooknames &quot;*item&quot;, &quot;*head1&quot;, etc, then you will get a function that is run for every</p>
<p>Note that the supplied functions for array and hash splitting are exactly equivalent to fairly simple Perl blocks:</p>
<p>Array:</p>

<pre>  HOOK =&gt; sub { @array = split /\n/, $_ }
</pre>
<p>Hash:</p>

<pre>  HOOK =&gt; sub {
  %hash =
      (map { map { s/^\s+|\s+$//g; $_ } split /=&gt;/, $_ }
        (grep m/^
            ( (?:[^=]|=[^&gt;])+ )   # scan up to &quot;=&gt;&quot;
            =&gt;
            ( (?:[^=]|=[^&gt;])+ =? )# don't allow more &quot;=&gt;&quot;'s
            $/x, split /\n/, $_));
  }
</pre>
<p>Well, they're simple if you can grok map, a regular expression like that and a functional programming style. If you can't I'm sure it is probably voodoo to you.</p>
<p>Here's the procedural equivalent:</p>

<pre>  HOOK =&gt; sub {
     for my $line (split /\n/, $_) {
         my ($key, $value, $junk) = split /=&gt;/, $line;
         next if $junk;
         $key =~ s/^\s+|\s+$//g
         $value =~ s/^\s+|\s+$//g
         $hash{$key} = $value;
     }
  },
</pre> <h3>import_from_file($filename, @args)</h3>
<p>Very similar to straight &quot;import&quot;, but you specify the source filename explicitly.</p> <h3>add_hook(NAME =&gt; value)</h3>
<p>This function adds another hook, it is useful for dynamic updating of parsing through the document.</p>
<p>For an example, please see t/01-constants.t in the source distribution. More detailed examples will be added in a later release.</p> <h3>delete_hook(@list)</h3>
<p>Deletes the named hooks. Companion function to add_hook</p> <h3>CLOSURES AS DESTINATIONS</h3>
<p>If the given value is a ref CODE, then that function is called, with $_ set to the value of the paragraph. This can be very useful for applying your own custom mutations to the POD to change it from human readable text into something your program can use.</p>
<p>After I added this function, I just kept on thinking of cool uses for it. The nice, succinct code you can make with it is one of Pod::Constant's strongest features.</p>
<p>Below are some examples.</p> <h2>EXAMPLES</h2> <h3>Module Makefile.PL maintenance</h3>
<p>Tired of keeping those module Makefile.PL's up to date? Note: This method seems to break dh-make-perl.</p> <h3>Example Makefile.PL</h3>
<pre> eval &quot;use Pod::Constants&quot;;
 ($Pod::Constants::VERSION &gt;= 0.11)
     or die &lt;&lt;EOF
 ####
 ####  ERROR: This module requires Pod::Constants 0.11 or
 ####  higher to be installed.
 ####
 EOF
 my ($VERSION, $NAME, $PREREQ_PM, $ABSTRACT, $AUTHOR);
 Pod::Constants::import_from_file 
     (
      'MyTestModule.pm',
      'MODULE RELEASE' =&gt; sub { ($VERSION) = m/(\d+\.\d+)/ },
      'DEPENDENCIES' =&gt; ($PREREQ_PM = { }),
       -trim =&gt; 1,
      'NAME' =&gt; sub { $ABSTRACT=$_; ($NAME) = m/(\S+)/ },
      'AUTHOR' =&gt; \$AUTHOR,
     );
 WriteMakefile
     (
      'NAME'        =&gt; $NAME,
      'PREREQ_PM'        =&gt; $PREREQ_PM,
      'VERSION'          =&gt; $VERSION,
      ($] &gt;= 5.005 ?    ## Add these new keywords supported since 5.005
       (ABSTRACT         =&gt; $ABSTRACT,
        AUTHOR           =&gt; $AUTHOR) : ()),
     );
</pre> <h3>Corresponding Module</h3>
<pre> =head1 NAME
 MyTestModule - Demonstrate Pod::Constant's Makefile.PL usefulness
 =head2 MODULE RELEASE
 This is release 1.05 of this module.
 =head2 DEPENDENCIES
 The following modules are required to make this module:
    Some::Module =&gt; 0.02
 =head2 AUTHOR
 Ima Twat &lt;ima@twat.name&gt;
 =cut
 our $VERSION;
 use Pod::Constants -trim =&gt; 1,
     'MODULE RELEASE' =&gt; sub { ($VERSION) = m/(\d+\.\d+) or die };
</pre> <h2>AUTHOR</h2>
<p>Sam Vilain, &lt;samv@cpan.org&gt;</p>
<p>Maintained by Marius Gavrilescu, &lt;marius@ieval.ro&gt; since July 2015</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2001, 2002, 2007 Sam Vilain. All Rights Reserved.</p>
<p>Copyright (C) 2015-2016 by Marius Gavrilescu &lt;marius@ieval.ro&gt;.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the terms of the Perl Artistic License, version 2.</p>
<p>See the LICENSE file in the root of this distribution for a copy of the Perl Artistic License, version 2.</p> <h2>BUGS/TODO</h2>
<p>I keep thinking it would be nice to be able to import an =item list into an array or something, eg for a program argument list. But I'm not too sure how it would be all that useful in practice; you'd end up putting the function names for callbacks in the pod or something (perhaps not all that bad).</p>
<p>Would this be useful?</p>

<pre> Pod::Constants::import(Foo::SECTION =&gt; \$myvar);
</pre>
<p>Debug output is not very readable</p>

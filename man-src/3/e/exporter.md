---
title: "Exporter(3)"
name: "exporter"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exporter/"
description: "Exporter – Implements default import method for modules"
---

<p>Exporter – Implements default import method for modules</p> <h2>SYNOPSIS</h2>
<p>In module YourModule.pm:</p><pre><code>  package YourModule;
  use Exporter 'import';
  our @EXPORT_OK = qw(munge frobnicate);  # symbols to export on request</code></pre><p>or</p><pre><code>  package YourModule;
  require Exporter;
  our @ISA = qw(Exporter);  # inherit all of Exporter's methods
  our @EXPORT_OK = qw(munge frobnicate);  # symbols to export on request</code></pre><p>or</p><pre><code>  package YourModule;
  use parent 'Exporter';  # inherit all of Exporter's methods
  our @EXPORT_OK = qw(munge frobnicate);  # symbols to export on request</code></pre><p>In other files which wish to use "YourModule":</p><pre><code>  use YourModule qw(frobnicate);      # import listed symbols
  frobnicate ($left, $right)          # calls YourModule::frobnicate</code></pre><p>Take a look at "Good Practices" for some variants you will like to use in modern Perl code.</p><h2>DESCRIPTION</h2>
<p>The Exporter module implements an &quot;import&quot; method which allows a module to export functions and variables to its users' namespaces. Many modules use Exporter rather than implementing their own &quot;import&quot; method because Exporter provides a highly flexible interface, with an implementation optimised for the common case.</p>
<p>Perl automatically calls the &quot;import&quot; method when processing a &quot;use&quot; statement for a module. Modules and &quot;use&quot; are documented in perlfunc and perlmod. Understanding the concept of modules and how the &quot;use&quot; statement operates is important to understanding the Exporter.</p> <h3>How to Export</h3>
<p>The arrays @EXPORT and @EXPORT_OK in a module hold lists of symbols that are going to be exported into the users name space by default, or which they can request to be exported, respectively. The symbols can represent functions, scalars, arrays, hashes, or typeglobs. The symbols must be given by full name with the exception that the ampersand in front of a function is optional, e.g.</p>

<pre>  our @EXPORT    = qw(afunc $scalar @array);   # afunc is a function
  our @EXPORT_OK = qw(&amp;bfunc %hash *typeglob); # explicit prefix on &amp;bfunc
</pre>
<p>If you are only exporting function names it is recommended to omit the ampersand, as the implementation is faster this way.</p> <h3>Selecting What to Export</h3>
<p>Do <b>not</b> export method names!</p>
<p>Do <b>not</b> export anything else by default without a good reason!</p>
<p>Exports pollute the namespace of the module user. If you must export try to use @EXPORT_OK in preference to @EXPORT and avoid short or common symbol names to reduce the risk of name clashes.</p>
<p>Generally anything not exported is still accessible from outside the module using the &quot;YourModule::item_name&quot; (or &quot;$blessed_ref-&gt;method&quot;) syntax. By convention you can use a leading underscore on names to informally indicate that they are 'internal' and not for public use.</p>
<p>(It is actually possible to get private functions by saying:</p>

<pre>  my $subref = sub { ... };
  $subref-&gt;(@args);            # Call it as a function
  $obj-&gt;$subref(@args);        # Use it as a method
</pre>
<p>However if you use them for methods it is up to you to figure out how to make inheritance work.)</p>
<p>As a general rule, if the module is trying to be object oriented then export nothing. If it's just a collection of functions then @EXPORT_OK anything but use @EXPORT with caution. For function and method names use barewords in preference to names prefixed with ampersands for the export lists.</p>
<p>Other module design guidelines can be found in perlmod.</p> <h3>How to Import</h3>
<p>In other files which wish to use your module there are three basic ways for them to load your module and import its symbols:</p>
<dl> 
<dt>&quot;use YourModule;&quot;</dt> 
<dd>This imports all the symbols from YourModule's @EXPORT into the namespace of the &quot;use&quot; statement.</dd> 
<dt>&quot;use YourModule ();&quot;</dt> 
<dd>This causes perl to load your module but does not import any symbols.</dd> 
<dt>&quot;use YourModule qw(...);&quot;</dt> 
<dd>This imports only the symbols listed by the caller into their namespace. All listed symbols must be in your @EXPORT or @EXPORT_OK, else an error occurs. The advanced export features of Exporter are accessed like this, but with list entries that are syntactically distinct from symbol names.</dd>
</dl>
<p>Unless you want to use its advanced features, this is probably all you need to know to use Exporter.</p> <h2>Advanced Features</h2> <h3>Specialised Import Lists</h3>
<p>If any of the entries in an import list begins with !, : or / then the list is treated as a series of specifications which either add to or delete from the list of names to import. They are processed left to right. Specifications are in the form:</p>

<pre>    [!]name         This name only
    [!]:DEFAULT     All names in @EXPORT
    [!]:tag         All names in $EXPORT_TAGS{tag} anonymous array
    [!]/pattern/    All names in @EXPORT and @EXPORT_OK which match
</pre>
<p>A leading ! indicates that matching names should be deleted from the list of names to import. If the first specification is a deletion it is treated as though preceded by :DEFAULT. If you just want to import extra names in addition to the default set you will still need to include :DEFAULT explicitly.</p>
<p>e.g., <i>Module.pm</i> defines:</p>

<pre>    our @EXPORT      = qw(A1 A2 A3 A4 A5);
    our @EXPORT_OK   = qw(B1 B2 B3 B4 B5);
    our %EXPORT_TAGS = (T1 =&gt; [qw(A1 A2 B1 B2)], T2 =&gt; [qw(A1 A2 B3 B4)]);
</pre>
<p>Note that you cannot use tags in @EXPORT or @EXPORT_OK.</p>
<p>Names in EXPORT_TAGS must also appear in @EXPORT or @EXPORT_OK.</p>
<p>An application using Module can say something like:</p>

<pre>    use Module qw(:DEFAULT :T2 !B3 A3);
</pre>
<p>Other examples include:</p>

<pre>    use Socket qw(!/^[AP]F_/ !SOMAXCONN !SOL_SOCKET);
    use POSIX  qw(:errno_h :termios_h !TCSADRAIN !/^EXIT/);
</pre>
<p>Remember that most patterns (using //) will need to be anchored with a leading ^, e.g., &quot;/^EXIT/&quot; rather than &quot;/EXIT/&quot;.</p>
<p>You can say &quot;BEGIN { $Exporter::Verbose=1 }&quot; to see how the specifications are being processed and what is actually being imported into modules.</p> <h3>Exporting Without Using Exporter's import Method</h3>
<p>Exporter has a special method, 'export_to_level' which is used in situations where you can't directly call Exporter's import method. The export_to_level method looks like:</p>

<pre>    MyPackage-&gt;export_to_level(
        $where_to_export, $package, @what_to_export
    );
</pre>
<p>where $where_to_export is an integer telling how far up the calling stack to export your symbols, and @what_to_export is an array telling what symbols *to* export (usually this is @_). The $package argument is currently unused.</p>
<p>For example, suppose that you have a module, A, which already has an import function:</p>

<pre>    package A;
    our @ISA = qw(Exporter);
    our @EXPORT_OK = qw($b);
    sub import
    {
        $A::b = 1;     # not a very useful import method
    }
</pre>
<p>and you want to Export symbol $A::b back to the module that called package A. Since Exporter relies on the import method to work, via inheritance, as it stands <b>Exporter::import()</b> will never get called. Instead, say the following:</p>

<pre>    package A;
    our @ISA = qw(Exporter);
    our @EXPORT_OK = qw($b);
    sub import
    {
        $A::b = 1;
        A-&gt;export_to_level(1, @_);
    }
</pre>
<p>This will export the symbols one level 'above' the current package - ie: to the program or module that used package A.</p>
<p>Note: Be careful not to modify @_ at all before you call export_to_level - or people using your package will get very unexplained results!</p> <h3>Exporting Without Inheriting from Exporter</h3>
<p>By including Exporter in your @ISA you inherit an Exporter's <b>import()</b> method but you also inherit several other helper methods which you probably don't want and complicate the inheritance tree. To avoid this you can do:</p>

<pre>  package YourModule;
  use Exporter qw(import);
</pre>
<p>which will export Exporter's own <b>import()</b> method into YourModule. Everything will work as before but you won't need to include Exporter in @YourModule::ISA.</p>
<p>Note: This feature was introduced in version 5.57 of Exporter, released with perl 5.8.3.</p> <h3>Module Version Checking</h3>
<p>The Exporter module will convert an attempt to import a number from a module into a call to &quot;$module_name-&gt;VERSION($value)&quot;. This can be used to validate that the version of the module being used is greater than or equal to the required version.</p>
<p>For historical reasons, Exporter supplies a &quot;require_version&quot; method that simply delegates to &quot;VERSION&quot;. Originally, before &quot;UNIVERSAL::VERSION&quot; existed, Exporter would call &quot;require_version&quot;.</p>
<p>Since the &quot;UNIVERSAL::VERSION&quot; method treats the $VERSION number as a simple numeric value it will regard version 1.10 as lower than 1.9. For this reason it is strongly recommended that you use numbers with at least two decimal places, e.g., 1.09.</p> <h3>Managing Unknown Symbols</h3>
<p>In some situations you may want to prevent certain symbols from being exported. Typically this applies to extensions which have functions or constants that may not exist on some systems.</p>
<p>The names of any symbols that cannot be exported should be listed in the @EXPORT_FAIL array.</p>
<p>If a module attempts to import any of these symbols the Exporter will give the module an opportunity to handle the situation before generating an error. The Exporter will call an export_fail method with a list of the failed symbols:</p>

<pre>  @failed_symbols = $module_name-&gt;export_fail(@failed_symbols);
</pre>
<p>If the &quot;export_fail&quot; method returns an empty list then no error is recorded and all the requested symbols are exported. If the returned list is not empty then an error is generated for each symbol and the export fails. The Exporter provides a default &quot;export_fail&quot; method which simply returns the list unchanged.</p>
<p>Uses for the &quot;export_fail&quot; method include giving better error messages for some symbols and performing lazy architectural checks (put more symbols into @EXPORT_FAIL by default and then take them out if someone actually tries to use them and an expensive check shows that they are usable on that platform).</p> <h3>Tag Handling Utility Functions</h3>
<p>Since the symbols listed within %EXPORT_TAGS must also appear in either @EXPORT or @EXPORT_OK, two utility functions are provided which allow you to easily add tagged sets of symbols to @EXPORT or @EXPORT_OK:</p>

<pre>  our %EXPORT_TAGS = (foo =&gt; [qw(aa bb cc)], bar =&gt; [qw(aa cc dd)]);
  Exporter::export_tags('foo');     # add aa, bb and cc to @EXPORT
  Exporter::export_ok_tags('bar');  # add aa, cc and dd to @EXPORT_OK
</pre>
<p>Any names which are not tags are added to @EXPORT or @EXPORT_OK unchanged but will trigger a warning (with &quot;-w&quot;) to avoid misspelt tags names being silently added to @EXPORT or @EXPORT_OK. Future versions may make this a fatal error.</p> <h3>Generating Combined Tags</h3>
<p>If several symbol categories exist in %EXPORT_TAGS, it's usually useful to create the utility &quot;:all&quot; to simplify &quot;use&quot; statements.</p>
<p>The simplest way to do this is:</p>

<pre> our  %EXPORT_TAGS = (foo =&gt; [qw(aa bb cc)], bar =&gt; [qw(aa cc dd)]);
  # add all the other &quot;:class&quot; tags to the &quot;:all&quot; class,
  # deleting duplicates
  {
    my %seen;
    push @{$EXPORT_TAGS{all}},
      grep {!$seen{$_}++} @{$EXPORT_TAGS{$_}} foreach keys %EXPORT_TAGS;
  }
</pre>
<p><i>CGI.pm</i> creates an &quot;:all&quot; tag which contains some (but not really all) of its categories. That could be done with one small change:</p>

<pre>  # add some of the other &quot;:class&quot; tags to the &quot;:all&quot; class,
  # deleting duplicates
  {
    my %seen;
    push @{$EXPORT_TAGS{all}},
      grep {!$seen{$_}++} @{$EXPORT_TAGS{$_}}
        foreach qw/html2 html3 netscape form cgi internal/;
  }
</pre>
<p>Note that the tag names in %EXPORT_TAGS don't have the leading ':'.</p> <h3>&quot;AUTOLOAD&quot;ed Constants</h3>
<p>Many modules make use of &quot;AUTOLOAD&quot;ing for constant subroutines to avoid having to compile and waste memory on rarely used values (see perlsub for details on constant subroutines). Calls to such constant subroutines are not optimized away at compile time because they can't be checked at compile time for constancy.</p>
<p>Even if a prototype is available at compile time, the body of the subroutine is not (it hasn't been &quot;AUTOLOAD&quot;ed yet). perl needs to examine both the &quot;()&quot; prototype and the body of a subroutine at compile time to detect that it can safely replace calls to that subroutine with the constant value.</p>
<p>A workaround for this is to call the constants once in a &quot;BEGIN&quot; block:</p>

<pre>   package My ;
   use Socket ;
   foo( SO_LINGER );  ## SO_LINGER NOT optimized away; called at runtime
   BEGIN { SO_LINGER }
   foo( SO_LINGER );  ## SO_LINGER optimized away at compile time.
</pre>
<p>This forces the &quot;AUTOLOAD&quot; for &quot;SO_LINGER&quot; to take place before SO_LINGER is encountered later in &quot;My&quot; package.</p>
<p>If you are writing a package that &quot;AUTOLOAD&quot;s, consider forcing an &quot;AUTOLOAD&quot; for any constants explicitly imported by other packages or which are usually used when your package is &quot;use&quot;d.</p> <h2>Good Practices</h2> <h3>Declaring @EXPORT_OK and Friends</h3>
<p>When using &quot;Exporter&quot; with the standard &quot;strict&quot; and &quot;warnings&quot; pragmas, the &quot;our&quot; keyword is needed to declare the package variables @EXPORT_OK, @EXPORT, @ISA, etc.</p>

<pre>  our @ISA = qw(Exporter);
  our @EXPORT_OK = qw(munge frobnicate);
</pre>
<p>If backward compatibility for Perls <b>under</b> 5.6 is important, one must write instead a &quot;use vars&quot; statement.</p>

<pre>  use vars qw(@ISA @EXPORT_OK);
  @ISA = qw(Exporter);
  @EXPORT_OK = qw(munge frobnicate);
</pre> <h3>Playing Safe</h3>
<p>There are some caveats with the use of runtime statements like &quot;require Exporter&quot; and the assignment to package variables, which can be very subtle for the unaware programmer. This may happen for instance with mutually recursive modules, which are affected by the time the relevant constructions are executed.</p>
<p>The ideal way to never have to think about that is to use &quot;BEGIN&quot; blocks and the simple import method. So the first part of the &quot;SYNOPSIS&quot; code could be rewritten as:</p>

<pre>  package YourModule;
  use strict;
  use warnings;
  use Exporter 'import';
  BEGIN {
    our @EXPORT_OK = qw(munge frobnicate);  # symbols to export on request
  }
</pre>
<p>Or if you need to inherit from Exporter:</p>

<pre>  package YourModule;
  use strict;
  use warnings;
  BEGIN {
    require Exporter;
    our @ISA = qw(Exporter);  # inherit all of Exporter's methods
    our @EXPORT_OK = qw(munge frobnicate);  # symbols to export on request
  }
</pre>
<p>The &quot;BEGIN&quot; will assure that the loading of <i>Exporter.pm</i> and the assignments to @ISA and @EXPORT_OK happen immediately like &quot;use&quot;, leaving no room for something to get awry or just plain wrong.</p>
<p>With respect to loading &quot;Exporter&quot; and inheriting, there are alternatives with the use of modules like &quot;base&quot; and &quot;parent&quot;.</p>

<pre>  use base qw(Exporter);
  # or
  use parent qw(Exporter);
</pre>
<p>Any of these statements are nice replacements for &quot;BEGIN { require Exporter; our @ISA = qw(Exporter); }&quot; with the same compile-time effect. The basic difference is that &quot;base&quot; code interacts with declared &quot;fields&quot; while &quot;parent&quot; is a streamlined version of the older &quot;base&quot; code to just establish the IS-A relationship.</p>
<p>For more details, see the documentation and code of base and parent.</p>
<p>Another thorough remedy to that runtime vs. compile-time trap is to use Exporter::Easy, which is a wrapper of Exporter that allows all boilerplate code at a single gulp in the use statement.</p>

<pre>   use Exporter::Easy (
       OK =&gt; [ qw(munge frobnicate) ],
   );
   # @ISA setup is automatic
   # all assignments happen at compile time
</pre> <h3>What Not to Export</h3>
<p>You have been warned already in &quot;Selecting What to Export&quot; to not export:</p>
<ul> <li>method names (because you don't need to and that's likely to not do what you want),</li> <li>anything by default (because you don't want to surprise your users... badly)</li> <li>anything you don't need to (because less is more)</li>
</ul>
<p>There's one more item to add to this list. Do <b>not</b> export variable names. Just because &quot;Exporter&quot; lets you do that, it does not mean you should.</p>

<pre>  @EXPORT_OK = qw($svar @avar %hvar); # DON'T!
</pre>
<p>Exporting variables is not a good idea. They can change under the hood, provoking horrible effects at-a-distance that are too hard to track and to fix. Trust me: they are not worth it.</p>
<p>To provide the capability to set/get class-wide settings, it is best instead to provide accessors as subroutines or class methods instead.</p> <h2>SEE ALSO</h2>
<p>&quot;Exporter&quot; is definitely not the only module with symbol exporter capabilities. At CPAN, you may find a bunch of them. Some are lighter. Some provide improved APIs and features. Pick the one that fits your needs. The following is a sample list of such modules.</p>

<pre>    Exporter::Easy
    Exporter::Lite
    Exporter::Renaming
    Exporter::Tidy
    Sub::Exporter / Sub::Installer
    Perl6::Export / Perl6::Export::Attrs
</pre> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

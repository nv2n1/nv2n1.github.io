---
title: "Class::Load(3)"
name: "class-load"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-load/"
description: "Class::Load – A working (require \"Class::Name\") and more"
---

<p>Class::Load – A working (require &quot;Class::Name&quot;) and more</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>    use Class::Load ':all';
    try_load_class('Class::Name')
        or plan skip_all =&gt; "Class::Name required to run these tests";
    load_class('Class::Name');
    is_class_loaded('Class::Name');
    my $baseclass = load_optional_class('Class::Name::MightExist')
        ? 'Class::Name::MightExist'
        : 'Class::Name::Default';</code></pre><h2>DESCRIPTION</h2>
<p>&quot;require EXPR&quot; only accepts &quot;Class/Name.pm&quot; style module names, not &quot;Class::Name&quot;. How frustrating! For that, we provide &quot;load_class 'Class::Name'&quot;.</p>
<p>It's often useful to test whether a module can be loaded, instead of throwing an error when it's not available. For that, we provide &quot;try_load_class 'Class::Name'&quot;.</p>
<p>Finally, sometimes we need to know whether a particular class has been loaded. Asking %INC is an option, but that will miss inner packages and any class for which the filename does not correspond to the package name. For that, we provide &quot;is_class_loaded 'Class::Name'&quot;.</p> <h2>FUNCTIONS</h2> <h3>load_class Class::Name, \%options</h3>
<p>&quot;load_class&quot; will load &quot;Class::Name&quot; or throw an error, much like &quot;require&quot;.</p>
<p>If &quot;Class::Name&quot; is already loaded (checked with &quot;is_class_loaded&quot;) then it will not try to load the class. This is useful when you have inner packages which &quot;require&quot; does not check.</p>
<p>The %options hash currently accepts one key, &quot;-version&quot;. If you specify a version, then this subroutine will call &quot;Class::Name-&gt;VERSION( $options{-version} )&quot; internally, which will throw an error if the class's version is not equal to or greater than the version you requested.</p>
<p>This method will return the name of the class on success.</p> <h3>try_load_class Class::Name, \%options -&gt; (0|1, error message)</h3>
<p>Returns 1 if the class was loaded, 0 if it was not. If the class was not loaded, the error will be returned as a second return value in list context.</p>
<p>Again, if &quot;Class::Name&quot; is already loaded (checked with &quot;is_class_loaded&quot;) then it will not try to load the class. This is useful when you have inner packages which &quot;require&quot; does not check.</p>
<p>Like &quot;load_class&quot;, you can pass a &quot;-version&quot; in %options. If the version is not sufficient, then this subroutine will return false.</p> <h3>is_class_loaded Class::Name, \%options -&gt; 0|1</h3>
<p>This uses a number of heuristics to determine if the class &quot;Class::Name&quot; is loaded. There heuristics were taken from Class::MOP's old pure-perl implementation.</p>
<p>Like &quot;load_class&quot;, you can pass a &quot;-version&quot; in %options. If the version is not sufficient, then this subroutine will return false.</p> <h3>load_first_existing_class Class::Name, \%options, ...</h3>
<p>This attempts to load the first loadable class in the list of classes given. Each class name can be followed by an options hash reference.</p>
<p>If any one of the classes loads and passes the optional version check, that class name will be returned. If <i>none</i> of the classes can be loaded (or none pass their version check), then an error will be thrown.</p>
<p>If, when attempting to load a class, it fails to load because of a syntax error, then an error will be thrown immediately.</p> <h3>load_optional_class Class::Name, \%options -&gt; 0|1</h3>
<p>&quot;load_optional_class&quot; is a lot like &quot;try_load_class&quot;, but also a lot like &quot;load_class&quot;.</p>
<p>If the class exists, and it works, then it will return 1. If you specify a version in %options, then the version check must succeed or it will return 0.</p>
<p>If the class doesn't exist, and it appears to not exist on disk either, it will return 0.</p>
<p>If the class exists on disk, but loading from disk results in an error (e.g.: a syntax error), then it will &quot;croak&quot; with that error.</p>
<p>This is useful for using if you want a fallback module system, i.e.:</p>

<pre>    my $class = load_optional_class($foo) ? $foo : $default;
</pre>
<p>That way, if $foo does exist, but can't be loaded due to error, you won't get the behaviour of it simply not existing.</p> <h2>CAVEATS</h2>
<p>Because of some of the heuristics that this module uses to infer whether a module has been loaded, some false positives may occur in &quot;is_class_loaded&quot; checks (which are also performed internally in other interfaces) -- if a class has started to be loaded but then dies, it may appear that it has already been loaded, which can cause other things to make the wrong decision. Module::Runtime doesn't have this issue, but it also doesn't do some things that this module does -- for example gracefully handle packages that have been defined inline in the same file as another package.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;http://blog.fox.geek.nz/2010/11/searching-design-spec-for-ultimate.html&gt;</dt> 
<dd>This blog post is a good overview of the current state of the existing modules for loading other modules in various ways.</dd> 
<dt>&lt;http://blog.fox.geek.nz/2010/11/handling-optional-requirements-with.html&gt;</dt> 
<dd>This blog post describes how to handle optional modules with Class::Load.</dd> 
<dt>&lt;http://d.hatena.ne.jp/tokuhirom/20110202/1296598578&gt;</dt> 
<dd>This Japanese blog post describes why DBIx::Skinny now uses Class::Load over its competitors.</dd> 
<dt>Moose, Jifty, Prophet, etc</dt> 
<dd>This module was designed to be used anywhere you have &quot;if (eval &quot;require $module&quot;; 1)&quot;, which occurs in many large projects.</dd> 
<dt>Module::Runtime</dt> 
<dd>A leaner approach to loading modules</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Class-Load&gt; (or bug-Class-Load@rt.cpan.org &lt;mailto:bug-Class-Load@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore &lt;sartak at bestpractical.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Shawn Moore &lt;sartak@bestpractical.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Paul Howarth &lt;paul@city-fan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

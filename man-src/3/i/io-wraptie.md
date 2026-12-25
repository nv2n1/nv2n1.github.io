---
title: "IO::WrapTie(3)"
name: "io-wraptie"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-wraptie/"
description: "IO::WrapTie – wrap tieable objects in IO::Handle interface"
---

<p>IO::WrapTie – wrap tieable objects in IO::Handle interface</p>
<p>This is currently Alpha code, released for comments. <br/> Please give me your feedback!</p> <h2>SYNOPSIS</h2>
<p>First of all, you'll need tie(), so:</p><pre><code>   require 5.004;</code></pre><p>Function interface (experimental). Use this with any existing class...</p><pre><code>   use IO::WrapTie;
   use FooHandle;                  ### implements TIEHANDLE interface
   ### Suppose we want a "FooHandle-&gt;new(&amp;FOO_RDWR, 2)".
   ### We can instead say...
   $FH = wraptie('FooHandle', &amp;FOO_RDWR, 2);
   ### Now we can use...
   print $FH "Hello, ";            ### traditional operator syntax...
   $FH-&gt;print("world!\n");         ### ...and OO syntax as well!</code></pre><p>OO interface (preferred). You can inherit from the "Slave" in IO::WrapTie mixin to get a nifty new_tie() constructor...</p><pre><code>   #------------------------------
   package FooHandle;                        ### a class which can TIEHANDLE
   use IO::WrapTie;
   @ISA = qw(IO::WrapTie::Slave);            ### inherit new_tie()
   ...
   #------------------------------
   package main;
   $FH = FooHandle-&gt;new_tie(&amp;FOO_RDWR, 2);   ### $FH is an IO::WrapTie::Master
   print $FH "Hello, ";                      ### traditional operator syntax
   $FH-&gt;print("world!\n");                   ### OO syntax</code></pre><p>See IO::Scalar as an example. It also shows you how to create classes which work both with and without 5.004.</p><h2>DESCRIPTION</h2>
<p>Suppose you have a class &quot;FooHandle&quot;, where...</p>
<ul> <li>&quot;FooHandle&quot; does not inherit from IO::Handle. That is, it performs file handle-like I/O, but to something other than an underlying file descriptor. Good examples are IO::Scalar (for printing to a string) and IO::Lines (for printing to an array of lines).</li> <li>&quot;FooHandle&quot; implements the &quot;TIEHANDLE&quot; interface (see perltie). That is, it provides methods &quot;TIEHANDLE&quot;, &quot;GETC&quot;, &quot;PRINT&quot;, &quot;PRINTF&quot;, &quot;READ&quot;, and &quot;READLINE&quot;.</li> <li>&quot;FooHandle&quot; implements the traditional OO interface of FileHandle and IO::Handle. i.e., it contains methods like &quot;getline&quot;, &quot;read&quot;, &quot;print&quot;, &quot;seek&quot;, &quot;tell&quot;, &quot;eof&quot;, etc.</li>
</ul>
<p>Normally, users of your class would have two options:</p>
<ul> <li><b>Use only OO syntax,</b> and forsake named I/O operators like &quot;print&quot;.</li> <li><b>Use with tie,</b> and forsake treating it as a first-class object (i.e., class-specific methods can only be invoked through the underlying object via &quot;tied&quot;... giving the object a &quot;split personality&quot;).</li>
</ul>
<p>But now with IO::WrapTie, you can say:</p>

<pre>    $WT = wraptie('FooHandle', &amp;FOO_RDWR, 2);
    $WT-&gt;print(&quot;Hello, world\n&quot;);   ### OO syntax
    print $WT &quot;Yes!\n&quot;;             ### Named operator syntax too!
    $WT-&gt;weird_stuff;               ### Other methods!
</pre>
<p>And if you're authoring a class like &quot;FooHandle&quot;, just have it inherit from &quot;IO::WrapTie::Slave&quot; and that first line becomes even prettier:</p>

<pre>    $WT = FooHandle-&gt;new_tie(&amp;FOO_RDWR, 2);
</pre>
<p><b>The bottom line:</b> now, almost any class can look and work exactly like an IO::Handle and be used both with OO and non-OO file handle syntax.</p> <h2>HOW IT ALL WORKS</h2> <h3>The data structures</h3>
<p>Consider this example code, using classes in this distribution:</p>

<pre>    use IO::Scalar;
    use IO::WrapTie;
    $WT = wraptie('IO::Scalar',\$s);
    print $WT &quot;Hello, &quot;;
    $WT-&gt;print(&quot;world!\n&quot;);
</pre>
<p>In it, the &quot;wraptie&quot; function creates a data structure as follows:</p>

<pre>                          * $WT is a blessed reference to a tied filehandle
              $WT           glob; that glob is tied to the &quot;Slave&quot; object.
               |          * You would do all your i/o with $WT directly.
               |
               |
               |     ,---isa--&gt; IO::WrapTie::Master &gt;--isa--&gt; IO::Handle
               V    /
        .-------------.
        |             |
        |             |   * Perl i/o operators work on the tied object,
        |  &quot;Master&quot;   |     invoking the C&lt;TIEHANDLE&gt; methods.
        |             |   * Method invocations are delegated to the tied
        |             |     slave.
        `-------------'
               |
    tied(*$WT) |     .---isa--&gt; IO::WrapTie::Slave
               V    /
        .-------------.
        |             |
        |   &quot;Slave&quot;   |   * Instance of FileHandle-like class which doesn't
        |             |     actually use file descriptors, like IO::Scalar.
        |  IO::Scalar |   * The slave can be any kind of object.
        |             |   * Must implement the C&lt;TIEHANDLE&gt; interface.
        `-------------'
</pre>
<p><i>NOTE:</i> just as an IO::Handle is really just a blessed reference to a <i>traditional</i> file handle glob. So also, an &quot;IO::WrapTie::Master&quot; is really just a blessed reference to a file handle glob <i>which has been tied to some &quot;slave&quot; class.</i></p> <h3>How &quot;wraptie&quot; works</h3>
<dl> 
<dt>1.</dt> 
<dd>The call to function &quot;wraptie(SLAVECLASS, TIEARGS...)&quot; is passed onto IO::WrapTie::Master::new(). Note that class &quot;IO::WrapTie::Master&quot; is a subclass of IO::Handle.</dd> 
<dt>2.</dt> 
<dd>The &quot;IO::WrapTie::Master-&gt;new&quot; method creates a new IO::Handle object, re-blessed into class &quot;IO::WrapTie::Master&quot;. This object is the <i>master</i>, which will be returned from the constructor. At the same time...</dd> 
<dt>3.</dt> 
<dd>The &quot;new&quot; method also creates the <i>slave</i>: this is an instance of &quot;SLAVECLASS&quot; which is created by tying the master's IO::Handle to &quot;SLAVECLASS&quot; via &quot;tie&quot;. This call to &quot;tie&quot; creates the slave in the following manner:</dd> 
<dt>4.</dt> 
<dd>Class &quot;SLAVECLASS&quot; is sent the message &quot;TIEHANDLE&quot;; it will usually delegate this to &quot;SLAVECLASS-&gt;new(TIEARGS)&quot;, resulting in a new instance of &quot;SLAVECLASS&quot; being created and returned.</dd> 
<dt>5.</dt> 
<dd>Once both master and slave have been created, the master is returned to the caller.</dd>
</dl> <h3>How I/O operators work (on the master)</h3>
<p>Consider using an i/o operator on the master:</p>

<pre>    print $WT &quot;Hello, world!\n&quot;;
</pre>
<p>Since the master $WT is really a &quot;blessed&quot; reference to a glob, the normal Perl I/O operators like &quot;print&quot; may be used on it. They will just operate on the symbol part of the glob.</p>
<p>Since the glob is tied to the slave, the slave's &quot;PRINT&quot; method (part of the &quot;TIEHANDLE&quot; interface) will be automatically invoked.</p>
<p>If the slave is an IO::Scalar, that means &quot;PRINT&quot; in IO::Scalar will be invoked, and that method happens to delegate to the &quot;print&quot; method of the same class. So the <i>real</i> work is ultimately done by &quot;print&quot; in IO::Scalar.</p> <h3>How methods work (on the master)</h3>
<p>Consider using a method on the master:</p>

<pre>    $WT-&gt;print(&quot;Hello, world!\n&quot;);
</pre>
<p>Since the master $WT is blessed into the class &quot;IO::WrapTie::Master&quot;, Perl first attempts to find a &quot;print&quot; method there. Failing that, Perl next attempts to find a &quot;print&quot; method in the super class, IO::Handle. It just so happens that there <i>is</i> such a method; that method merely invokes the &quot;print&quot; I/O operator on the self object... and for that, see above!</p>
<p>But let's suppose we're dealing with a method which <i>isn't</i> part of IO::Handle... for example:</p>

<pre>    my $sref = $WT-&gt;sref;
</pre>
<p>In this case, the intuitive behavior is to have the master delegate the method invocation to the slave (now do you see where the designations come from?). This is indeed what happens: &quot;IO::WrapTie::Master&quot; contains an &quot;AUTOLOAD&quot; method which performs the delegation.</p>
<p>So: when &quot;sref&quot; can't be found in IO::Handle, the &quot;AUTOLOAD&quot; method of &quot;IO::WrapTie::Master&quot; is invoked, and the standard behavior of delegating the method to the underlying slave (here, an IO::Scalar) is done.</p>
<p>Sometimes, to get this to work properly, you may need to create a subclass of &quot;IO::WrapTie::Master&quot; which is an effective master for <i>your</i> class, and do the delegation there.</p> <h2>NOTES</h2>
<p><b>Why not simply use the object's OO interface?</b></p>
<p>Because that means forsaking the use of named operators like &quot;print&quot;, and you may need to pass the object to a subroutine which will attempt to use those operators:</p>

<pre>    $O = FooHandle-&gt;new(&amp;FOO_RDWR, 2);
    $O-&gt;print(&quot;Hello, world\n&quot;);  ### OO syntax is okay, BUT....
    sub nope { print $_[0] &quot;Nope!\n&quot; }
 X  nope($O);                     ### ERROR!!! (not a glob ref)
</pre>
<p><b>Why not simply use tie()?</b> <br/> Because (1) you have to use &quot;tied&quot; to invoke methods in the object's public interface (yuck), and (2) you may need to pass the tied symbol to another subroutine which will attempt to treat it in an OO-way... and that will break it:</p>

<pre>    tie *T, 'FooHandle', &amp;FOO_RDWR, 2;
    print T &quot;Hello, world\n&quot;;   ### Operator is okay, BUT...
    tied(*T)-&gt;other_stuff;      ### yuck! AND...
    sub nope { shift-&gt;print(&quot;Nope!\n&quot;) }
 X  nope(\*T);                  ### ERROR!!! (method &quot;print&quot; on unblessed ref)
</pre>
<p><b>Why a master and slave?</b></p>

<pre>    Why not simply write C&lt;FooHandle&gt; to inherit from L&lt;IO::Handle?&gt;
I tried this, with an implementation similar to that of L&lt;IO::Socket&gt;.
The problem is that I&lt;the whole point is to use this with objects
that don't have an underlying file/socket descriptor.&gt;.
Subclassing L&lt;IO::Handle&gt; will work fine for the OO stuff, and fine with
named operators I&lt;if&gt; you C&lt;tie&gt;... but if you just attempt to say:
    $IO = FooHandle-&gt;new(&amp;FOO_RDWR, 2);
    print $IO &quot;Hello!\n&quot;;
</pre>
<p>you get a warning from Perl like:</p>

<pre>    Filehandle GEN001 never opened
</pre>
<p>because it's trying to do system-level I/O on an (unopened) file descriptor. To avoid this, you apparently have to &quot;tie&quot; the handle... which brings us right back to where we started! At least the IO::WrapTie mixin lets us say:</p>

<pre>    $IO = FooHandle-&gt;new_tie(&amp;FOO_RDWR, 2);
    print $IO &quot;Hello!\n&quot;;
</pre>
<p>and so is not <i>too</i> bad. &quot;:-)&quot;</p> <h2>WARNINGS</h2>
<p>Remember: this stuff is for doing FileHandle-like I/O on things <i>without underlying file descriptors</i>. If you have an underlying file descriptor, you're better off just inheriting from IO::Handle.</p>
<p><b>Be aware that new_tie() always returns an instance of a</b> <b>kind of IO::WrapTie::Master...</b> it does <b>not</b> return an instance of the I/O class you're tying to!</p>
<p>Invoking some methods on the master object causes &quot;AUTOLOAD&quot; to delegate them to the slave object... so it <i>looks</i> like you're manipulating a &quot;FooHandle&quot; object directly, but you're not.</p>
<p>I have not explored all the ramifications of this use of &quot;tie&quot;. <i>Here there be dragons</i>.</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>). President, ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p> <h2>CONTRIBUTORS</h2>
<p>Dianne Skoll (<i>dfs@roaringpenguin.com</i>).</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 1997 Erik (Eryq) Dorfman, ZeeGee Software, Inc. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

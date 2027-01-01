---
title: "Tie::Watch(3)"
name: "tie-watch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-watch/"
description: "Tie::Watch – This class module binds one or more subroutines of your devising to a Perl variable."
---

<pre> Tie::Watch - place watchpoints on Perl variables.
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Tie::Watch;
 $watch = Tie::Watch-&gt;new(
     -variable =&gt; \$frog,
     -debug    =&gt; 1,
     -shadow   =&gt; 0,                      
     -fetch    =&gt; [\&amp;fetch, 'arg1', 'arg2', ..., 'argn'],
     -store    =&gt; \&amp;store,
     -destroy  =&gt; sub {print "Final value=$frog.\n"},
 }
 %vinfo = $watch-&gt;Info;
 $args  = $watch-&gt;Args(-fetch);
 $val   = $watch-&gt;Fetch;
 print "val=", $watch-&gt;Say($val), ".\n";
 $watch-&gt;Store('Hello');
 $watch-&gt;Unwatch;</code></pre><h2>DESCRIPTION</h2>
<p>This class module binds one or more subroutines of your devising to a Perl variable. All variables can have <b>FETCH</b>, <b>STORE</b> and <b>DESTROY</b> callbacks. Additionally, arrays can define <b>CLEAR</b>, <b>DELETE</b>, <b>EXISTS</b>, <b>EXTEND</b>, <b>FETCHSIZE</b>, <b>POP</b>, <b>PUSH</b>, <b>SHIFT</b>, <b>SPLICE</b>, <b>STORESIZE</b> and <b>UNSHIFT</b> callbacks, and hashes can define <b>CLEAR</b>, <b>DELETE</b>, <b>EXISTS</b>, <b>FIRSTKEY</b> and <b>NEXTKEY</b> callbacks. If these term are unfamiliar to you, I <i>really</i> suggest you read perltie.</p>
<p>With Tie::Watch you can:</p>

<pre> . alter a variable's value
 . prevent a variable's value from being changed
 . invoke a Perl/Tk callback when a variable changes
 . trace references to a variable
</pre>
<p>Callback format is patterned after the Perl/Tk scheme: supply either a code reference, or, supply an array reference and pass the callback code reference in the first element of the array, followed by callback arguments. (See examples in the Synopsis, above.)</p>
<p>Tie::Watch provides default callbacks for any that you fail to specify. Other than negatively impacting performance, they perform the standard action that you'd expect, so the variable behaves &quot;normally&quot;. Once you override a default callback, perhaps to insert debug code like print statements, your callback normally finishes by calling the underlying (overridden) method. But you don't have to!</p>
<p>To map a tied method name to a default callback name simply lowercase the tied method name and uppercase its first character. So FETCH becomes Fetch, NEXTKEY becomes Nextkey, etcetera.</p>
<p>Here are two callbacks for a scalar. The <b>FETCH</b> (read) callback does nothing other than illustrate the fact that it returns the value to assign the variable. The <b>STORE</b> (write) callback uppercases the variable and returns it. In all cases the callback <i>must</i> return the correct read or write value - typically, it does this by invoking the underlying method.</p>

<pre> my $fetch_scalar = sub {
     my($self) = @_;
     $self-&gt;Fetch;
 };
 my $store_scalar = sub {
     my($self, $new_val) = @_;
     $self-&gt;Store(uc $new_val);
 };
</pre>
<p>Here are <b>FETCH</b> and <b>STORE</b> callbacks for either an array or hash. They do essentially the same thing as the scalar callbacks, but provide a little more information.</p>

<pre> my $fetch = sub {
     my($self, $key) = @_;
     my $val = $self-&gt;Fetch($key);
     print &quot;In fetch callback, key=$key, val=&quot;, $self-&gt;Say($val);
     my $args = $self-&gt;Args(-fetch);
     print &quot;, args=('&quot;, join(&quot;', '&quot;,  @$args), &quot;')&quot; if $args;
     print &quot;.\n&quot;;
     $val;
 };
 my $store = sub {
     my($self, $key, $new_val) = @_;
     my $val = $self-&gt;Fetch($key);
     $new_val = uc $new_val;
     $self-&gt;Store($key, $new_val);
     print &quot;In store callback, key=$key, val=&quot;, $self-&gt;Say($val),
       &quot;, new_val=&quot;, $self-&gt;Say($new_val);
     my $args = $self-&gt;Args(-store);
     print &quot;, args=('&quot;, join(&quot;', '&quot;,  @$args), &quot;')&quot; if $args;
     print &quot;.\n&quot;;
     $new_val;
 };
</pre>
<p>In all cases, the first parameter is a reference to the Watch object, used to invoke the following class methods.</p> <h2>METHODS</h2>
<dl> 
<dt>$watch = Tie::Watch-&gt;new(-options =&gt; values);</dt> 
<dd>The watchpoint constructor method that accepts option/value pairs to create and configure the Watch object. The only required option is <b>-variable</b>. <p><b>-variable</b> is a <i>reference</i> to a scalar, array or hash variable.</p> <p><b>-debug</b> (default 0) is 1 to activate debug print statements internal to Tie::Watch.</p> <p><b>-shadow</b> (default 1) is 0 to disable array and hash shadowing. To prevent infinite recursion Tie::Watch maintains parallel variables for arrays and hashes. When the watchpoint is created the parallel shadow variable is initialized with the watched variable's contents, and when the watchpoint is deleted the shadow variable is copied to the original variable. Thus, changes made during the watch process are not lost. Shadowing is on my default. If you disable shadowing any changes made to an array or hash are lost when the watchpoint is deleted.</p> <p>Specify any of the following relevant callback parameters, in the format described above: <b>-fetch</b>, <b>-store</b>, <b>-destroy</b>. Additionally for arrays: <b>-clear</b>, <b>-extend</b>, <b>-fetchsize</b>, <b>-pop</b>, <b>-push</b>, <b>-shift</b>, <b>-splice</b>, <b>-storesize</b> and <b>-unshift</b>. Additionally for hashes: <b>-clear</b>, <b>-delete</b>, <b>-exists</b>, <b>-firstkey</b> and <b>-nextkey</b>.</p> </dd> 
<dt>$args = $watch-&gt;Args(-fetch);</dt> 
<dd>Returns a reference to a list of arguments for the specified callback, or undefined if none.</dd> 
<dt>$watch-&gt;<b>Fetch()</b>; $watch-&gt;Fetch($key);</dt> 
<dd>Returns a variable's current value. $key is required for an array or hash.</dd> 
<dt>%vinfo = $watch-&gt;<b>Info()</b>;</dt> 
<dd>Returns a hash detailing the internals of the Watch object, with these keys:  <pre> %vinfo = {
     -variable =&gt;  SCALAR(0x200737f8)
     -debug    =&gt;  '0'
     -shadow   =&gt;  '1'
     -value    =&gt;  'HELLO SCALAR'
     -destroy  =&gt;  ARRAY(0x200f86cc)
     -fetch    =&gt;  ARRAY(0x200f8558)
     -store    =&gt;  ARRAY(0x200f85a0)
     -legible  =&gt;  above data formatted as a list of string, for printing
 }
    </pre> <p>For array and hash Watch objects, the <b>-value</b> key is replaced with a <b>-ptr</b> key which is a reference to the parallel array or hash. Additionally, for an array or hash, there are key/value pairs for all the variable specific callbacks.</p> </dd> 
<dt>$watch-&gt;Say($val);</dt> 
<dd>Used mainly for debugging, it returns $val in quotes if required, or the string &quot;undefined&quot; for undefined values.</dd> 
<dt>$watch-&gt;Store($new_val); $watch-&gt;Store($key, $new_val);</dt> 
<dd>Store a variable's new value. $key is required for an array or hash.</dd> 
<dt>$watch-&gt;<b>Unwatch()</b>;</dt> 
<dd>Stop watching the variable.</dd>
</dl> <h2>EFFICIENCY CONSIDERATIONS</h2>
<p>If you can live using the class methods provided, please do so. You can meddle with the object hash directly and improved watch performance, at the risk of your code breaking in the future.</p> <h2>AUTHOR</h2>
<p>Stephen O. Lidie</p> <h2>HISTORY</h2>
<pre> lusol@Lehigh.EDU, LUCC, 96/05/30
 . Original version 0.92 release, based on the Trace module from Hans Mulder,
   and ideas from Tim Bunce.
 lusol@Lehigh.EDU, LUCC, 96/12/25
 . Version 0.96, release two inner references detected by Perl 5.004.
 lusol@Lehigh.EDU, LUCC, 97/01/11
 . Version 0.97, fix Makefile.PL and MANIFEST (thanks Andreas Koenig).
   Make sure test.pl doesn't fail if Tk isn't installed.
 Stephen.O.Lidie@Lehigh.EDU, Lehigh University Computing Center, 97/10/03
 . Version 0.98, implement -shadow option for arrays and hashes.
 Stephen.O.Lidie@Lehigh.EDU, Lehigh University Computing Center, 98/02/11
 . Version 0.99, finally, with Perl 5.004_57, we can completely watch arrays.
   With tied array support this module is essentially complete, so its been
   optimized for speed at the expense of clarity - sorry about that. The
   Delete() method has been renamed Unwatch() because it conflicts with the
   builtin delete().
 Stephen.O.Lidie@Lehigh.EDU, Lehigh University Computing Center, 99/04/04
 . Version 1.0, for Perl 5.005_03, update Makefile.PL for ActiveState, and
   add two examples (one for Perl/Tk).
 sol0@lehigh.edu, Lehigh University Computing Center, 2003/06/07
 . Version 1.1, for Perl 5.8, can trace a reference now, patch from Slaven
   Rezic.
 sol0@lehigh.edu, Lehigh University Computing Center, 2005/05/17
 . Version 1.2, for Perl 5.8, per Rob Seegel's suggestion, support array
   DELETE and EXISTS.
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996 - 2005 Stephen O. Lidie. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

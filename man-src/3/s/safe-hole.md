---
title: "Safe::Hole(3)"
name: "safe-hole"
section: "3"
letter: "s"
url: "/docs/linux/man/3-safe-hole/"
description: "Safe::Hole – make a hole to the original main compartment in the Safe compartment"
---

<p>Safe::Hole – make a hole to the original main compartment in the Safe compartment</p> <h2>SYNOPSIS</h2>
<pre><code>  use Safe;
  use Safe::Hole;
  $cpt = new Safe;
  $hole = new Safe::Hole {};
  sub test { Test-&gt;test; }
  $Testobj = new Test;
  # $cpt-&gt;share('&amp;test');  # alternate as next line
  $hole-&gt;wrap(\&amp;test, $cpt, '&amp;test');
  # ${$cpt-&gt;varglob('Testobj')} = $Testobj;  # alternate as next line
  $hole-&gt;wrap($Testobj, $cpt, '$Testobj');
  $cpt-&gt;reval('test; $Testobj-&gt;test;'); 
  print $@ if $@;
  package Test;
  sub new { bless {},shift(); }
  sub test { my $self = shift; $self-&gt;test2; }
  sub test2 { print "Test-&gt;test2 called\n"; }</code></pre><h2>DESCRIPTION</h2>
<pre>  We can call outside defined subroutines from the Safe compartment
using share(), or can call methods through the object that is copied
into the Safe compartment using varglob(). But that subroutines or
methods are executed in the Safe compartment too, so they cannot call
another subroutines that are dinamically qualified with the package
name such as class methods nor can they compile code that uses opcodes
that are forbidden within the compartment.
  Through Safe::Hole, we can execute outside defined subroutines in the 
original main compartment from the Safe compartment. 
  Note that if a subroutine called through Safe::Hole::call does a
Carp::croak() it will report the error as having occured within
Safe::Hole.  This can be avoided by including Safe::Hole::User in the
@ISA for the package containing the subroutine.
</pre> <h3>Methods</h3>
<dl> 
<dt>new [NAMESPACE]</dt> 
<dd>Class method. Backward compatible constructor. <br/> NAMESPACE is the alternate root namespace that makes the compartment in which <b>call()</b> method execute the subroutine. Default of NAMESPACE means the current 'main'. This emulates the behaviour of Safe-Hole-0.08 and earlier.</dd> 
<dt>new \%arguments</dt> 
<dd>Class method. Constructor. <br/> The constructor is called with a hash reference providing the constructor arguments. The argument ROOT specifies the alternate root namespace for the object. If the ROOT argument is not specified then Safe::Hole object will attempt restore as much as it can of the environment in which it was constrtucted. This includes the opcode mask, %INC and @INC. If a root namespace is specified then it would not make sense to restore the %INC and @INC from main:: so this is not done. Also if a root namespace is given the opcode mask is not restored either.</dd> 
<dt>call $coderef [,@args]</dt> 
<dd>Object method. <br/> Call the subroutine refered by $coderef in the compartment that is specified with constructor new. @args are passed as the arguments to the called $coderef. Note that the arguments are not currently passed by reference although this may change in a future version.</dd> 
<dt>wrap $ref [,$cpt ,$name]</dt> 
<dd>Object method. <br/> If $ref is a code reference, this method returns the anonymous subroutine reference that calls $ref using <b>call()</b> method of Safe::Hole (see above). <br/> If $ref is a class object, this method makes a wrapper class of that object and returns a new object of the wrapper class. Through the wrapper class, all original class methods called using <b>call()</b> method of Safe::Hole. <br/> If $cpt as Safe object and $name as subroutine or scalar name specified, this method works like <b>share()</b> method of Safe. When $ref is a code reference $name must like '&amp;subroutine'. When $ref is a object $name must like '$var'. <br/> Name $name may not be same as referent of $ref. For example: <br/> $hole-&gt;wrap(\&amp;foo, $cpt, '&amp;bar'); <br/> $hole-&gt;wrap(sub{...}, $cpt, '&amp;foo'); <br/> $hole-&gt;wrap($objfoo, $cpt, '$objbar');</dd> 
<dt>root</dt> 
<dd>Object method. Return the namespace that is specified with constructor <b>new()</b>. If no namespace was then <b>root()</b> returns 'main'.</dd>
</dl> <h3>Warning</h3>
<p>You MUST NOT share the Safe::Hole object with the Safe compartment. If you do it the Safe compartment is NOT safe.</p>
<p>This module provides a means to go from a state where an opcode is denied back to a state where it is not. Reasonable care has been taken to ensure that programs cannot simply manipulate the internals to the Safe::Hole object to reduce the opmask in effect. However there may still be a way that the authors have not considered. In particular it relies on the fact that a Perl program cannot change stuff inside the magic on a Perl variable. If you install a module that allows a Perl program to fiddle inside the magic then this assuption breaks down. One would hope that any system that was running un-trusted code would not have such a module installed.</p> <h2>AUTHORS</h2>
<p>Sey Nakajima &lt;nakajima@netstock.co.jp&gt; (Initial version)</p>
<p>Brian McCauley &lt;nobull@cpan.org&gt; (Maintenance)</p>
<p>Todd Rinaldo &lt;toddr@cpan.org&gt; (Maintenance)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-safe/">Safe</a></b>(3).</p>

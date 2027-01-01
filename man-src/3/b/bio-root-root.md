---
title: "Bio::Root::Root(3)"
name: "bio-root-root"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-root-root/"
description: "Bio::Root::Root – implementation of Bio::Root::RootI interface"
---

<p>Bio::Root::Root – implementation of Bio::Root::RootI interface</p> <h2>SYNOPSIS</h2>
<pre><code>  # Any Bioperl-compliant object is a RootI compliant object
  # Here's how to throw and catch an exception using the eval-based syntax.
  $obj-&gt;throw("This is an exception");
  eval {
      $obj-&gt;throw("This is catching an exception");
  };
  if( $@ ) {
      print "Caught exception";
  } else {
      print "no exception";
  }
  # Alternatively, using the new typed exception syntax in the throw() call:
  $obj-&gt;throw( -class =&gt; 'Bio::Root::BadParameter',
               -text  =&gt; "Can not open file $file",
               -value  =&gt; $file );
  # Want to see debug() outputs for this object
  my $obj = Bio::Object-&gt;new(-verbose=&gt;1);
  my $obj = Bio::Object-&gt;new(%args);
  $obj-&gt;verbose(2);
  # Print debug messages which honour current verbosity setting
  $obj-&gt;debug("Boring output only to be seen if verbose &gt; 0\n");
  # Deep-object copy
  my $clone = $obj-&gt;clone;</code></pre><h2>DESCRIPTION</h2>
<p>This is a hashref-based implementation of the Bio::Root::RootI interface. Most Bioperl objects should inherit from this.</p>
<p>See the documentation for Bio::Root::RootI for most of the methods implemented by this module. Only overridden methods are described here.</p> <h3>Throwing Exceptions</h3>
<p>One of the functionalities that Bio::Root::RootI provides is the ability to throw() exceptions with pretty stack traces. Bio::Root::Root enhances this with the ability to use Error (available from CPAN) if it has also been installed.</p>
<p>If Error has been installed, throw() will use it. This causes an Error.pm-derived object to be thrown. This can be caught within a &quot;catch{}&quot; block, from which you can extract useful bits of information. If Error is not installed, it will use the Bio::Root::RootI-based exception throwing facilty.</p> <h3>Typed Exception Syntax</h3>
<p>The typed exception syntax of throw() has the advantage of plainly indicating the nature of the trouble, since the name of the class is included in the title of the exception output.</p>
<p>To take advantage of this capability, you must specify arguments as named parameters in the throw() call. Here are the parameters:</p>
<dl> 
<dt>-class</dt> 
<dd>name of the class of the exception. This should be one of the classes defined in Bio::Root::Exception, or a custom error of yours that extends one of the exceptions defined in Bio::Root::Exception.</dd> 
<dt>-text</dt> 
<dd>a sensible message for the exception</dd> 
<dt>-value</dt> 
<dd>the value causing the exception or $!, if appropriate.</dd>
</dl>
<p>Note that Bio::Root::Exception does not need to be imported into your module (or script) namespace in order to throw exceptions via <b>Bio::Root::Root::throw()</b>, since Bio::Root::Root imports it.</p> <h3>Try-Catch-Finally Support</h3>
<p>In addition to using an eval{} block to handle exceptions, you can also use a try-catch-finally block structure if Error has been installed in your system (available from CPAN). See the documentation for Error for more details.</p>
<p>Here's an example. See the Bio::Root::Exception module for other pre-defined exception types:</p>

<pre>   my $IN;
   try {
    open $IN, '&lt;', $file or $obj-&gt;throw( -class =&gt; 'Bio::Root::FileOpenException',
                                         -text  =&gt; &quot;Cannot read file '$file'&quot;,
                                         -value =&gt; $!);
   }
   catch Bio::Root::BadParameter with {
       my $err = shift;   # get the Error object
       # Perform specific exception handling code for the FileOpenException
   }
   catch Bio::Root::Exception with {
       my $err = shift;   # get the Error object
       # Perform general exception handling code for any Bioperl exception.
   }
   otherwise {
       # A catch-all for any other type of exception
   }
   finally {
       # Any code that you want to execute regardless of whether or not
       # an exception occurred.
   };
   # the ending semicolon is essential!
</pre> <h2>AUTHOR Steve Chervitz</h2>
<p>Ewan Birney, Lincoln Stein</p> <h3>new</h3>
<pre> Purpose   : generic instantiation function can be overridden if
             special needs of a module cannot be done in _initialize
</pre> <h3>clone</h3>
<pre> Title   : clone
 Usage   : my $clone = $obj-&gt;clone();
           or
           my $clone = $obj-&gt;clone( -start =&gt; 110 );
 Function: Deep recursion copying of any object via Storable dclone()
 Returns : A cloned object.
 Args    : Any named parameters provided will be set on the new object.
           Unnamed parameters are ignored.
 Comments: Where possible, faster clone methods are used, in order:
           Clone::Fast::clone(), Clone::clone(), Storable::dclone.  If neither
           is present, a pure perl fallback (not very well tested) is used
           instead. Storable dclone() cannot clone CODE references.  Therefore,
           any CODE reference in your original object will remain, but will not
           exist in the cloned object.  This should not be used for anything
           other than cloning of simple objects. Developers of subclasses are
           encouraged to override this method with one of their own.
</pre> <h3>_dclone</h3>
<pre> Title   : clone
 Usage   : my $clone = $obj-&gt;_dclone($ref);
           or
           my $clone = $obj-&gt;_dclone($ref);
 Function: Returns a copy of the object passed to it (a deep clone)
 Returns : clone of passed argument
 Args    : Anything
 NOTE    : This differs from clone significantly in that it does not clone
           self, but the data passed to it.  This code may need to be optimized
           or overridden as needed.
 Comments: This is set in the BEGIN block to take advantage of optimized
           cloning methods if Clone or Storable is present, falling back to a
           pure perl kludge. May be moved into a set of modules if the need
           arises. At the moment, code ref cloning is not supported.
</pre> <h3>verbose</h3>
<pre> Title   : verbose
 Usage   : $self-&gt;verbose(1)
 Function: Sets verbose level for how -&gt;warn behaves
           -1 = no warning
            0 = standard, small warning
            1 = warning with stack trace
            2 = warning becomes throw
 Returns : The current verbosity setting (integer between -1 to 2)
 Args    : -1,0,1 or 2
</pre> <h3>_register_for_cleanup</h3> <h3>_unregister_for_cleanup</h3> <h3>_cleanup_methods</h3> <h3>throw</h3>
<pre> Title   : throw
 Usage   : $obj-&gt;throw(&quot;throwing exception message&quot;);
           or
           $obj-&gt;throw( -class =&gt; 'Bio::Root::Exception',
                        -text  =&gt; &quot;throwing exception message&quot;,
                        -value =&gt; $bad_value  );
 Function: Throws an exception, which, if not caught with an eval or
           a try block will provide a nice stack trace to STDERR
           with the message.
           If Error.pm is installed, and if a -class parameter is
           provided, Error::throw will be used, throwing an error
           of the type specified by -class.
           If Error.pm is installed and no -class parameter is provided
           (i.e., a simple string is given), A Bio::Root::Exception
           is thrown.
 Returns : n/a
 Args    : A string giving a descriptive error message, optional
           Named parameters:
           '-class'  a string for the name of a class that derives
                     from Error.pm, such as any of the exceptions
                     defined in Bio::Root::Exception.
                     Default class: Bio::Root::Exception
           '-text'   a string giving a descriptive error message
           '-value'  the value causing the exception, or $! (optional)
           Thus, if only a string argument is given, and Error.pm is available,
           this is equivalent to the arguments:
                 -text  =&gt; &quot;message&quot;,
                 -class =&gt; Bio::Root::Exception
 Comments : If Error.pm is installed, and you don't want to use it
            for some reason, you can block the use of Error.pm by
            Bio::Root::Root::throw() by defining a scalar named
            $main::DONT_USE_ERROR (define it in your main script
            and you don't need the main:: part) and setting it to
            a true value; you must do this within a BEGIN subroutine.
</pre> <h3>debug</h3>
<pre> Title   : debug
 Usage   : $obj-&gt;debug(&quot;This is debugging output&quot;);
 Function: Prints a debugging message when verbose is &gt; 0
 Returns : none
 Args    : message string(s) to print to STDERR
</pre> <h3>_load_module</h3>
<pre> Title   : _load_module
 Usage   : $self-&gt;_load_module(&quot;Bio::SeqIO::genbank&quot;);
 Function: Loads up (like use) the specified module at run time on demand.
 Example :
 Returns : TRUE on success. Throws an exception upon failure.
 Args    : The module to load (_without_ the trailing .pm).
</pre> <h3>DESTROY</h3>

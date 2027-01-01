---
title: "Bio::Root::Exception(3)"
name: "bio-root-exception"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-root-exception/"
description: "Bio::Root::Exception – BioPerl exceptions"
---

<p>Bio::Root::Exception – BioPerl exceptions</p> <h2>SYNOPSIS</h2>
<h3>Throwing exceptions using Error.pm throw:</h3><pre><code>    use Bio::Root::Exception;
    use Error;
    # Set Error::Debug to include stack trace data in the error messages
    $Error::Debug = 1;
    $file = shift;
    open my $IN, '&lt;', $file
        or Bio::Root::FileOpenException-&gt;throw("Could not read file '$file': $!");</code></pre><h3>Throwing exceptions using Bioperl throw:</h3><pre><code>    # Here we have an object that ISA Bio::Root::Root, so it inherits throw().
    open my $IN, '&lt;', $file
        or $object-&gt;throw(-class =&gt; 'Bio::Root::FileOpenException',
                          -text  =&gt; "Could not read file '$file'",
                          -value =&gt; $!);</code></pre><h3>Catching and handling exceptions using Error.pm try:</h3><pre><code>    use Bio::Root::Exception;
    use Error qw(:try);
    # Note that we need to import the 'try' tag from Error.pm
    # Set Error::Debug to include stack trace data in the error messages
    $Error::Debug = 1;
    my $file = shift;
    my $IN;
    try {
        open $IN, '&lt;', $file
            or Bio::Root::FileOpenException-&gt;throw("Could not read file '$file': $!");
    }
    catch Bio::Root::FileOpenException with {
        my $err = shift;
        print STDERR "Using default input file: $default_file\n";
        open $IN, '&lt;', $default_file or die "Could not read file '$default_file': $!";
    }
    otherwise {
        my $err = shift;
        print STDERR "An unexpected exception occurred: \n$err";
        # By placing an the error object reference within double quotes,
        # you're invoking its stringify() method.
    }
   finally {
       # Any code that you want to execute regardless of whether or not
       # an exception occurred.
   };
   # the ending semicolon is essential!</code></pre><h3>Defining a new Exception type as a subclass of Bio::Root::Exception:</h3><pre><code>    @Bio::TestException::ISA = qw( Bio::Root::Exception );</code></pre><h2>DESCRIPTION</h2> <h3>Exceptions defined in Bio::Root::Exception</h3>
<p>These are generic exceptions for typical problem situations that could arise in any module or script.</p>
<p>Using defined exception classes like these is a good idea because it indicates the basic nature of what went wrong in a convenient, computable way.</p>
<p>If there is a type of exception that you want to throw that is not covered by the classes listed above, it is easy to define a new one that fits your needs. Just write a line like the following in your module or script where you want to use it (or put it somewhere that is accessible to your code):</p>

<pre>    @NoCanDoException::ISA = qw( Bio::Root::Exception );
</pre>
<p>All of the exceptions defined in this module inherit from a common base class exception, Bio::Root::Exception. This allows a user to write a handler for all Bioperl-derived exceptions as follows:</p>

<pre>           use Bio::Whatever;
           use Error qw(:try);
           try {
                # some code that depends on Bioperl
           }
           catch Bio::Root::Exception with {
               my $err = shift;
               print &quot;A Bioperl exception occurred:\n$err\n&quot;;
           };
</pre>
<p>So if you do create your own exceptions, just be sure they inherit from Bio::Root::Exception directly, or indirectly by inheriting from a Bio::Root::Exception subclass.</p>
<p>The exceptions in Bio::Root::Exception are extensions of Graham Barr's Error module available from CPAN. Despite this dependency, the Bio::Root::Exception module does not explicitly &quot;require Error&quot;. This permits Bio::Root::Exception to be loaded even when Error.pm is not available.</p> <h3>Throwing exceptions within Bioperl modules</h3>
<p>Error.pm is not part of the Bioperl distribution, and may not be present within any given perl installation. So, when you want to throw an exception in a Bioperl module, the safe way to throw it is to use &quot;throw&quot; in Bio::Root::Root which can use Error.pm when it's available. See documentation in Bio::Root::Root for details.</p> <h2>SEE ALSO</h2>
<p>See the &quot;examples/exceptions&quot; directory of the Bioperl distribution for working demo code.</p>
<p>&quot;throw&quot; in Bio::Root::Root for information about throwing Bio::Root::Exception-based exceptions.</p>
<p>Error (available from CPAN, author: GBARR)</p>
<p>Error.pm is helping to guide the design of exception handling in Perl 6. See these RFC's:</p>

<pre>     http://dev.perl.org/rfc/63.pod
     http://dev.perl.org/rfc/88.pod
</pre>  <h2>AUTHOR Steve Chervitz</h2> <h3>Bio::Root::Exception</h3>
<pre> Purpose : A generic base class for all BioPerl exceptions.
           By including a &quot;catch Bio::Root::Exception&quot; block, you
           should be able to trap all BioPerl exceptions.
 Example : throw Bio::Root::Exception(&quot;A generic exception&quot;, $!);
</pre> <h2>Methods defined by Bio::Root::Exception</h2> <h3>new</h3>
<pre> Purpose : Guarantees that -value is set properly before
           calling Error::new().
 Arguments: key-value style arguments same as for Error::new()
     You can also specify plain arguments as ($message, $value)
     where $value is optional.
     -value, if defined, must be non-zero and not an empty string
     in order for eval{}-based exception handlers to work.
     These require that if($@) evaluates to true, which will not
     be the case if the Error has no value (Error overloads
     numeric operations to the Error::value() method).
     It is OK to create Bio::Root::Exception objects without
     specifying -value. In this case, an invisible dummy value is used.
     If you happen to specify a -value of zero (0), it will
     be replaced by the string &quot;The number zero (0)&quot;.
     If you happen to specify a -value of empty string (&quot;&quot;), it will
     be replaced by the string &quot;An empty string (&quot;&quot;)&quot;.
</pre> <h3><b>pretty_format()</b></h3>
<pre> Purpose : Get a nicely formatted string containing information about the
           exception. Format is similar to that produced by
           Bio::Root::Root::throw(), with the addition of the name of
           the exception class in the EXCEPTION line and some other
           data available via the Error object.
 Example : print $error-&gt;pretty_format;
</pre> <h3>_reformat_stacktrace</h3>
<p>Reformatting of the stack performed by _reformat_stacktrace: for :list 1. Shift the file:line data in line i to line i+1. 2. change xxx::__ANON__() to &quot;try{} block&quot; 3. skip the &quot;require&quot; and &quot;Error::subs::try&quot; stack entries (boring)</p>
<p>This means that the first line in the stack won't have any file:line data But this isn't a big issue since it's for a Bio::Root::-based method that doesn't vary from exception to exception.</p> <h3><b>stringify()</b></h3>
<pre> Purpose : Overrides Error::stringify() to call pretty_format().
           This is called automatically when an exception object
           is placed between double quotes.
 Example : catch Bio::Root::Exception with {
              my $error = shift;
              print &quot;$error&quot;;
           }
</pre>
<p>See Also: <b>pretty_format()</b></p> <h2>Subclasses of Bio::Root::Exception</h2> <h3>Bio::Root::NotImplemented</h3>
<pre> Purpose : Indicates that a method has not been implemented.
 Example : throw Bio::Root::NotImplemented(
               -text   =&gt; &quot;Method \&quot;foo\&quot; not implemented in module FooBar.&quot;,
               -value  =&gt; &quot;foo&quot; );
</pre> <h3>Bio::Root::IOException</h3>
<pre> Purpose : Indicates that some input/output-related trouble has occurred.
 Example : throw Bio::Root::IOException(
               -text   =&gt; &quot;Can't save data to file $file.&quot;,
               -value  =&gt; $! );
</pre> <h3>Bio::Root::FileOpenException</h3>
<pre> Purpose : Indicates that a file could not be opened.
 Example : throw Bio::Root::FileOpenException(
               -text   =&gt; &quot;Can't open file $file for reading.&quot;,
               -value  =&gt; $! );
</pre> <h3>Bio::Root::SystemException</h3>
<pre> Purpose : Indicates that a system call failed.
 Example : unlink($file) or throw Bio::Root::SystemException(
               -text   =&gt; &quot;Can't unlink file $file.&quot;,
               -value  =&gt; $! );
</pre> <h3>Bio::Root::BadParameter</h3>
<pre> Purpose : Indicates that one or more parameters supplied to a method
           are invalid, unspecified, or conflicting.
 Example : throw Bio::Root::BadParameter(
               -text   =&gt; &quot;Required parameter \&quot;-foo\&quot; was not specified&quot;,
               -value  =&gt; &quot;-foo&quot; );
</pre> <h3>Bio::Root::OutOfRange</h3>
<pre> Purpose : Indicates that a specified (start,end) range or
           an index to an array is outside the permitted range.
 Example : throw Bio::Root::OutOfRange(
               -text   =&gt; &quot;Start coordinate ($start) cannot be less than zero.&quot;,
               -value  =&gt; $start  );
</pre> <h3>Bio::Root::NoSuchThing</h3>
<pre> Purpose : Indicates that a requested thing cannot be located
           and therefore could possibly be bogus.
 Example : throw Bio::Root::NoSuchThing(
               -text   =&gt; &quot;Accession M000001 could not be found.&quot;,
               -value  =&gt; &quot;M000001&quot;  );
</pre>

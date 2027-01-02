---
title: "Class::ReturnValue(3)"
name: "class-returnvalue"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-returnvalue/"
description: "Class::ReturnValue – A return-value object that lets you treat it as as a boolean, array or object"
---

<p>Class::ReturnValue – A return-value object that lets you treat it as as a boolean, array or object</p> <h2>DESCRIPTION</h2>
<p>Class::ReturnValue is a &quot;clever&quot; return value object that can allow code calling your routine to expect: <br/> a boolean value (did it fail) or a list (what are the return values)</p> <h2>EXAMPLE</h2>
<pre>    sub demo {
        my $value = shift;
        my $ret = Class::ReturnValue-&gt;new();
        $ret-&gt;as_array('0', 'No results found');
    
        unless($value) {
            $ret-&gt;as_error(errno =&gt; '1',
                               message =&gt; &quot;You didn't supply a parameter.&quot;,
                               do_backtrace =&gt; 1);
        }
        return($ret-&gt;return_value);
    }
    if (demo('foo')){ 
        print &quot;the routine succeeded with one parameter&quot;;
    }
    if (demo()) {
        print &quot;The routine succeeded with 0 parameters. shouldn't happen&quot;;
    } else {
        print &quot;The routine failed with 0 parameters (as it should).&quot;;
    }
    my $return = demo();
    if ($return) {
        print &quot;The routine succeeded with 0 parameters. shouldn't happen&quot;;
    } else {
        print &quot;The routine failed with 0 parameters (as it should). &quot;.
              &quot;Stack trace:\n&quot;.
        $return-&gt;backtrace;
    }
    my @return3 = demo('foo');
    print &quot;The routine got &quot;.join(',',@return3).
          &quot;when asking for demo's results as an array&quot;;
    my $return2 = demo('foo');
    unless ($return2) {
        print &quot;The routine failed with a parameter. shouldn't happen.&quot;.
             &quot;Stack trace:\n&quot;.
        $return2-&gt;backtrace;
    }
    my @return2_array = @{$return2}; # TODO: does this work
    my @return2_array2 = $return2-&gt;as_array;
</pre> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>Instantiate a new Class::ReturnValue object</dd> 
<dt>as_array</dt> 
<dd>Return the 'as_array' attribute of this object as an array.</dd> 
<dt>as_array [ARRAY]</dt> 
<dd>If $self is called in an array context, returns the array specified in ARRAY</dd> 
<dt>as_error HASH</dt> 
<dd>Turns this return-value object into an error return object. TAkes three parameters:  <pre>    message
    do_backtrace
    errno 
    'message' is a human readable error message explaining what's going on
    'do_backtrace' is a boolean. If it's true, a carp-style backtrace will be 
    stored in $self-&gt;{'backtrace'}. It defaults to true
    errno and message default to undef. errno _must_ be specified. 
    It's a numeric error number.  Any true integer value  will cause the 
    object to evaluate to false in a scalar context. At first, this may look a 
    bit counterintuitive, but it means that you can have error codes and still 
    allow simple use of your functions in a style like this:
        if ($obj-&gt;do_something) {
            print &quot;Yay! it worked&quot;;
        } else {
            print &quot;Sorry. there's been an error.&quot;;
        }
        as well as more complex use like this:
        my $retval = $obj-&gt;do_something;
        
        if ($retval) {
            print &quot;Yay. we did something\n&quot;;
            my ($foo, $bar, $baz) = @{$retval};
            my $human_readable_return = $retval;
        } else {
            if ($retval-&gt;errno == 20) {
                die &quot;Failed with error 20 (Not enough monkeys).&quot;;
            } else {
                die  $retval-&gt;backtrace; # Die and print out a backtrace 
            }
        }
    </pre> </dd> 
<dt>errno</dt> 
<dd>Returns the errno if there's been an error. Otherwise, return undef</dd> 
<dt>error_message</dt> 
<dd>If there's been an error return the error message.</dd> 
<dt>backtrace</dt> 
<dd>If there's been an error and we asked for a backtrace, return the backtrace. Otherwise, return undef.</dd> 
<dt>error_condition</dt> 
<dd>If there's been an error, return undef. Otherwise return 1</dd>
</dl> <h2>AUTHOR</h2>
<pre>    Jesse Vincent &lt;jesse@bestpractical.com&gt;
</pre> <h2>BUGS</h2>
<pre>    This module has, as yet, not been used in production code. I thing
    it should work, but have never benchmarked it. I have not yet used
    it extensively, though I do plan to in the not-too-distant future.
    If you have questions or comments,  please write me.
    If you need to report a bug, please send mail to 
    &lt;bug-class-returnvalue@rt.cpan.org&gt; or report your error on the web
    at http://rt.cpan.org/
</pre> <h2>COPYRIGHT</h2>
<pre>    Copyright (c) 2002,2003,2005,2007 Jesse Vincent &lt;jesse@bestpractical.com&gt;
    You may use, modify, fold, spindle or mutilate this module under
    the same terms as perl itself.
</pre> <h2>SEE ALSO</h2>
<pre>    Class::ReturnValue isn't an exception handler. If it doesn't
    do what you want, you might want look at one of the exception handlers
    below:
    Error, Exception, Exceptions, Exceptions::Class
    You might also want to look at Contextual::Return, another implementation
    of the same concept as this module.
</pre>

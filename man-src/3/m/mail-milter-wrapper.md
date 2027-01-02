---
title: "Mail::Milter::Wrapper(3)"
name: "mail-milter-wrapper"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-milter-wrapper/"
description: "Mail::Milter::Wrapper – Perl extension for wrappering milter objects"
---

<p>Mail::Milter::Wrapper – Perl extension for wrappering milter objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::Milter::Wrapper;
    my $milter = ...;
    my $wrapper = new Mail::Milter::Wrapper($milter, \&amp;foo);
    use Sendmail::Milter;
    ...
    Sendmail::Milter::register('foo', $wrapper, SMFI_CURR_ACTS);</code></pre><h2>DESCRIPTION</h2>
<p>Mail::Milter::Wrapper wraps another milter, allowing for interception of the passed arguments and/or return code of the contained milter.</p> <h2>METHODS</h2>
<dl> 
<dt>new(MILTER, CODEREF[, CALLBACK ...])</dt> 
<dd>Creates a Mail::Milter::Wrapper object. <p>MILTER is the milter to wrap, which may be a plain hash reference or an instance of a hashref object such as &quot;Mail::Milter::Object&quot;. CODEREF is the wrapper subroutine. CALLBACKs, if specified, are named callbacks which are needed by the wrapper, even if the contained milter does not use them.</p> <p>The wrapper subroutine will be called with the following arguments, in this order:</p>  <pre> * reference to the wrapper
 * name of callback
 * subroutine reference to call into the wrapped milter
 * arguments for the callback (&gt;= 0)
    </pre> <p>This subroutine should ALWAYS pass the &quot;close&quot; callback through to the contained milter. Failure to do so may corrupt the contained milter's state information and cause memory leaks.</p> <p>As an example, a simple subroutine which just passes the callback through might be written as:</p>  <pre>    sub callback_wrapper {
        shift; # don't need $this
        my $cbname = shift;
        my $callback_sub = shift;
        &amp;$callback_sub(@_);
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Todd Vierling, &lt;tv@duh.org&gt; &lt;tv@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Mail::Milter, Sendmail::Milter</p>

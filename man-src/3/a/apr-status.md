---
title: "APR::Status(3)"
name: "apr-status"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-status/"
description: "APR::Status – Perl Interface to the APR_STATUS_IS_* macros"
---

<p>APR::Status – Perl Interface to the APR_STATUS_IS_* macros</p> <h2>Synopsis</h2>
<pre><code>  use APR::Status ();
  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $ref $@ eq 'APR::Error' &amp;&amp; APR::Status::is_EAGAIN($@)) {
      # APR_STATUS_IS_EAGAIN(s) of apr_errno.h is satisfied
  }</code></pre><h2>Description</h2>
<p>An interface to <i>apr_errno.h</i> composite error codes.</p>
<p>As discussed in the &quot;APR::Error&quot; manpage, it is possible to handle APR/Apache/mod_perl exceptions in the following way:</p>

<pre>  eval { $obj-&gt;mp_method() };
  if ($@ &amp;&amp; $ref $@ eq 'APR::Error' &amp;&amp; $@ == $some_code)
      warn &quot;handled exception: $@&quot;;
  }
</pre>
<p>However, in cases where $some_code is an APR::Const constant, there may be more than one condition satisfying the intent of this exception. For this purpose the APR C library provides in <i>apr_errno.h</i> a series of macros, &quot;APR_STATUS_IS_*&quot;, which are the recommended way to check for such conditions. For example, the &quot;APR_STATUS_IS_EAGAIN&quot; macro is defined as</p>

<pre>  #define APR_STATUS_IS_EAGAIN(s)         ((s) == APR_EAGAIN \
                  || (s) == APR_OS_START_SYSERR + ERROR_NO_DATA \
                  || (s) == APR_OS_START_SYSERR + SOCEWOULDBLOCK \
                  || (s) == APR_OS_START_SYSERR + ERROR_LOCK_VIOLATION)
</pre>
<p>The purpose of &quot;APR::Status&quot; is to provide functions corresponding to these macros.</p> <h2>Functions</h2> <h3>&quot;is_EACCES&quot;</h3>
<p>Check if the error is matching &quot;EACCES&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_EACCES&quot; macro).</p>

<pre>  $status = APR::Status::is_EACCES($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>An example of using &quot;is_EACCES&quot; is when reading the contents of a file where access may be forbidden:</p>

<pre>  eval { $obj-&gt;slurp_filename(0) };
  if ($@) {
      return Apache2::Const::FORBIDDEN
          if ref $@ eq 'APR::Error' &amp;&amp; APR::Status::is_EACCES($@);
      die $@;
   }
</pre>
<p>Due to possible variants in conditions matching &quot;EACCES&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::EACCES&quot; directly.</p> <h3>&quot;is_EAGAIN&quot;</h3>
<p>Check if the error is matching &quot;EAGAIN&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_EAGAIN&quot; macro).</p>

<pre>  $status = APR::Status::is_EAGAIN($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, here is how you may want to handle socket read exceptions and do retries:</p>

<pre>  use APR::Status ();
  # ....
  my $tries = 0;
  my $buffer;
  RETRY: my $rlen = eval { $socket-&gt;recv($buffer, SIZE) };
  if ($@ &amp;&amp; ref($@) &amp;&amp; APR::Status::is_EAGAIN($@)) {
      if ($tries++ &lt; 3) {
          goto RETRY;
      }
      else {
          # do something else
      }
  }
  else {
      die &quot;eval block has failed: $@&quot;;
  }
</pre>
<p>Notice that just checking against &quot;APR::Const::EAGAIN&quot; may work on some Unices, but then it will certainly break on win32. Thefore make sure to use this macro and not &quot;APR::Const::EAGAIN&quot; unless you know what you are doing.</p> <h3>&quot;is_ENOENT&quot;</h3>
<p>Check if the error is matching &quot;ENOENT&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_ENOENT&quot; macro).</p>

<pre>  $status = APR::Status::is_ENOENT($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>An example of using &quot;is_ENOENT&quot; is when reading the contents of a file which may not exist:</p>

<pre>  eval { $obj-&gt;slurp_filename(0) };
  if ($@) {
      return Apache2::Const::NOT_FOUND
          if ref $@ eq 'APR::Error' &amp;&amp; APR::Status::is_ENOENT($@);
      die $@;
  }
</pre>
<p>Due to possible variants in conditions matching &quot;ENOENT&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::ENOENT&quot; directly.</p> <h3>&quot;is_EOF&quot;</h3>
<p>Check if the error is matching &quot;EOF&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_EOF&quot; macro).</p>

<pre>  $status = APR::Status::is_EOF($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;EOF&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::EOF&quot; directly.</p> <h3>&quot;is_ECONNABORTED&quot;</h3>
<p>Check if the error is matching &quot;ECONNABORTED&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_ECONNABORTED&quot; macro).</p>

<pre>  $status = APR::Status::is_ECONNABORTED($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;ECONNABORTED&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::ECONNABORTED&quot; directly.</p> <h3>&quot;is_ECONNRESET&quot;</h3>
<p>Check if the error is matching &quot;ECONNRESET&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_ECONNRESET&quot; macro).</p>

<pre>  $status = APR::Status::is_ECONNRESET($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;ECONNRESET&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::ECONNRESET&quot; directly.</p> <h3>&quot;is_TIMEUP&quot;</h3>
<p>Check if the error is matching &quot;TIMEUP&quot; and its variants (corresponds to the &quot;APR_STATUS_IS_TIMEUP&quot; macro).</p>

<pre>  $status = APR::Status::is_TIMEUP($error_code);
</pre>
<dl> 
<dt>arg1: $error_code (integer or &quot;APR::Error object&quot; )</dt> 
<dd>The error code or to check, normally $@ blessed into &quot;APR::Error object&quot;.</dd> 
<dt>ret: $status ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Due to possible variants in conditions matching &quot;TIMEUP&quot;, the use of this function is recommended for checking error codes against this value, rather than just using &quot;APR::Const::TIMEUP&quot; directly.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>

---
title: "Apache2::Filter(3)"
name: "apache2-filter"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-filter/"
description: "Apache2::Filter – Perl API for Apache 2.0 Filtering"
---

<p>Apache2::Filter – Perl API for Apache 2.0 Filtering</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Filter ();
  
  # filter attributes
  my $c = $f-&gt;c;
  my $r = $f-&gt;r;
  my $frec = $f-&gt;frec();
  my $next_f = $f-&gt;next;
  
  my $ctx = $f-&gt;ctx;
  $f-&gt;ctx($ctx);
  
  # bucket brigade filtering API
  $rc = $f-&gt;next-&gt;get_brigade($bb, $mode, $block, $readbytes);
  $rc = $f-&gt;next-&gt;pass_brigade($bb);
  $rc = $f-&gt;fflush($bb);
  
  # streaming filtering API
  while ($filter-&gt;read(my $buffer, $wanted)) {
      # transform $buffer here
      $filter-&gt;print($buffer);
  }
  if ($f-&gt;seen_eos) {
      $filter-&gt;print("filter signature");
  }
  
  # filter manipulations
  $r-&gt;add_input_filter(\&amp;callback);
  $c-&gt;add_input_filter(\&amp;callback);
  $r-&gt;add_output_filter(\&amp;callback);
  $c-&gt;add_output_filter(\&amp;callback);
  $f-&gt;remove;</code></pre><h2>Description</h2>
<p>&quot;Apache2::Filter&quot; provides Perl API for Apache 2.0 filtering framework.</p>
<p>Make sure to read &quot;the Filtering tutorial|docs::2.0::user::handlers::filters&quot;.</p> <h2>Common Filter API</h2>
<p>The following methods can be called from any filter handler:</p> <h3>&quot;c&quot;</h3>
<p>Get the current connection object from a connection or a request filter:</p>

<pre>  $c = $f-&gt;c;
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>ret: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;ctx&quot;</h3>
<p>Get/set the filter context data.</p>

<pre>  $ctx = $f-&gt;ctx;
         $f-&gt;ctx($ctx);
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>opt arg2: $ctx ( SCALAR )</dt> 
<dd>next context</dd> 
<dt>ret: $ctx ( SCALAR )</dt> 
<dd>current context</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>A filter context is created before the filter is called for the first time and it's destroyed at the end of the request. The context is preserved between filter invocations of the same request. So if a filter needs to store some data between invocations it should use the filter context for that. The filter context is initialized with the &quot;undef&quot; value.</p>
<p>The &quot;ctx&quot; method accepts a single SCALAR argument. Therefore if you want to store any other perl datastructure you should use a reference to it.</p>
<p>For example you can store a hash reference:</p>

<pre>  $f-&gt;ctx({ foo =&gt; 'bar' });
</pre>
<p>and then access it:</p>

<pre>  $foo = $f-&gt;ctx-&gt;{foo};
</pre>
<p>if you access the context more than once it's more efficient to copy it's value before using it:</p>

<pre>  my $ctx = $f-&gt;ctx;
  $foo = $ctx-&gt;{foo};
</pre>
<p>to avoid redundant method calls. As of this writing $ctx is not a tied variable, so if you modify it need to store it at the end:</p>

<pre>  $f-&gt;ctx($ctx);
</pre>
<p>META: later we might make it a TIEd-variable interface, so it'll be stored automatically.</p>
<p>Besides its primary purpose of storing context data across multiple filter invocations, this method is also useful when used as a flag. For example here is how to ensure that something happens only once during the filter's life:</p>

<pre>  unless ($f-&gt;ctx) {
      do_something_once();
      $f-&gt;ctx(1);
  }
</pre> <h3>&quot;frec&quot;</h3>
<p>Get/set the &quot;Apache2::FilterRec&quot; (filter record) object.</p>

<pre>  $frec = $f-&gt;frec();
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>ret: $frec ( &quot;Apache2::FilterRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example you can call &quot;$frec-&gt;name&quot; to get filter's name.</p> <h3>&quot;next&quot;</h3>
<p>Return the &quot;Apache2::Filter&quot; object of the next filter in chain.</p>

<pre>  $next_f = $f-&gt;next;
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The current filter object</dd> 
<dt>ret: $next_f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The next filter object in chain</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Since Apache inserts several core filters at the end of each chain, normally this method always returns an object. However if it's not a mod_perl filter handler, you can call only the following methods on it: &quot;get_brigade&quot;, &quot;pass_brigade&quot;, &quot;c&quot;, &quot;r&quot;, &quot;frec&quot; and &quot;next&quot;. If you call other methods the behavior is undefined.</p>
<p>The next filter can be a mod_perl one or not, it's easy to tell which one is that by calling &quot;$f-&gt;frec-&gt;name&quot;.</p> <h3>&quot;r&quot;</h3>
<p>Inside an HTTP request filter retrieve the current request object:</p>

<pre>  $r = $f-&gt;r;
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>ret: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>If a sub-request adds filters, then that sub-request object is associated with the filter.</p> <h3>&quot;remove&quot;</h3>
<p>Remove the current filter from the filter chain (for the current request or connection).</p>

<pre>  $f-&gt;remove;
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Notice that you should either complete the current filter invocation normally (by calling &quot;get_brigade&quot; or &quot;pass_brigade&quot; depending on the filter kind) or if nothing was done, return &quot;Apache2::Const::DECLINED&quot; and mod_perl will take care of passing the current bucket brigade through unmodified to the next filter in chain.</p>
<p>Note: calling <b>remove()</b> on the very top connection filter doesn't affect the filter chain due to a bug in Apache 2.0 (which may be fixed in 2.1). So don't use it with connection filters, till it gets fixed in Apache and then make sure to require the minimum Apache version if you rely on.</p>
<p>Remember that if the connection is &quot;$c-&gt;keepalive&quot; ) and the connection filter is removed, it won't be added until the connection is closed. Which may happen after many HTTP requests. You may want to keep the filter in place and pass the data through unmodified, by returning &quot;Apache2::Const::DECLINED&quot;. If you need to reset the whole or parts of the filter context between requests, use the technique based on &quot;$c-&gt;keepalives&quot; counting.</p>
<p>This method works for native Apache (non-mod_perl) filters too.</p> <h2>Bucket Brigade Filter API</h2>
<p>The following methods can be called from any filter, directly manipulating bucket brigades:</p> <h3>&quot;fflush&quot;</h3>
<p>Flush a bucket brigade down the filter stack.</p>

<pre>  $rc = $f-&gt;fflush($bb);
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The current filter</dd> 
<dt>arg1: $bb ( &quot;Apache2::Brigade object&quot; )</dt> 
<dd>The brigade to flush</dd> 
<dt>ret: $rc ( &quot;APR::Const status constant&quot; )</dt> 
<dd>Refer to the pass_brigade() entry.</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>Exceptions are thrown only when this function is called in the VOID context. Refer to the get_brigade() entry for details.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>&quot;fflush&quot; is a shortcut method. So instead of doing:</p>

<pre>  my $b = APR::Bucket::flush_create($f-&gt;c-&gt;bucket_alloc);
  $bb-&gt;insert_tail($b);
  $f-&gt;pass_brigade($bb);
</pre>
<p>one can just write:</p>

<pre>  $f-&gt;fflush($bb);
</pre> <h3>&quot;get_brigade&quot;</h3>
<p>This is a method to use in bucket brigade input filters. It acquires a bucket brigade from the upstream input filter.</p>

<pre>  $rc = $next_f-&gt;get_brigade($bb, $mode, $block, $readbytes);
  $rc = $next_f-&gt;get_brigade($bb, $mode, $block);
  $rc = $next_f-&gt;get_brigade($bb, $mode)
  $rc = $next_f-&gt;get_brigade($bb);
</pre>
<dl> 
<dt>obj: $next_f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The next filter in the filter chain. <p>Inside filter handlers it's usually &quot;$f-&gt;next&quot;. Inside protocol handlers: &quot;$c-&gt;input_filters&quot;.</p> </dd> 
<dt>arg1: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The original bucket brigade passed to get_brigade(), which must be empty. <p>Inside input filter handlers it's usually the second argument to the filter handler.</p> <p>Otherwise it should be created:</p>  <pre>  my $bb = APR::Brigade-&gt;new($c-&gt;pool, $c-&gt;bucket_alloc);
    </pre> <p>On return it gets populated with the next bucket brigade. That brigade may contain nothing if there was no more data to read. The return status tells the outcome.</p> </dd> 
<dt>opt arg2: $mode ( &quot;Apache2::Const :input_mode constant&quot; )</dt> 
<dd>The filter mode in which the data should be read. <p>If inside the filter handler, you should normally pass the same mode that was passed to the filter handler (the third argument).</p> <p>At the end of this section the available modes are presented.</p> <p>If the argument $mode is not passed, &quot;Apache2::Const::MODE_READBYTES&quot; is used as a default value.</p> </dd> 
<dt>opt arg3: $block ( &quot;APR::Const :read_type constant&quot; )</dt> 
<dd>You may ask the reading operation to be blocking: &quot;APR::Const::BLOCK_READ&quot;, or nonblocking: &quot;APR::Const::NONBLOCK_READ&quot;. <p>If inside the filter handler, you should normally pass the same blocking mode argument that was passed to the filter handler (the forth argument).</p> <p>If the argument $block is not passed, &quot;APR::Const::BLOCK_READ&quot; is used as a default value.</p> </dd> 
<dt>opt arg4: $readbytes ( integer )</dt> 
<dd>How many bytes to read from the next filter. <p>If inside the filter handler, you may want the same number of bytes, as the upstream filter, i.e. the argument that was passed to the filter handler (the fifth argument).</p> <p>If the argument $block is not passed, 8192 is used as a default value.</p> </dd> 
<dt>ret: $rc ( &quot;APR::Const status constant&quot; )</dt> 
<dd>On success, &quot;APR::Const::SUCCESS&quot; is returned and $bb is populated (see the $bb entry). <p>In case of a failure -- a failure code is returned, in which case normally it should be returned to the caller.</p> <p>If the bottom-most filter doesn't read from the network, then &quot;Apache2::NOBODY_READ&quot; is returned (META: need to add this constant).</p> <p>Inside protocol handlers the return code can also be &quot;APR::Const::EOF&quot;, which is success as well.</p> </dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>You don't have to ask for the return value. If this function is called in the VOID context, e.g.:  <pre>  $f-&gt;next-&gt;get_brigade($bb, $mode, $block, $readbytes);
    </pre> <p>mod_perl will do the error checking on your behalf, and if the return code is not &quot;APR::Const::SUCCESS&quot;, an &quot;APR::Error exception&quot; will be thrown. The only time you want to do the error checking yourself, is when return codes besides &quot;APR::Const::SUCCESS&quot; are considered as successful and you want to manage them by yourself.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Available input filter modes (the optional second argument $mode) are:</p>
<ul> <li>&quot;Apache2::Const::MODE_READBYTES&quot; <p>The filter should return at most readbytes data</p> </li> <li>&quot;Apache2::Const::MODE_GETLINE&quot; <p>The filter should return at most one line of CRLF data. (If a potential line is too long or no CRLF is found, the filter may return partial data).</p> </li> <li>&quot;Apache2::Const::MODE_EATCRLF&quot; <p>The filter should implicitly eat any CRLF pairs that it sees.</p> </li> <li>&quot;Apache2::Const::MODE_SPECULATIVE&quot; <p>The filter read should be treated as speculative and any returned data should be stored for later retrieval in another mode.</p> </li> <li>&quot;Apache2::Const::MODE_EXHAUSTIVE&quot; <p>The filter read should be exhaustive and read until it can not read any more. Use this mode with extreme caution.</p> </li> <li>&quot;Apache2::Const::MODE_INIT&quot; <p>The filter should initialize the connection if needed, NNTP or FTP over SSL for example.</p> </li>
</ul>
<p>Either compile all these constants with:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:input_mode);
</pre>
<p>But it's a bit more efficient to compile only those constants that you need.</p>
<p>Example:</p>
<p>Here is a fragment of a filter handler, that receives a bucket brigade from the upstream filter:</p>

<pre>  use Apache2::Filter ();
  use APR::Const    -compile =&gt; qw(SUCCESS);
  use Apache2::Const -compile =&gt; qw(OK);
  sub filter {
      my ($f, $bb, $mode, $block, $readbytes) = @_;
      
      my $rc = $f-&gt;next-&gt;get_brigade($bb, $mode, $block, $readbytes);
      return $rc unless $rc == APR::Const::SUCCESS;
      
      # ... process $bb
      
      return Apache2::Const::OK;
  }
</pre>
<p>Usually arguments $mode, $block, $readbytes are the same as passed to the filter itself.</p>
<p>You can see that in case of a failure, the handler returns immediately with that failure code, which gets propagated to the downstream filter.</p>
<p>If you decide not check the return code, you can write it as:</p>

<pre>  sub filter {
      my ($f, $bb, $mode, $block, $readbytes) = @_;
      
      $f-&gt;next-&gt;get_brigade($bb, $mode, $block, $readbytes);
      
      # ... process $bb
      
      return Apache2::Const::OK;
  }
</pre>
<p>and the error checking will be done on your behalf.</p>
<p>You will find many more examples in &quot;the filter handlers|docs::2.0::user::handlers::filters&quot; and &quot;the protocol handlers|docs::2.0::user::handlers::protocols&quot; tutorials.</p> <h3>&quot;pass_brigade&quot;</h3>
<p>This is a method to use in bucket brigade output filters. It passes the current bucket brigade to the downstream output filter.</p>

<pre>  $rc = $next_f-&gt;pass_brigade($bb);
</pre>
<dl> 
<dt>obj: $next_f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The next filter in the filter chain. <p>Inside output filter handlers it's usually &quot;$f-&gt;next&quot;. Inside protocol handlers: &quot;$c-&gt;output_filters&quot;.</p> </dd> 
<dt>arg1: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The bucket brigade to pass. <p>Inside output filter handlers it's usually the second argument to the filter handler (after potential manipulations).</p> </dd> 
<dt>ret: $rc ( &quot;APR::Const status constant&quot; )</dt> 
<dd>On success, &quot;APR::Const::SUCCESS&quot; is returned. <p>In case of a failure -- a failure code is returned, in which case normally it should be returned to the caller.</p> <p>If the bottom-most filter doesn't write to the network, then &quot;Apache2::NOBODY_WROTE&quot; is returned (META: need to add this constant).</p> <p>Also refer to the get_brigade() entry to see how to avoid checking the errors explicitly.</p> </dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>Exceptions are thrown only when this function is called in the VOID context. Refer to the get_brigade() entry for details.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The caller relinquishes ownership of the brigade (i.e. it may get destroyed/overwritten/etc. by the callee).</p>
<p>Example:</p>
<p>Here is a fragment of a filter handler, that passes a bucket brigade to the downstream filter (after some potential processing of the buckets in the bucket brigade):</p>

<pre>  use Apache2::Filter ();
  use APR::Const    -compile =&gt; qw(SUCCESS);
  use Apache2::Const -compile =&gt; qw(OK);
  sub filter {
      my ($f, $bb) = @_;
  
      # ... process $bb
  
      my $rc = $f-&gt;next-&gt;pass_brigade($bb);
      return $rc unless $rc == APR::Const::SUCCESS;
  
      return Apache2::Const::OK;
  }
</pre> <h2>Streaming Filter API</h2>
<p>The following methods can be called from any filter, which uses the simplified streaming functionality:</p> <h3>&quot;print&quot;</h3>
<p>Send the contents of $buffer to the next filter in chain (via internal buffer).</p>

<pre>  $sent = $f-&gt;print($buffer);
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>arg1: $buffer ( string )</dt> 
<dd>The data to send.</dd> 
<dt>ret: $sent ( integer )</dt> 
<dd>How many characters were sent. There is no need to check, since all should go through and if something goes work an exception will be thrown.</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method should be used only in streaming filters.</p> <h3>&quot;read&quot;</h3>
<p>Read data from the filter</p>

<pre>  $read = $f-&gt;read($buffer, $wanted);
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The buffer to fill. All previous data will be lost.</dd> 
<dt>opt arg2: $wanted ( integer )</dt> 
<dd>How many bytes to attempt to read. <p>If this optional argument is not specified -- the default 8192 will be used.</p> </dd> 
<dt>ret: $read ( integer )</dt> 
<dd>How many bytes were actually read. <p>$buffer gets populated with the string that is read. It will contain an empty string if there was nothing to read.</p> </dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Reads at most $wanted characters into $buffer. The returned value $read tells exactly how many were read, making it easy to use it in a while loop:</p>

<pre>  while ($filter-&gt;read(my $buffer, $wanted)) {
      # transform $buffer here
      $filter-&gt;print($buffer);
  }
</pre>
<p>This is a streaming filter method, which acquires a single bucket brigade behind the scenes and reads data from all its buckets. Therefore it can only read from one bucket brigade per filter invocation.</p>
<p>If the EOS bucket is read, the &quot;seen_eos&quot; method will return a true value.</p> <h3>&quot;seen_eos&quot;</h3>
<p>This methods returns a true value when the EOS bucket is seen by the &quot;read&quot; method.</p>

<pre>  $ok = $f-&gt;seen_eos;
</pre>
<dl> 
<dt>obj: $f ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The filter to remove</dd> 
<dt>ret: $ok ( boolean )</dt> 
<dd>a true value if EOS has been seen, otherwise a false value</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method only works in streaming filters which exhaustively &quot;$f-&gt;read&quot; all the incoming data in a while loop, like so:</p>

<pre>      while ($f-&gt;read(my $buffer, $wanted)) {
          # do something with $buffer
      }
      if ($f-&gt;seen_eos) {
          # do something
      }
</pre>
<p>The technique in this example is useful when a streaming filter wants to append something to the very end of data, or do something at the end of the last filter invocation. After the EOS bucket is read, the filter should expect not to be invoked again.</p>
<p>If an input streaming filter doesn't consume all data in the bucket brigade (or even in several bucket brigades), it has to generate the EOS event by itself. So when the filter is done it has to set the EOS flag:</p>

<pre>  $f-&gt;seen_eos(1);
</pre>
<p>when the filter handler returns, internally mod_perl will take care of creating and sending the EOS bucket to the upstream input filter.</p>
<p>A similar logic may apply for output filters.</p>
<p>In most other cases you shouldn't set this flag. When this flag is prematurely set (before the real EOS bucket has arrived) in the current filter invocation, instead of invoking the filter again, mod_perl will create and send the EOS bucket to the next filter, ignoring any other bucket brigades that may have left to consume. As mentioned earlier this special behavior is useful in writing special tests that test abnormal situations.</p> <h2>Other Filter-related API</h2>
<p>Other methods which affect filters, but called on non-&quot;Apache2::Filter&quot; objects:</p> <h3>&quot;add_input_filter&quot;</h3>
<p>Add &amp;callback filter handler to input request filter chain.</p>

<pre>  $r-&gt;add_input_filter(\&amp;callback);
</pre>
<p>Add &amp;callback filter handler to input connection filter chain.</p>

<pre>  $c-&gt;add_input_filter(\&amp;callback);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; ) or $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: &amp;callback (CODE ref)</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>[META: It seems that you can't add a filter when another filter is called. I've tried to add an output connection filter from the input connection filter when it was called for the first time. It didn't have any affect for the first request (over keepalive connection). The only way I succeeded to do that is from that input connection filter's filter_init handler. In fact it does work if there is any filter additional filter of the same kind configured from httpd.conf or via filter_init. It looks like there is a bug in httpd, where it doesn't prepare the chain of 3rd party filter if none were inserted before the first filter was called.]</p> <h3>&quot;add_output_filter&quot;</h3>
<p>Add &amp;callback filter handler to output request filter chain.</p>

<pre>  $r-&gt;add_output_filter(\&amp;callback);
</pre>
<p>Add &amp;callback filter handler to output connection filter chain.</p>

<pre>  $c-&gt;add_output_filter(\&amp;callback);
</pre>
<dl> 
<dt>obj: $c ( &quot;Apache2::Connection object&quot; ) or $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: &amp;callback (CODE ref)</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h2>Filter Handler Attributes</h2>
<p>Packages using filter attributes have to subclass &quot;Apache2::Filter&quot;:</p>

<pre>  package MyApache2::FilterCool;
  use base qw(Apache2::Filter);
</pre>
<p>Attributes are parsed during the code compilation, by the function &quot;MODIFY_CODE_ATTRIBUTES&quot;, inherited from the &quot;Apache2::Filter&quot; package.</p> <h3>&quot;FilterRequestHandler&quot;</h3>
<p>The &quot;FilterRequestHandler&quot; attribute tells mod_perl to insert the filter into an HTTP request filter chain.</p>
<p>For example, to configure an output request filter handler, use the &quot;FilterRequestHandler&quot; attribute in the handler subroutine's declaration:</p>

<pre>  package MyApache2::FilterOutputReq;
  sub handler : FilterRequestHandler { ... }
</pre>
<p>and add the configuration entry:</p>

<pre>  PerlOutputFilterHandler MyApache2::FilterOutputReq
</pre>
<p>This is the default mode. So if you are writing an HTTP request filter, you don't have to specify this attribute.</p>
<p>The section HTTP Request vs. Connection Filters delves into more details.</p> <h3>&quot;FilterConnectionHandler&quot;</h3>
<p>The &quot;FilterConnectionHandler&quot; attribute tells mod_perl to insert this filter into a connection filter chain.</p>
<p>For example, to configure an output connection filter handler, use the &quot;FilterConnectionHandler&quot; attribute in the handler subroutine's declaration:</p>

<pre>  package MyApache2::FilterOutputCon;
  sub handler : FilterConnectionHandler { ... }
</pre>
<p>and add the configuration entry:</p>

<pre>  PerlOutputFilterHandler MyApache2::FilterOutputCon
</pre>
<p>The section HTTP Request vs. Connection Filters delves into more details.</p> <h3>&quot;FilterInitHandler&quot;</h3>
<p>The attribute &quot;FilterInitHandler&quot; marks the function suitable to be used as a filter initialization callback, which is called immediately after a filter is inserted to the filter chain and before it's actually called.</p>

<pre>  sub init : FilterInitHandler {
      my $f = shift;
      #...
      return Apache2::Const::OK;
  }
</pre>
<p>In order to hook this filter callback, the real filter has to assign this callback using the &quot;FilterHasInitHandler&quot; which accepts a reference to the callback function.</p>
<p>For further discussion and examples refer to the Filter Initialization Phase tutorial section.</p> <h3>&quot;FilterHasInitHandler&quot;</h3>
<p>If a filter wants to run an initialization callback it can register such using the &quot;FilterHasInitHandler&quot; attribute. Similar to &quot;push_handlers&quot; the callback reference is expected, rather than a callback name. The used callback function has to have the &quot;FilterInitHandler&quot; attribute. For example:</p>

<pre>  package MyApache2::FilterBar;
  use base qw(Apache2::Filter);
  sub init   : FilterInitHandler { ... }
  sub filter : FilterRequestHandler FilterHasInitHandler(\&amp;init) {
      my ($f, $bb) = @_;
      # ...
      return Apache2::Const::OK;
  }
</pre>
<p>For further discussion and examples refer to the Filter Initialization Phase tutorial section.</p> <h2>Configuration</h2>
<p>mod_perl 2.0 filters configuration is explained in the filter handlers tutorial.</p> <h3>&quot;PerlInputFilterHandler&quot;</h3>
<p>See &quot;PerlInputFilterHandler&quot;.</p> <h3>&quot;PerlOutputFilterHandler&quot;</h3>
<p>See &quot;PerlOutputFilterHandler&quot;.</p> <h3>&quot;PerlSetInputFilter&quot;</h3>
<p>See &quot;PerlSetInputFilter&quot;.</p> <h3>&quot;PerlSetOutputFilter&quot;</h3>
<p>See &quot;PerlSetInputFilter&quot;.</p> <h2>TIE Interface</h2>
<p>&quot;Apache2::Filter&quot; also implements a tied interface, so you can work with the $f object as a hash reference.</p>
<p>The TIE interface is mostly unimplemented and might be implemented post 2.0 release.</p> <h3>&quot;TIEHANDLE&quot;</h3>
<pre>  $ret = TIEHANDLE($stashsv, $sv);
</pre>
<dl> 
<dt>obj: $stashsv ( SCALAR )</dt> 
 
<dt>arg1: $sv ( SCALAR )</dt> 
 
<dt>ret: $ret ( SCALAR )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;PRINT&quot;</h3>
<pre>  $ret = PRINT(...);
</pre>
<dl> 
<dt>obj: &quot;...&quot; (XXX)</dt> 
 
<dt>ret: $ret ( integer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
